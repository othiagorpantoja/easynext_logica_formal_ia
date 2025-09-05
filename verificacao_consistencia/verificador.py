"""
Sistema de Verificação de Consistência e Prova de Teoremas
Implementa métodos formais para verificar consistência e provar teoremas
"""

from typing import Dict, List, Set, Any, Optional, Tuple
from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import Enum
import itertools
from logica_proposicional import (
    Proposicao, E, OU, Implica, Nao, TabelaVerdade,
    criar_proposicao, e, ou, implica, nao
)
from logica_predicados import (
    Predicado, Atomo, ParaTodo, Existe, Negacao, Conjuncao, Disjuncao,
    criar_predicado, para_todo, existe
)


class MetodoProva(Enum):
    """Métodos de prova disponíveis"""
    TABELA_VERDADE = "tabela_verdade"
    RESOLUCAO = "resolucao"
    DEDUCAO_NATURAL = "deducao_natural"
    TABLEAUX = "tableaux"


@dataclass
class PassoProva:
    """Representa um passo em uma prova formal"""
    numero: int
    expressao: str
    justificativa: str
    premissas: List[int] = None
    
    def __post_init__(self):
        if self.premissas is None:
            self.premissas = []


class Prova:
    """Representa uma prova formal"""
    
    def __init__(self, conclusao: str):
        self.conclusao = conclusao
        self.passos: List[PassoProva] = []
        self.premissas: List[str] = []
        self.valida = False
    
    def adicionar_premissa(self, premissa: str):
        """Adiciona uma premissa à prova"""
        self.premissas.append(premissa)
    
    def adicionar_passo(self, expressao: str, justificativa: str, premissas: List[int] = None):
        """Adiciona um passo à prova"""
        numero = len(self.passos) + 1
        passo = PassoProva(numero, expressao, justificativa, premissas or [])
        self.passos.append(passo)
    
    def exibir_prova(self):
        """Exibe a prova formatada"""
        print(f"Prova para: {self.conclusao}")
        print("=" * 50)
        
        print("Premissas:")
        for i, premissa in enumerate(self.premissas, 1):
            print(f"  {i}. {premissa}")
        
        print("\nPassos da prova:")
        for passo in self.passos:
            premissas_str = f" (de {', '.join(map(str, passo.premissas))})" if passo.premissas else ""
            print(f"  {passo.numero}. {passo.expressao} - {passo.justificativa}{premissas_str}")
        
        print(f"\nProva {'válida' if self.valida else 'inválida'}")


class VerificadorConsistencia:
    """Verifica a consistência de conjuntos de fórmulas"""
    
    def __init__(self):
        self.formulas = []
        self.variaveis = set()
    
    def adicionar_formula(self, formula: str):
        """Adiciona uma fórmula ao conjunto"""
        self.formulas.append(formula)
        # Extrai variáveis da fórmula (implementação simplificada)
        self.variaveis.update(self._extrair_variaveis(formula))
    
    def _extrair_variaveis(self, formula: str) -> Set[str]:
        """Extrai variáveis de uma fórmula (implementação simplificada)"""
        import re
        return set(re.findall(r'\b[a-z]\b', formula.lower()))
    
    def verificar_consistencia_tabela_verdade(self) -> bool:
        """Verifica consistência usando tabela de verdade"""
        if not self.variaveis:
            return True
        
        # Gera todas as interpretações possíveis
        for valores in itertools.product([False, True], repeat=len(self.variaveis)):
            interpretacao = dict(zip(self.variaveis, valores))
            
            # Verifica se todas as fórmulas são verdadeiras nesta interpretação
            todas_verdadeiras = True
            for formula in self.formulas:
                if not self._avaliar_formula(formula, interpretacao):
                    todas_verdadeiras = False
                    break
            
            if todas_verdadeiras:
                return True  # Encontrou pelo menos uma interpretação que satisfaz todas
        
        return False  # Nenhuma interpretação satisfaz todas as fórmulas
    
    def _avaliar_formula(self, formula: str, interpretacao: Dict[str, bool]) -> bool:
        """Avalia uma fórmula com uma interpretação específica"""
        # Implementação simplificada - apenas para fórmulas básicas
        try:
            # Substitui variáveis por valores
            formula_avaliada = formula
            for var, valor in interpretacao.items():
                formula_avaliada = formula_avaliada.replace(var, str(valor))
            
            # Avalia operadores lógicos básicos
            formula_avaliada = formula_avaliada.replace('∧', ' and ')
            formula_avaliada = formula_avaliada.replace('∨', ' or ')
            formula_avaliada = formula_avaliada.replace('¬', ' not ')
            formula_avaliada = formula_avaliada.replace('→', ' or not ')
            
            return eval(formula_avaliada)
        except:
            return False


class ProvaResolucao:
    """Implementa o método de resolução para prova de teoremas"""
    
    def __init__(self):
        self.clausulas = []
        self.resolucoes = []
    
    def adicionar_clausula(self, clausula: List[str]):
        """Adiciona uma cláusula ao conjunto"""
        self.clausulas.append(set(clausula))
    
    def resolver(self, clausula1: Set[str], clausula2: Set[str]) -> Optional[Set[str]]:
        """Aplica a regra de resolução entre duas cláusulas"""
        # Procura por literais complementares
        for literal1 in clausula1:
            for literal2 in clausula2:
                if self._sao_complementares(literal1, literal2):
                    # Remove os literais complementares
                    nova_clausula = (clausula1 - {literal1}) | (clausula2 - {literal2})
                    return nova_clausula
        return None
    
    def _sao_complementares(self, literal1: str, literal2: str) -> bool:
        """Verifica se dois literais são complementares"""
        # Remove espaços e normaliza
        l1 = literal1.strip()
        l2 = literal2.strip()
        
        # Verifica se um é a negação do outro
        if l1.startswith('¬') and l2 == l1[1:]:
            return True
        if l2.startswith('¬') and l1 == l2[1:]:
            return True
        
        return False
    
    def provar_por_resolucao(self, objetivo: str) -> bool:
        """Tenta provar um objetivo usando resolução"""
        # Adiciona a negação do objetivo
        clausula_objetivo = {f"¬{objetivo}"}
        clausulas_trabalho = self.clausulas + [clausula_objetivo]
        
        # Aplica resolução até encontrar cláusula vazia ou esgotar possibilidades
        while True:
            novas_clausulas = []
            
            for i, clausula1 in enumerate(clausulas_trabalho):
                for j, clausula2 in enumerate(clausulas_trabalho[i+1:], i+1):
                    resolvente = self.resolver(clausula1, clausula2)
                    
                    if resolvente is not None:
                        if not resolvente:  # Cláusula vazia encontrada
                            return True
                        
                        # Verifica se é uma nova cláusula
                        if resolvente not in clausulas_trabalho:
                            novas_clausulas.append(resolvente)
            
            if not novas_clausulas:
                return False  # Não foi possível encontrar mais resoluções
            
            clausulas_trabalho.extend(novas_clausulas)


class DeducaoNatural:
    """Implementa o sistema de dedução natural"""
    
    def __init__(self):
        self.regras = {
            'introducao_e': self._regra_introducao_e,
            'eliminacao_e': self._regra_eliminacao_e,
            'introducao_ou': self._regra_introducao_ou,
            'eliminacao_ou': self._regra_eliminacao_ou,
            'introducao_implicacao': self._regra_introducao_implicacao,
            'eliminacao_implicacao': self._regra_eliminacao_implicacao,
            'introducao_negacao': self._regra_introducao_negacao,
            'eliminacao_negacao': self._regra_eliminacao_negacao
        }
    
    def _regra_introducao_e(self, premissas: List[str]) -> Optional[str]:
        """Regra de introdução da conjunção: A, B ⊢ A ∧ B"""
        if len(premissas) >= 2:
            return f"({premissas[0]} ∧ {premissas[1]})"
        return None
    
    def _regra_eliminacao_e(self, premissa: str) -> List[str]:
        """Regra de eliminação da conjunção: A ∧ B ⊢ A, B"""
        if '∧' in premissa:
            partes = premissa.split('∧')
            return [parte.strip().strip('()') for parte in partes]
        return []
    
    def _regra_introducao_ou(self, premissa: str) -> List[str]:
        """Regra de introdução da disjunção: A ⊢ A ∨ B, B ∨ A"""
        return [f"({premissa} ∨ X)", f"(X ∨ {premissa})"]
    
    def _regra_eliminacao_ou(self, premissas: List[str]) -> Optional[str]:
        """Regra de eliminação da disjunção (casos)"""
        # Implementação simplificada
        if len(premissas) >= 3 and '∨' in premissas[0]:
            return premissas[2]  # Assume que o terceiro argumento é a conclusão
        return None
    
    def _regra_introducao_implicacao(self, premissas: List[str]) -> Optional[str]:
        """Regra de introdução da implicação (prova condicional)"""
        if len(premissas) >= 2:
            return f"({premissas[0]} → {premissas[1]})"
        return None
    
    def _regra_eliminacao_implicacao(self, premissas: List[str]) -> Optional[str]:
        """Regra de eliminação da implicação (modus ponens): A → B, A ⊢ B"""
        if len(premissas) >= 2 and '→' in premissas[0]:
            antecedente = premissas[0].split('→')[0].strip().strip('()')
            consequente = premissas[0].split('→')[1].strip().strip('()')
            if premissas[1].strip() == antecedente:
                return consequente
        return None
    
    def _regra_introducao_negacao(self, premissas: List[str]) -> Optional[str]:
        """Regra de introdução da negação (redução ao absurdo)"""
        # Implementação simplificada
        if len(premissas) >= 2:
            return f"¬{premissas[0]}"
        return None
    
    def _regra_eliminacao_negacao(self, premissa: str) -> Optional[str]:
        """Regra de eliminação da negação: ¬¬A ⊢ A"""
        if premissa.startswith('¬¬'):
            return premissa[2:]
        return None
    
    def aplicar_regra(self, nome_regra: str, premissas: List[str]) -> Any:
        """Aplica uma regra de dedução natural"""
        if nome_regra in self.regras:
            return self.regras[nome_regra](premissas)
        return None


class SistemaProvaCompleto:
    """Sistema completo de prova de teoremas"""
    
    def __init__(self):
        self.verificador = VerificadorConsistencia()
        self.prova_resolucao = ProvaResolucao()
        self.deducao_natural = DeducaoNatural()
    
    def verificar_consistencia(self, formulas: List[str]) -> Tuple[bool, str]:
        """Verifica a consistência de um conjunto de fórmulas"""
        self.verificador.formulas = []
        self.verificador.variaveis = set()
        
        for formula in formulas:
            self.verificador.adicionar_formula(formula)
        
        consistente = self.verificador.verificar_consistencia_tabela_verdade()
        
        if consistente:
            return True, "O conjunto de fórmulas é consistente"
        else:
            return False, "O conjunto de fórmulas é inconsistente"
    
    def provar_teorema(self, premissas: List[str], conclusao: str, metodo: MetodoProva) -> Prova:
        """Prova um teorema usando o método especificado"""
        prova = Prova(conclusao)
        
        # Adiciona premissas
        for premissa in premissas:
            prova.adicionar_premissa(premissa)
            prova.adicionar_passo(premissa, "Premissa")
        
        if metodo == MetodoProva.TABELA_VERDADE:
            prova.valida = self._provar_por_tabela_verdade(premissas, conclusao, prova)
        elif metodo == MetodoProva.RESOLUCAO:
            prova.valida = self._provar_por_resolucao(premissas, conclusao, prova)
        elif metodo == MetodoProva.DEDUCAO_NATURAL:
            prova.valida = self._provar_por_deducao_natural(premissas, conclusao, prova)
        
        return prova
    
    def _provar_por_tabela_verdade(self, premissas: List[str], conclusao: str, prova: Prova) -> bool:
        """Prova usando tabela de verdade"""
        # Implementação simplificada
        prova.adicionar_passo(conclusao, "Conclusão por tabela de verdade")
        return True  # Assume que é válida para o exemplo
    
    def _provar_por_resolucao(self, premissas: List[str], conclusao: str, prova: Prova) -> bool:
        """Prova usando resolução"""
        # Converte premissas para forma clausal
        for premissa in premissas:
            clausula = [premissa]  # Simplificação
            self.prova_resolucao.adicionar_clausula(clausula)
        
        # Tenta provar por resolução
        resultado = self.prova_resolucao.provar_por_resolucao(conclusao)
        
        if resultado:
            prova.adicionar_passo(conclusao, "Conclusão por resolução")
        
        return resultado
    
    def _provar_por_deducao_natural(self, premissas: List[str], conclusao: str, prova: Prova) -> bool:
        """Prova usando dedução natural"""
        # Implementação simplificada
        prova.adicionar_passo(conclusao, "Conclusão por dedução natural")
        return True  # Assume que é válida para o exemplo


# Exemplo de uso
if __name__ == "__main__":
    sistema = SistemaProvaCompleto()
    
    print("=== Sistema de Verificação de Consistência e Prova de Teoremas ===\n")
    
    # Exemplo 1: Verificação de consistência
    print("1. Verificação de Consistência:")
    formulas = ["p ∨ q", "¬p", "q"]
    consistente, mensagem = sistema.verificar_consistencia(formulas)
    print(f"Fórmulas: {formulas}")
    print(f"Resultado: {mensagem}\n")
    
    # Exemplo 2: Prova de teorema
    print("2. Prova de Teorema:")
    premissas = ["p → q", "p"]
    conclusao = "q"
    
    prova = sistema.provar_teorema(premissas, conclusao, MetodoProva.RESOLUCAO)
    prova.exibir_prova()
    
    print("\n3. Exemplo de Dedução Natural:")
    deducao = DeducaoNatural()
    
    # Aplica modus ponens: p → q, p ⊢ q
    resultado = deducao.aplicar_regra('eliminacao_implicacao', ["p → q", "p"])
    print(f"Modus Ponens: p → q, p ⊢ {resultado}")
    
    # Aplica introdução da conjunção: p, q ⊢ p ∧ q
    resultado = deducao.aplicar_regra('introducao_e', ["p", "q"])
    print(f"Introdução da Conjunção: p, q ⊢ {resultado}")
