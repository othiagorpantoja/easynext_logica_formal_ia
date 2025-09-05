"""
Sistema de Planejamento Robótico usando Lógica Formal
Implementa planejamento de ações baseado em lógica proposicional e de predicados
"""

from typing import Dict, List, Set, Any, Optional, Tuple
from dataclasses import dataclass
from enum import Enum
import heapq
from logica_proposicional import (
    Proposicao, E, OU, Implica, Nao, TabelaVerdade,
    criar_proposicao, e, ou, implica, nao
)
from logica_predicados import (
    Predicado, Atomo, ParaTodo, Existe,
    criar_predicado, para_todo, existe
)


class Estado(Enum):
    """Estados possíveis de objetos no ambiente"""
    LIVRE = "livre"
    OCUPADO = "ocupado"
    QUEBRADO = "quebrado"
    LIMPO = "limpo"
    SUJO = "sujo"


@dataclass
class Posicao:
    """Representa uma posição no ambiente"""
    x: int
    y: int
    
    def __str__(self) -> str:
        return f"({self.x},{self.y})"
    
    def distancia(self, outra: 'Posicao') -> float:
        """Calcula a distância euclidiana até outra posição"""
        return ((self.x - outra.x) ** 2 + (self.y - outra.y) ** 2) ** 0.5


@dataclass
class Objeto:
    """Representa um objeto no ambiente"""
    nome: str
    posicao: Posicao
    estado: Estado
    tipo: str = "geral"


@dataclass
class Acao:
    """Representa uma ação que o robô pode executar"""
    nome: str
    precondicoes: List[str]  # Condições que devem ser verdadeiras
    efeitos_positivos: List[str]  # Condições que se tornam verdadeiras
    efeitos_negativos: List[str]  # Condições que se tornam falsas
    custo: float = 1.0
    duracao: int = 1  # em unidades de tempo


class Ambiente:
    """Representa o ambiente onde o robô opera"""
    
    def __init__(self, largura: int, altura: int):
        self.largura = largura
        self.altura = altura
        self.objetos: Dict[str, Objeto] = {}
        self.robos: Dict[str, Posicao] = {}
        self.estado_atual: Dict[str, bool] = {}
    
    def adicionar_objeto(self, objeto: Objeto):
        """Adiciona um objeto ao ambiente"""
        self.objetos[objeto.nome] = objeto
        self._atualizar_estado()
    
    def adicionar_robo(self, nome: str, posicao: Posicao):
        """Adiciona um robô ao ambiente"""
        self.robos[nome] = posicao
        self._atualizar_estado()
    
    def mover_robo(self, nome_robo: str, nova_posicao: Posicao):
        """Move um robô para uma nova posição"""
        if nome_robo in self.robos:
            self.robos[nome_robo] = nova_posicao
            self._atualizar_estado()
    
    def _atualizar_estado(self):
        """Atualiza o estado atual do ambiente"""
        self.estado_atual = {}
        
        # Estados dos objetos
        for nome, objeto in self.objetos.items():
            self.estado_atual[f"{nome}_em_{objeto.posicao}"] = True
            self.estado_atual[f"{nome}_{objeto.estado.value}"] = True
        
        # Posições dos robôs
        for nome, posicao in self.robos.items():
            self.estado_atual[f"{nome}_em_{posicao}"] = True
        
        # Verifica se posições estão livres
        for x in range(self.largura):
            for y in range(self.altura):
                pos = Posicao(x, y)
                livre = True
                
                # Verifica se há objeto na posição
                for objeto in self.objetos.values():
                    if objeto.posicao == pos:
                        livre = False
                        break
                
                # Verifica se há robô na posição
                for robo_pos in self.robos.values():
                    if robo_pos == pos:
                        livre = False
                        break
                
                self.estado_atual[f"posicao_{pos}_livre"] = livre
    
    def verificar_precondicoes(self, precondicoes: List[str]) -> bool:
        """Verifica se todas as pré-condições são satisfeitas"""
        return all(self.estado_atual.get(condicao, False) for condicao in precondicoes)
    
    def aplicar_efeitos(self, efeitos_positivos: List[str], efeitos_negativos: List[str]):
        """Aplica os efeitos de uma ação ao ambiente"""
        for efeito in efeitos_positivos:
            self.estado_atual[efeito] = True
        
        for efeito in efeitos_negativos:
            self.estado_atual[efeito] = False
        
        self._atualizar_estado()


class PlanejadorRobo:
    """Planejador de ações para robôs usando lógica formal"""
    
    def __init__(self, ambiente: Ambiente):
        self.ambiente = ambiente
        self.acoes_disponiveis: Dict[str, Acao] = {}
        self._configurar_acoes_basicas()
        self.regras_logicas = []
        self._configurar_regras()
    
    def _configurar_acoes_basicas(self):
        """Configura as ações básicas disponíveis para o robô"""
        
        # Ação: Mover
        mover = Acao(
            nome="mover",
            precondicoes=["posicao_destino_livre"],
            efeitos_positivos=["robo_em_destino"],
            efeitos_negativos=["robo_em_origem"],
            custo=1.0
        )
        self.acoes_disponiveis["mover"] = mover
        
        # Ação: Pegar objeto
        pegar = Acao(
            nome="pegar",
            precondicoes=["robo_em_posicao_objeto", "objeto_livre"],
            efeitos_positivos=["robo_segurando_objeto"],
            efeitos_negativos=["objeto_em_posicao", "objeto_livre"],
            custo=1.0
        )
        self.acoes_disponiveis["pegar"] = pegar
        
        # Ação: Colocar objeto
        colocar = Acao(
            nome="colocar",
            precondicoes=["robo_segurando_objeto", "posicao_destino_livre"],
            efeitos_positivos=["objeto_em_destino", "objeto_livre"],
            efeitos_negativos=["robo_segurando_objeto"],
            custo=1.0
        )
        self.acoes_disponiveis["colocar"] = colocar
        
        # Ação: Limpar
        limpar = Acao(
            nome="limpar",
            precondicoes=["robo_em_posicao", "objeto_sujo"],
            efeitos_positivos=["objeto_limpo"],
            efeitos_negativos=["objeto_sujo"],
            custo=2.0
        )
        self.acoes_disponiveis["limpar"] = limpar
    
    def _configurar_regras(self):
        """Configura regras lógicas para o planejamento"""
        
        # Proposições
        robo_em_posicao = criar_proposicao("robo_em_posicao")
        posicao_livre = criar_proposicao("posicao_livre")
        pode_mover = criar_proposicao("pode_mover")
        objeto_limpo = criar_proposicao("objeto_limpo")
        objeto_sujo = criar_proposicao("objeto_sujo")
        pode_limpar = criar_proposicao("pode_limpar")
        
        # Regras
        regra1 = implica(e(robo_em_posicao, posicao_livre), pode_mover)
        regra2 = implica(objeto_sujo, nao(objeto_limpo))
        regra3 = implica(e(robo_em_posicao, objeto_sujo), pode_limpar)
        
        self.regras_logicas = [regra1, regra2, regra3]
    
    def planejar_caminho(self, inicio: Posicao, destino: Posicao) -> List[Posicao]:
        """Planeja um caminho do ponto inicial ao destino usando A*"""
        def heuristica(pos: Posicao) -> float:
            return pos.distancia(destino)
        
        def obter_vizinhos(pos: Posicao) -> List[Posicao]:
            vizinhos = []
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nova_x, nova_y = pos.x + dx, pos.y + dy
                if 0 <= nova_x < self.ambiente.largura and 0 <= nova_y < self.ambiente.altura:
                    nova_pos = Posicao(nova_x, nova_y)
                    if self.ambiente.estado_atual.get(f"posicao_{nova_pos}_livre", False):
                        vizinhos.append(nova_pos)
            return vizinhos
        
        # A* algorithm
        fila_prioridade = [(0, inicio)]
        veio_de = {}
        custo_g = {inicio: 0}
        
        while fila_prioridade:
            _, pos_atual = heapq.heappop(fila_prioridade)
            
            if pos_atual == destino:
                # Reconstrói o caminho
                caminho = []
                while pos_atual in veio_de:
                    caminho.append(pos_atual)
                    pos_atual = veio_de[pos_atual]
                caminho.append(inicio)
                return caminho[::-1]
            
            for vizinho in obter_vizinhos(pos_atual):
                novo_custo = custo_g[pos_atual] + 1
                
                if vizinho not in custo_g or novo_custo < custo_g[vizinho]:
                    custo_g[vizinho] = novo_custo
                    prioridade = novo_custo + heuristica(vizinho)
                    heapq.heappush(fila_prioridade, (prioridade, vizinho))
                    veio_de[vizinho] = pos_atual
        
        return []  # Caminho não encontrado
    
    def planejar_sequencia_acoes(self, objetivo: str, robo: str) -> List[Acao]:
        """Planeja uma sequência de ações para atingir um objetivo"""
        # Implementação simplificada usando busca em largura
        fila = [(self.ambiente.estado_atual.copy(), [])]
        visitados = set()
        
        while fila:
            estado_atual, sequencia = fila.pop(0)
            estado_hash = str(sorted(estado_atual.items()))
            
            if estado_hash in visitados:
                continue
            visitados.add(estado_hash)
            
            # Verifica se o objetivo foi atingido
            if self._objetivo_atingido(objetivo, estado_atual):
                return sequencia
            
            # Tenta cada ação disponível
            for nome_acao, acao in self.acoes_disponiveis.items():
                if self._acao_aplicavel(acao, estado_atual):
                    novo_estado = estado_atual.copy()
                    self._aplicar_acao_simulada(acao, novo_estado)
                    nova_sequencia = sequencia + [acao]
                    fila.append((novo_estado, nova_sequencia))
        
        return []  # Plano não encontrado
    
    def _objetivo_atingido(self, objetivo: str, estado: Dict[str, bool]) -> bool:
        """Verifica se um objetivo foi atingido"""
        return estado.get(objetivo, False)
    
    def _acao_aplicavel(self, acao: Acao, estado: Dict[str, bool]) -> bool:
        """Verifica se uma ação pode ser aplicada em um estado"""
        return all(estado.get(precondicao, False) for precondicao in acao.precondicoes)
    
    def _aplicar_acao_simulada(self, acao: Acao, estado: Dict[str, bool]):
        """Aplica os efeitos de uma ação a um estado simulado"""
        for efeito in acao.efeitos_positivos:
            estado[efeito] = True
        for efeito in acao.efeitos_negativos:
            estado[efeito] = False
    
    def executar_plano(self, plano: List[Acao], robo: str) -> bool:
        """Executa um plano de ações"""
        for acao in plano:
            if not self._executar_acao(acao, robo):
                return False
        return True
    
    def _executar_acao(self, acao: Acao, robo: str) -> bool:
        """Executa uma ação específica"""
        # Verifica pré-condições
        if not self.ambiente.verificar_precondicoes(acao.precondicoes):
            return False
        
        # Aplica efeitos
        self.ambiente.aplicar_efeitos(acao.efeitos_positivos, acao.efeitos_negativos)
        return True
    
    def verificar_consistencia_plano(self, plano: List[Acao]) -> bool:
        """Verifica se um plano é consistente usando lógica formal"""
        # Simula a execução do plano e verifica se as regras lógicas são respeitadas
        estado_simulado = self.ambiente.estado_atual.copy()
        
        for acao in plano:
            if not self._acao_aplicavel(acao, estado_simulado):
                return False
            
            self._aplicar_acao_simulada(acao, estado_simulado)
            
            # Verifica regras lógicas
            for regra in self.regras_logicas:
                if not self._verificar_regra(regra, estado_simulado):
                    return False
        
        return True
    
    def _verificar_regra(self, regra: Implica, estado: Dict[str, bool]) -> bool:
        """Verifica se uma regra lógica é respeitada em um estado"""
        # Implementação simplificada - verifica se a regra é válida
        return regra.avaliar(estado)


class SistemaRoboCompleto:
    """Sistema completo de robô com planejamento"""
    
    def __init__(self, nome_robo: str, ambiente: Ambiente):
        self.nome_robo = nome_robo
        self.ambiente = ambiente
        self.planejador = PlanejadorRobo(ambiente)
        self.historico_acoes = []
    
    def executar_missao(self, objetivo: str) -> bool:
        """Executa uma missão completa"""
        print(f"Robô {self.nome_robo} iniciando missão: {objetivo}")
        
        # Planeja a sequência de ações
        plano = self.planejador.planejar_sequencia_acoes(objetivo, self.nome_robo)
        
        if not plano:
            print("Não foi possível criar um plano para atingir o objetivo.")
            return False
        
        # Verifica consistência do plano
        if not self.planejador.verificar_consistencia_plano(plano):
            print("Plano inconsistente detectado.")
            return False
        
        print(f"Plano criado com {len(plano)} ações:")
        for i, acao in enumerate(plano, 1):
            print(f"  {i}. {acao.nome}")
        
        # Executa o plano
        sucesso = self.planejador.executar_plano(plano, self.nome_robo)
        
        if sucesso:
            print("Missão concluída com sucesso!")
            self.historico_acoes.extend(plano)
        else:
            print("Falha na execução da missão.")
        
        return sucesso
    
    def mover_para(self, destino: Posicao) -> bool:
        """Move o robô para uma posição específica"""
        posicao_atual = self.ambiente.robos.get(self.nome_robo)
        if not posicao_atual:
            return False
        
        caminho = self.planejador.planejar_caminho(posicao_atual, destino)
        if not caminho:
            return False
        
        for posicao in caminho[1:]:  # Pula a posição inicial
            self.ambiente.mover_robo(self.nome_robo, posicao)
            print(f"Robô {self.nome_robo} moveu para {posicao}")
        
        return True


# Exemplo de uso
if __name__ == "__main__":
    # Cria ambiente
    ambiente = Ambiente(5, 5)
    
    # Adiciona objetos
    objeto1 = Objeto("caixa1", Posicao(2, 2), Estado.SUJO)
    objeto2 = Objeto("caixa2", Posicao(4, 4), Estado.LIMPO)
    ambiente.adicionar_objeto(objeto1)
    ambiente.adicionar_objeto(objeto2)
    
    # Adiciona robô
    ambiente.adicionar_robo("robo1", Posicao(0, 0))
    
    # Cria sistema de robô
    sistema = SistemaRoboCompleto("robo1", ambiente)
    
    print("=== Sistema de Planejamento Robótico ===\n")
    print("Estado inicial do ambiente:")
    print(f"Robô em: {ambiente.robos['robo1']}")
    print(f"Objetos: {[(nome, obj.posicao, obj.estado) for nome, obj in ambiente.objetos.items()]}")
    
    # Executa missão: limpar objeto sujo
    sucesso = sistema.executar_missao("objeto_limpo")
    
    print(f"\nEstado final:")
    print(f"Robô em: {ambiente.robos['robo1']}")
    print(f"Objetos: {[(nome, obj.posicao, obj.estado) for nome, obj in ambiente.objetos.items()]}")
