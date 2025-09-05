"""
Módulo de Lógica de Predicados
"""

from .predicado import (
    Predicado, Atomo, Termo,
    Negacao, Conjuncao, Disjuncao, Implicacao,
    ParaTodo, Existe,
    SistemaRecomendacao,
    criar_predicado, criar_variavel, criar_constante,
    para_todo, existe
)

__all__ = [
    'Predicado', 'Atomo', 'Termo',
    'Negacao', 'Conjuncao', 'Disjuncao', 'Implicacao',
    'ParaTodo', 'Existe',
    'SistemaRecomendacao',
    'criar_predicado', 'criar_variavel', 'criar_constante',
    'para_todo', 'existe'
]
