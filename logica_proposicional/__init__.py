"""
Módulo de Lógica Proposicional
"""

from .proposicao import (
    Proposicao, E, OU, Implica, Bicondicional, Nao,
    TabelaVerdade,
    criar_proposicao, e, ou, implica, bicondicional, nao
)

__all__ = [
    'Proposicao', 'E', 'OU', 'Implica', 'Bicondicional', 'Nao',
    'TabelaVerdade',
    'criar_proposicao', 'e', 'ou', 'implica', 'bicondicional', 'nao'
]
