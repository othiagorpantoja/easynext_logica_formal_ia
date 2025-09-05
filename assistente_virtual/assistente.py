"""
Assistente Virtual com Automação de Decisões
Usa lógica formal para interpretar comandos e tomar decisões automáticas
"""

from typing import Dict, List, Set, Any, Optional, Tuple
from datetime import datetime, timedelta
import re
from dataclasses import dataclass
from logica_proposicional import (
    Proposicao, E, OU, Implica, Nao, TabelaVerdade,
    criar_proposicao, e, ou, implica, nao
)


@dataclass
class Evento:
    """Representa um evento no calendário"""
    titulo: str
    data: datetime
    duracao: int  # em minutos
    local: Optional[str] = None
    participantes: List[str] = None
    
    def __post_init__(self):
        if self.participantes is None:
            self.participantes = []


@dataclass
class Tarefa:
    """Representa uma tarefa"""
    titulo: str
    prioridade: int  # 1-5 (5 = mais alta)
    prazo: Optional[datetime] = None
    concluida: bool = False
    categoria: str = "geral"


class BaseConhecimento:
    """Base de conhecimento do assistente"""
    
    def __init__(self):
        self.regras = []
        self.fatos = {}
        self.eventos = []
        self.tarefas = []
        self.agenda = {}  # agenda do usuário
    
    def adicionar_regra(self, regra: Implica):
        """Adiciona uma regra à base de conhecimento"""
        self.regras.append(regra)
    
    def adicionar_fato(self, proposicao: str, valor: bool):
        """Adiciona um fato à base de conhecimento"""
        self.fatos[proposicao] = valor
    
    def adicionar_evento(self, evento: Evento):
        """Adiciona um evento à agenda"""
        self.eventos.append(evento)
        self.eventos.sort(key=lambda e: e.data)
    
    def adicionar_tarefa(self, tarefa: Tarefa):
        """Adiciona uma tarefa à lista"""
        self.tarefas.append(tarefa)
    
    def verificar_disponibilidade(self, data: datetime, duracao: int) -> bool:
        """Verifica se o usuário está disponível em uma data específica"""
        fim_evento = data + timedelta(minutes=duracao)
        
        for evento in self.eventos:
            inicio_existente = evento.data
            fim_existente = evento.data + timedelta(minutes=evento.duracao)
            
            # Verifica sobreposição
            if (data < fim_existente and fim_evento > inicio_existente):
                return False
        
        return True
    
    def encontrar_proximo_horario_livre(self, duracao: int, dias_futuros: int = 7) -> Optional[datetime]:
        """Encontra o próximo horário livre para agendar"""
        agora = datetime.now()
        
        for dia in range(dias_futuros):
            data_teste = agora + timedelta(days=dia)
            
            # Testa horários de 9h às 18h
            for hora in range(9, 18):
                for minuto in [0, 30]:
                    horario_teste = data_teste.replace(hour=hora, minute=minuto, second=0, microsecond=0)
                    
                    if horario_teste > agora and self.verificar_disponibilidade(horario_teste, duracao):
                        return horario_teste
        
        return None


class InterpretadorComandos:
    """Interpreta comandos em linguagem natural usando lógica formal"""
    
    def __init__(self, base_conhecimento: BaseConhecimento):
        self.base = base_conhecimento
        self.padroes = {
            'agendar_reuniao': [
                r'agendar\s+(?:uma\s+)?reuni[ãa]o\s+(?:para\s+)?(?:amanh[ãa]|hoje|depois|pr[oó]ximo)',
                r'marcar\s+(?:uma\s+)?reuni[ãa]o',
                r'agendar\s+(?:um\s+)?encontro'
            ],
            'criar_tarefa': [
                r'criar\s+(?:uma\s+)?tarefa',
                r'adicionar\s+(?:uma\s+)?tarefa',
                r'lembrar\s+de\s+fazer'
            ],
            'consultar_agenda': [
                r'qual\s+(?:é\s+)?(?:minha\s+)?agenda',
                r'que\s+tenho\s+(?:agendado\s+)?(?:hoje|amanh[ãa])',
                r'pr[oó]ximos\s+compromissos'
            ],
            'consultar_tarefas': [
                r'quais\s+(?:s[ãa]o\s+)?(?:minhas\s+)?tarefas',
                r'o\s+que\s+tenho\s+para\s+fazer',
                r'lista\s+de\s+tarefas'
            ]
        }
    
    def interpretar_comando(self, comando: str) -> Tuple[str, Dict[str, Any]]:
        """Interpreta um comando e retorna a ação e parâmetros"""
        comando_lower = comando.lower().strip()
        
        # Verifica padrões de agendamento
        for padrao in self.padroes['agendar_reuniao']:
            if re.search(padrao, comando_lower):
                return self._interpretar_agendamento(comando)
        
        # Verifica padrões de criação de tarefa
        for padrao in self.padroes['criar_tarefa']:
            if re.search(padrao, comando_lower):
                return self._interpretar_criacao_tarefa(comando)
        
        # Verifica padrões de consulta de agenda
        for padrao in self.padroes['consultar_agenda']:
            if re.search(padrao, comando_lower):
                return self._interpretar_consulta_agenda(comando)
        
        # Verifica padrões de consulta de tarefas
        for padrao in self.padroes['consultar_tarefas']:
            if re.search(padrao, comando_lower):
                return self._interpretar_consulta_tarefas(comando)
        
        return "comando_nao_reconhecido", {"comando": comando}
    
    def _interpretar_agendamento(self, comando: str) -> Tuple[str, Dict[str, Any]]:
        """Interpreta comandos de agendamento"""
        # Extrai informações do comando
        duracao = 60  # padrão 1 hora
        titulo = "Reunião"
        
        # Procura por duração
        duracao_match = re.search(r'(\d+)\s*(?:hora|hr|minuto|min)', comando.lower())
        if duracao_match:
            valor = int(duracao_match.group(1))
            if 'hora' in duracao_match.group(0) or 'hr' in duracao_match.group(0):
                duracao = valor * 60
            else:
                duracao = valor
        
        # Procura por título
        titulo_match = re.search(r'(?:sobre|acerca de|para)\s+(.+)', comando.lower())
        if titulo_match:
            titulo = titulo_match.group(1).strip()
        
        return "agendar_reuniao", {
            "titulo": titulo,
            "duracao": duracao
        }
    
    def _interpretar_criacao_tarefa(self, comando: str) -> Tuple[str, Dict[str, Any]]:
        """Interpreta comandos de criação de tarefa"""
        titulo = "Nova tarefa"
        prioridade = 3
        
        # Extrai título da tarefa
        titulo_match = re.search(r'(?:sobre|acerca de|para)\s+(.+)', comando.lower())
        if titulo_match:
            titulo = titulo_match.group(1).strip()
        
        # Verifica prioridade
        if re.search(r'urgente|alta|importante', comando.lower()):
            prioridade = 5
        elif re.search(r'baixa|n[ãa]o\s+urgente', comando.lower()):
            prioridade = 1
        
        return "criar_tarefa", {
            "titulo": titulo,
            "prioridade": prioridade
        }
    
    def _interpretar_consulta_agenda(self, comando: str) -> Tuple[str, Dict[str, Any]]:
        """Interpreta comandos de consulta de agenda"""
        periodo = "hoje"
        
        if re.search(r'amanh[ãa]', comando.lower()):
            periodo = "amanha"
        elif re.search(r'semana|pr[oó]ximos\s+dias', comando.lower()):
            periodo = "semana"
        
        return "consultar_agenda", {"periodo": periodo}
    
    def _interpretar_consulta_tarefas(self, comando: str) -> Tuple[str, Dict[str, Any]]:
        """Interpreta comandos de consulta de tarefas"""
        filtro = "todas"
        
        if re.search(r'pendentes|n[ãa]o\s+conclu[íi]das', comando.lower()):
            filtro = "pendentes"
        elif re.search(r'urgentes|alta\s+prioridade', comando.lower()):
            filtro = "urgentes"
        
        return "consultar_tarefas", {"filtro": filtro}


class AssistenteVirtual:
    """Assistente virtual principal que coordena todas as funcionalidades"""
    
    def __init__(self):
        self.base_conhecimento = BaseConhecimento()
        self.interpretador = InterpretadorComandos(self.base_conhecimento)
        self._configurar_regras()
    
    def _configurar_regras(self):
        """Configura as regras lógicas do assistente"""
        # Proposições
        usuario_disponivel = criar_proposicao("usuario_disponivel")
        pode_agendar = criar_proposicao("pode_agendar")
        horario_livre = criar_proposicao("horario_livre")
        evento_urgente = criar_proposicao("evento_urgente")
        
        # Regras
        regra1 = implica(horario_livre, pode_agendar)
        regra2 = implica(e(usuario_disponivel, horario_livre), pode_agendar)
        regra3 = implica(evento_urgente, nao(usuario_disponivel))
        
        self.base_conhecimento.adicionar_regra(regra1)
        self.base_conhecimento.adicionar_regra(regra2)
        self.base_conhecimento.adicionar_regra(regra3)
    
    def processar_comando(self, comando: str) -> str:
        """Processa um comando e retorna a resposta"""
        acao, parametros = self.interpretador.interpretar_comando(comando)
        
        if acao == "agendar_reuniao":
            return self._agendar_reuniao(parametros)
        elif acao == "criar_tarefa":
            return self._criar_tarefa(parametros)
        elif acao == "consultar_agenda":
            return self._consultar_agenda(parametros)
        elif acao == "consultar_tarefas":
            return self._consultar_tarefas(parametros)
        else:
            return "Desculpe, não entendi o comando. Tente ser mais específico."
    
    def _agendar_reuniao(self, parametros: Dict[str, Any]) -> str:
        """Agenda uma reunião usando lógica formal"""
        titulo = parametros.get("titulo", "Reunião")
        duracao = parametros.get("duracao", 60)
        
        # Verifica se pode agendar usando lógica formal
        horario_livre = self.base_conhecimento.encontrar_proximo_horario_livre(duracao)
        
        if horario_livre:
            evento = Evento(
                titulo=titulo,
                data=horario_livre,
                duracao=duracao
            )
            self.base_conhecimento.adicionar_evento(evento)
            
            return f"Reunião '{titulo}' agendada para {horario_livre.strftime('%d/%m/%Y às %H:%M')}"
        else:
            return "Não foi possível encontrar um horário livre nos próximos 7 dias."
    
    def _criar_tarefa(self, parametros: Dict[str, Any]) -> str:
        """Cria uma nova tarefa"""
        titulo = parametros.get("titulo", "Nova tarefa")
        prioridade = parametros.get("prioridade", 3)
        
        tarefa = Tarefa(
            titulo=titulo,
            prioridade=prioridade
        )
        self.base_conhecimento.adicionar_tarefa(tarefa)
        
        return f"Tarefa '{titulo}' criada com prioridade {prioridade}"
    
    def _consultar_agenda(self, parametros: Dict[str, Any]) -> str:
        """Consulta a agenda do usuário"""
        periodo = parametros.get("periodo", "hoje")
        agora = datetime.now()
        
        eventos_relevantes = []
        
        if periodo == "hoje":
            for evento in self.base_conhecimento.eventos:
                if evento.data.date() == agora.date():
                    eventos_relevantes.append(evento)
        elif periodo == "amanha":
            amanha = agora + timedelta(days=1)
            for evento in self.base_conhecimento.eventos:
                if evento.data.date() == amanha.date():
                    eventos_relevantes.append(evento)
        elif periodo == "semana":
            fim_semana = agora + timedelta(days=7)
            for evento in self.base_conhecimento.eventos:
                if agora <= evento.data <= fim_semana:
                    eventos_relevantes.append(evento)
        
        if not eventos_relevantes:
            return f"Não há eventos agendados para {periodo}."
        
        resposta = f"Eventos para {periodo}:\n"
        for evento in eventos_relevantes:
            resposta += f"- {evento.titulo}: {evento.data.strftime('%d/%m/%Y às %H:%M')}\n"
        
        return resposta.strip()
    
    def _consultar_tarefas(self, parametros: Dict[str, Any]) -> str:
        """Consulta as tarefas do usuário"""
        filtro = parametros.get("filtro", "todas")
        
        tarefas_filtradas = []
        
        if filtro == "pendentes":
            tarefas_filtradas = [t for t in self.base_conhecimento.tarefas if not t.concluida]
        elif filtro == "urgentes":
            tarefas_filtradas = [t for t in self.base_conhecimento.tarefas if t.prioridade >= 4 and not t.concluida]
        else:
            tarefas_filtradas = [t for t in self.base_conhecimento.tarefas if not t.concluida]
        
        if not tarefas_filtradas:
            return f"Não há tarefas {filtro}."
        
        resposta = f"Tarefas {filtro}:\n"
        for tarefa in sorted(tarefas_filtradas, key=lambda t: t.prioridade, reverse=True):
            resposta += f"- {tarefa.titulo} (Prioridade: {tarefa.prioridade})\n"
        
        return resposta.strip()
    
    def verificar_consistencia(self) -> bool:
        """Verifica a consistência da base de conhecimento"""
        # Verifica se há conflitos na agenda
        for i, evento1 in enumerate(self.base_conhecimento.eventos):
            for evento2 in self.base_conhecimento.eventos[i+1:]:
                fim1 = evento1.data + timedelta(minutes=evento1.duracao)
                fim2 = evento2.data + timedelta(minutes=evento2.duracao)
                
                if (evento1.data < fim2 and evento2.data < fim1):
                    return False  # Conflito encontrado
        
        return True


# Exemplo de uso
if __name__ == "__main__":
    assistente = AssistenteVirtual()
    
    # Testa comandos
    comandos = [
        "Agendar uma reunião para amanhã sobre projeto",
        "Criar uma tarefa urgente para revisar documentos",
        "Qual é minha agenda hoje?",
        "Quais são minhas tarefas pendentes?"
    ]
    
    print("=== Assistente Virtual com Lógica Formal ===\n")
    
    for comando in comandos:
        print(f"Usuário: {comando}")
        resposta = assistente.processar_comando(comando)
        print(f"Assistente: {resposta}\n")
    
    # Verifica consistência
    print(f"Base de conhecimento consistente: {assistente.verificar_consistencia()}")
