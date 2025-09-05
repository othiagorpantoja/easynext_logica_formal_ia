"""
Sistema de Lógica Proposicional
Implementa operadores lógicos básicos e tabelas de verdade
"""

from abc import ABC, abstractmethod
from typing import Dict, List, Set, Any
import itertools


class ExpressaoLogica(ABC):
    """Classe base para todas as expressões lógicas"""
    
    @abstractmethod
    def avaliar(self, interpretacao: Dict[str, bool]) -> bool:
        """Avalia a expressão com uma interpretação específica"""
        pass
    
    @abstractmethod
    def obter_variaveis(self) -> Set[str]:
        """Retorna o conjunto de variáveis na expressão"""
        pass
    
    @abstractmethod
    def __str__(self) -> str:
        """Representação string da expressão"""
        pass


class Proposicao(ExpressaoLogica):
    """Representa uma proposição atômica"""
    
    def __init__(self, nome: str):
        self.nome = nome
    
    def avaliar(self, interpretacao: Dict[str, bool]) -> bool:
        return interpretacao.get(self.nome, False)
    
    def obter_variaveis(self) -> Set[str]:
        return {self.nome}
    
    def __str__(self) -> str:
        return self.nome
    
    def __repr__(self) -> str:
        return f"Proposicao('{self.nome}')"


class OperadorBinario(ExpressaoLogica):
    """Classe base para operadores binários"""
    
    def __init__(self, esquerda: ExpressaoLogica, direita: ExpressaoLogica):
        self.esquerda = esquerda
        self.direita = direita
    
    def obter_variaveis(self) -> Set[str]:
        return self.esquerda.obter_variaveis() | self.direita.obter_variaveis()


class E(OperadorBinario):
    """Operador lógico E (∧)"""
    
    def avaliar(self, interpretacao: Dict[str, bool]) -> bool:
        return self.esquerda.avaliar(interpretacao) and self.direita.avaliar(interpretacao)
    
    def __str__(self) -> str:
        return f"({self.esquerda} ∧ {self.direita})"


class OU(OperadorBinario):
    """Operador lógico OU (∨)"""
    
    def avaliar(self, interpretacao: Dict[str, bool]) -> bool:
        return self.esquerda.avaliar(interpretacao) or self.direita.avaliar(interpretacao)
    
    def __str__(self) -> str:
        return f"({self.esquerda} ∨ {self.direita})"


class Implica(OperadorBinario):
    """Operador lógico IMPLICA (→)"""
    
    def avaliar(self, interpretacao: Dict[str, bool]) -> bool:
        # A → B é equivalente a ¬A ∨ B
        return not self.esquerda.avaliar(interpretacao) or self.direita.avaliar(interpretacao)
    
    def __str__(self) -> str:
        return f"({self.esquerda} → {self.direita})"


class Bicondicional(OperadorBinario):
    """Operador lógico BICONDICIONAL (↔)"""
    
    def avaliar(self, interpretacao: Dict[str, bool]) -> bool:
        return self.esquerda.avaliar(interpretacao) == self.direita.avaliar(interpretacao)
    
    def __str__(self) -> str:
        return f"({self.esquerda} ↔ {self.direita})"


class Nao(ExpressaoLogica):
    """Operador lógico NÃO (¬)"""
    
    def __init__(self, expressao: ExpressaoLogica):
        self.expressao = expressao
    
    def avaliar(self, interpretacao: Dict[str, bool]) -> bool:
        return not self.expressao.avaliar(interpretacao)
    
    def obter_variaveis(self) -> Set[str]:
        return self.expressao.obter_variaveis()
    
    def __str__(self) -> str:
        return f"¬{self.expressao}"


class TabelaVerdade:
    """Gera e exibe tabelas de verdade para expressões lógicas"""
    
    def __init__(self, expressao: ExpressaoLogica):
        self.expressao = expressao
        self.variaveis = sorted(list(expressao.obter_variaveis()))
    
    def gerar_tabela(self) -> List[Dict[str, Any]]:
        """Gera todas as combinações possíveis de valores de verdade"""
        tabela = []
        
        # Gera todas as combinações possíveis (2^n combinações)
        for valores in itertools.product([False, True], repeat=len(self.variaveis)):
            interpretacao = dict(zip(self.variaveis, valores))
            resultado = self.expressao.avaliar(interpretacao)
            
            linha = interpretacao.copy()
            linha['RESULTADO'] = resultado
            tabela.append(linha)
        
        return tabela
    
    def exibir_tabela(self):
        """Exibe a tabela de verdade formatada"""
        tabela = self.gerar_tabela()
        
        # Cabeçalho
        cabecalho = " | ".join(self.variaveis + ["RESULTADO"])
        print(cabecalho)
        print("-" * len(cabecalho))
        
        # Linhas
        for linha in tabela:
            valores = []
            for var in self.variaveis:
                valores.append("V" if linha[var] else "F")
            valores.append("V" if linha['RESULTADO'] else "F")
            print(" | ".join(valores))
    
    def eh_tautologia(self) -> bool:
        """Verifica se a expressão é uma tautologia (sempre verdadeira)"""
        return all(linha['RESULTADO'] for linha in self.gerar_tabela())
    
    def eh_contradicao(self) -> bool:
        """Verifica se a expressão é uma contradição (sempre falsa)"""
        return not any(linha['RESULTADO'] for linha in self.gerar_tabela())
    
    def eh_satisfativel(self) -> bool:
        """Verifica se a expressão é satisfatível (pelo menos uma interpretação verdadeira)"""
        return any(linha['RESULTADO'] for linha in self.gerar_tabela())


# Funções de conveniência para criar expressões
def criar_proposicao(nome: str) -> Proposicao:
    """Cria uma nova proposição"""
    return Proposicao(nome)


def e(esquerda: ExpressaoLogica, direita: ExpressaoLogica) -> E:
    """Cria uma expressão E"""
    return E(esquerda, direita)


def ou(esquerda: ExpressaoLogica, direita: ExpressaoLogica) -> OU:
    """Cria uma expressão OU"""
    return OU(esquerda, direita)


def implica(esquerda: ExpressaoLogica, direita: ExpressaoLogica) -> Implica:
    """Cria uma expressão IMPLICA"""
    return Implica(esquerda, direita)


def bicondicional(esquerda: ExpressaoLogica, direita: ExpressaoLogica) -> Bicondicional:
    """Cria uma expressão BICONDICIONAL"""
    return Bicondicional(esquerda, direita)


def nao(expressao: ExpressaoLogica) -> Nao:
    """Cria uma expressão NÃO"""
    return Nao(expressao)


# Exemplo de uso
if __name__ == "__main__":
    # Exemplo: "Se chover, então o solo ficará molhado"
    chuva = criar_proposicao("chuva")
    solo_molhado = criar_proposicao("solo_molhado")
    regra = implica(chuva, solo_molhado)
    
    print(f"Expressão: {regra}")
    print("\nTabela de Verdade:")
    tabela = TabelaVerdade(regra)
    tabela.exibir_tabela()
    
    print(f"\nÉ tautologia: {tabela.eh_tautologia()}")
    print(f"É contradição: {tabela.eh_contradicao()}")
    print(f"É satisfatível: {tabela.eh_satisfativel()}")
    
    # Teste com interpretação específica
    interpretacao = {"chuva": True, "solo_molhado": False}
    print(f"\nCom chuva=True e solo_molhado=False: {regra.avaliar(interpretacao)}")
