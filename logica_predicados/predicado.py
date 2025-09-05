"""
Sistema de Lógica de Predicados
Implementa predicados, quantificadores e regras de inferência
"""

from abc import ABC, abstractmethod
from typing import Dict, List, Set, Any, Union, Tuple
import itertools
from dataclasses import dataclass


@dataclass
class Termo:
    """Representa um termo (variável ou constante)"""
    nome: str
    eh_variavel: bool = False
    
    def __str__(self) -> str:
        return self.nome
    
    def __hash__(self) -> int:
        return hash((self.nome, self.eh_variavel))


class Predicado:
    """Representa um predicado n-ário"""
    
    def __init__(self, nome: str, aridade: int):
        self.nome = nome
        self.aridade = aridade
    
    def __call__(self, *termos: Union[str, Termo]) -> 'Atomo':
        """Cria um átomo aplicando o predicado aos termos"""
        if len(termos) != self.aridade:
            raise ValueError(f"Predicado {self.nome} espera {self.aridade} argumentos, recebeu {len(termos)}")
        
        termos_objetos = []
        for termo in termos:
            if isinstance(termo, str):
                # Determina se é variável (começa com letra minúscula) ou constante
                eh_variavel = termo[0].islower()
                termos_objetos.append(Termo(termo, eh_variavel))
            else:
                termos_objetos.append(termo)
        
        return Atomo(self, termos_objetos)
    
    def __str__(self) -> str:
        return self.nome


class Atomo:
    """Representa um átomo (predicado aplicado a termos)"""
    
    def __init__(self, predicado: Predicado, termos: List[Termo]):
        self.predicado = predicado
        self.termos = termos
    
    def avaliar(self, interpretacao: Dict[str, Any]) -> bool:
        """Avalia o átomo com uma interpretação específica"""
        # Converte termos para valores da interpretação
        valores = []
        for termo in self.termos:
            if termo.eh_variavel:
                valores.append(interpretacao.get(termo.nome))
            else:
                valores.append(termo.nome)
        
        # Verifica se a tupla de valores está na extensão do predicado
        return tuple(valores) in interpretacao.get(self.predicado.nome, set())
    
    def obter_variaveis(self) -> Set[str]:
        """Retorna as variáveis livres no átomo"""
        return {termo.nome for termo in self.termos if termo.eh_variavel}
    
    def substituir(self, variavel: str, termo: Termo) -> 'Atomo':
        """Substitui uma variável por um termo"""
        novos_termos = []
        for t in self.termos:
            if t.nome == variavel and t.eh_variavel:
                novos_termos.append(termo)
            else:
                novos_termos.append(t)
        return Atomo(self.predicado, novos_termos)
    
    def __str__(self) -> str:
        termos_str = ", ".join(str(termo) for termo in self.termos)
        return f"{self.predicado.nome}({termos_str})"


class ExpressaoPredicado(ABC):
    """Classe base para expressões de lógica de predicados"""
    
    @abstractmethod
    def avaliar(self, interpretacao: Dict[str, Any]) -> bool:
        """Avalia a expressão com uma interpretação específica"""
        pass
    
    @abstractmethod
    def obter_variaveis_livres(self) -> Set[str]:
        """Retorna as variáveis livres na expressão"""
        pass
    
    @abstractmethod
    def __str__(self) -> str:
        """Representação string da expressão"""
        pass


class Negacao(ExpressaoPredicado):
    """Negação de uma expressão"""
    
    def __init__(self, expressao: ExpressaoPredicado):
        self.expressao = expressao
    
    def avaliar(self, interpretacao: Dict[str, Any]) -> bool:
        return not self.expressao.avaliar(interpretacao)
    
    def obter_variaveis_livres(self) -> Set[str]:
        return self.expressao.obter_variaveis_livres()
    
    def __str__(self) -> str:
        return f"¬{self.expressao}"


class Conjuncao(ExpressaoPredicado):
    """Conjunção de expressões"""
    
    def __init__(self, esquerda: ExpressaoPredicado, direita: ExpressaoPredicado):
        self.esquerda = esquerda
        self.direita = direita
    
    def avaliar(self, interpretacao: Dict[str, Any]) -> bool:
        return self.esquerda.avaliar(interpretacao) and self.direita.avaliar(interpretacao)
    
    def obter_variaveis_livres(self) -> Set[str]:
        return self.esquerda.obter_variaveis_livres() | self.direita.obter_variaveis_livres()
    
    def __str__(self) -> str:
        return f"({self.esquerda} ∧ {self.direita})"


class Disjuncao(ExpressaoPredicado):
    """Disjunção de expressões"""
    
    def __init__(self, esquerda: ExpressaoPredicado, direita: ExpressaoPredicado):
        self.esquerda = esquerda
        self.direita = direita
    
    def avaliar(self, interpretacao: Dict[str, Any]) -> bool:
        return self.esquerda.avaliar(interpretacao) or self.direita.avaliar(interpretacao)
    
    def obter_variaveis_livres(self) -> Set[str]:
        return self.esquerda.obter_variaveis_livres() | self.direita.obter_variaveis_livres()
    
    def __str__(self) -> str:
        return f"({self.esquerda} ∨ {self.direita})"


class Implicacao(ExpressaoPredicado):
    """Implicação entre expressões"""
    
    def __init__(self, esquerda: ExpressaoPredicado, direita: ExpressaoPredicado):
        self.esquerda = esquerda
        self.direita = direita
    
    def avaliar(self, interpretacao: Dict[str, Any]) -> bool:
        return not self.esquerda.avaliar(interpretacao) or self.direita.avaliar(interpretacao)
    
    def obter_variaveis_livres(self) -> Set[str]:
        return self.esquerda.obter_variaveis_livres() | self.direita.obter_variaveis_livres()
    
    def __str__(self) -> str:
        return f"({self.esquerda} → {self.direita})"


class Quantificador(ExpressaoPredicado):
    """Classe base para quantificadores"""
    
    def __init__(self, variavel: str, expressao: ExpressaoPredicado):
        self.variavel = variavel
        self.expressao = expressao
    
    def obter_variaveis_livres(self) -> Set[str]:
        # Remove a variável quantificada das variáveis livres
        return self.expressao.obter_variaveis_livres() - {self.variavel}


class ParaTodo(Quantificador):
    """Quantificador universal (∀)"""
    
    def avaliar(self, interpretacao: Dict[str, Any]) -> bool:
        # Para cada valor possível da variável, a expressão deve ser verdadeira
        dominio = interpretacao.get('dominio', set())
        
        for valor in dominio:
            nova_interpretacao = interpretacao.copy()
            nova_interpretacao[self.variavel] = valor
            if not self.expressao.avaliar(nova_interpretacao):
                return False
        return True
    
    def __str__(self) -> str:
        return f"∀{self.variavel} {self.expressao}"


class Existe(Quantificador):
    """Quantificador existencial (∃)"""
    
    def avaliar(self, interpretacao: Dict[str, Any]) -> bool:
        # Existe pelo menos um valor da variável que torna a expressão verdadeira
        dominio = interpretacao.get('dominio', set())
        
        for valor in dominio:
            nova_interpretacao = interpretacao.copy()
            nova_interpretacao[self.variavel] = valor
            if self.expressao.avaliar(nova_interpretacao):
                return True
        return False
    
    def __str__(self) -> str:
        return f"∃{self.variavel} {self.expressao}"


class SistemaRecomendacao:
    """Sistema de recomendação usando lógica de predicados"""
    
    def __init__(self):
        # Predicados do sistema
        self.gosta_de = Predicado("gosta_de", 2)  # gosta_de(usuario, item)
        self.tem_genero = Predicado("tem_genero", 2)  # tem_genero(item, genero)
        self.assistiu = Predicado("assistiu", 2)  # assistiu(usuario, item)
        self.similar = Predicado("similar", 2)  # similar(item1, item2)
        
        # Base de conhecimento
        self.base_conhecimento = []
    
    def adicionar_fato(self, fato: Atomo):
        """Adiciona um fato à base de conhecimento"""
        self.base_conhecimento.append(fato)
    
    def adicionar_regra(self, regra: ExpressaoPredicado):
        """Adiciona uma regra à base de conhecimento"""
        self.base_conhecimento.append(regra)
    
    def inferir_recomendacoes(self, usuario: str, dominio: Set[str]) -> List[str]:
        """Inferir recomendações para um usuário"""
        interpretacao = {
            'dominio': dominio,
            'gosta_de': set(),
            'tem_genero': set(),
            'assistiu': set(),
            'similar': set()
        }
        
        # Adiciona fatos conhecidos à interpretação
        for fato in self.base_conhecimento:
            if isinstance(fato, Atomo):
                if fato.predicado.nome == 'gosta_de':
                    interpretacao['gosta_de'].add((fato.termos[0].nome, fato.termos[1].nome))
                elif fato.predicado.nome == 'tem_genero':
                    interpretacao['tem_genero'].add((fato.termos[0].nome, fato.termos[1].nome))
                elif fato.predicado.nome == 'assistiu':
                    interpretacao['assistiu'].add((fato.termos[0].nome, fato.termos[1].nome))
                elif fato.predicado.nome == 'similar':
                    interpretacao['similar'].add((fato.termos[0].nome, fato.termos[1].nome))
        
        # Aplica regras de inferência
        recomendacoes = []
        
        # Regra: Se usuário gosta de um gênero e item tem esse gênero, então usuário gostará do item
        for item in dominio:
            for genero in ['acao', 'comedia', 'drama', 'terror']:
                if (usuario, genero) in interpretacao['gosta_de'] and (item, genero) in interpretacao['tem_genero']:
                    if item not in recomendacoes:
                        recomendacoes.append(item)
        
        # Regra: Se usuário assistiu item1 e item2 é similar a item1, então recomendar item2
        for item_assistido in [item for (u, item) in interpretacao['assistiu'] if u == usuario]:
            for item in dominio:
                if (item_assistido, item) in interpretacao['similar'] and item not in recomendacoes:
                    recomendacoes.append(item)
        
        return recomendacoes


# Funções de conveniência
def criar_predicado(nome: str, aridade: int) -> Predicado:
    """Cria um novo predicado"""
    return Predicado(nome, aridade)


def criar_variavel(nome: str) -> Termo:
    """Cria uma variável"""
    return Termo(nome, eh_variavel=True)


def criar_constante(nome: str) -> Termo:
    """Cria uma constante"""
    return Termo(nome, eh_variavel=False)


def para_todo(variavel: str, expressao: ExpressaoPredicado) -> ParaTodo:
    """Cria um quantificador universal"""
    return ParaTodo(variavel, expressao)


def existe(variavel: str, expressao: ExpressaoPredicado) -> Existe:
    """Cria um quantificador existencial"""
    return Existe(variavel, expressao)


# Exemplo de uso
if __name__ == "__main__":
    # Exemplo: Sistema de recomendação de filmes
    sistema = SistemaRecomendacao()
    
    # Fatos sobre usuários e filmes
    sistema.adicionar_fato(sistema.gosta_de("joao", "acao"))
    sistema.adicionar_fato(sistema.gosta_de("maria", "comedia"))
    sistema.adicionar_fato(sistema.tem_genero("filme1", "acao"))
    sistema.adicionar_fato(sistema.tem_genero("filme2", "comedia"))
    sistema.adicionar_fato(sistema.tem_genero("filme3", "acao"))
    sistema.adicionar_fato(sistema.assistiu("joao", "filme1"))
    sistema.adicionar_fato(sistema.similar("filme1", "filme3"))
    
    # Domínio de filmes
    filmes = {"filme1", "filme2", "filme3", "filme4"}
    
    # Inferir recomendações
    recomendacoes_joao = sistema.inferir_recomendacoes("joao", filmes)
    recomendacoes_maria = sistema.inferir_recomendacoes("maria", filmes)
    
    print(f"Recomendações para João: {recomendacoes_joao}")
    print(f"Recomendações para Maria: {recomendacoes_maria}")
    
    # Exemplo de expressão com quantificadores
    x = criar_variavel("x")
    y = criar_variavel("y")
    
    # ∀x ∃y gosta_de(x, y)
    expressao = para_todo("x", existe("y", sistema.gosta_de(x, y)))
    print(f"\nExpressão: {expressao}")
    
    # Interpretação de teste
    interpretacao = {
        'dominio': {"joao", "maria", "filme1", "filme2"},
        'gosta_de': {("joao", "filme1"), ("maria", "filme2")}
    }
    
    print(f"Resultado: {expressao.avaliar(interpretacao)}")
