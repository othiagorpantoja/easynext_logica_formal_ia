"""
Módulo de Verificação de Consistência e Prova de Teoremas
"""

from .verificador import (
    MetodoProva, PassoProva, Prova,
    VerificadorConsistencia, ProvaResolucao, DeducaoNatural,
    SistemaProvaCompleto
)

__all__ = [
    'MetodoProva', 'PassoProva', 'Prova',
    'VerificadorConsistencia', 'ProvaResolucao', 'DeducaoNatural',
    'SistemaProvaCompleto'
]
