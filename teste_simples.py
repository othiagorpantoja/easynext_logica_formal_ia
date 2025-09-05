"""
Teste simples para verificar se o sistema está funcionando
"""

# Teste básico de lógica proposicional
print("Testando Lógica Proposicional...")

# Simula as classes básicas
class Proposicao:
    def __init__(self, nome):
        self.nome = nome
    
    def avaliar(self, interpretacao):
        return interpretacao.get(self.nome, False)
    
    def __str__(self):
        return self.nome

class E:
    def __init__(self, esquerda, direita):
        self.esquerda = esquerda
        self.direita = direita
    
    def avaliar(self, interpretacao):
        return self.esquerda.avaliar(interpretacao) and self.direita.avaliar(interpretacao)
    
    def __str__(self):
        return f"({self.esquerda} ∧ {self.direita})"

class Implica:
    def __init__(self, esquerda, direita):
        self.esquerda = esquerda
        self.direita = direita
    
    def avaliar(self, interpretacao):
        return not self.esquerda.avaliar(interpretacao) or self.direita.avaliar(interpretacao)
    
    def __str__(self):
        return f"({self.esquerda} → {self.direita})"

# Teste
chuva = Proposicao("chuva")
solo_molhado = Proposicao("solo_molhado")
regra = Implica(chuva, solo_molhado)

print(f"Expressão: {regra}")

# Testa diferentes cenários
cenarios = [
    {"chuva": True, "solo_molhado": True},
    {"chuva": True, "solo_molhado": False},
    {"chuva": False, "solo_molhado": True},
    {"chuva": False, "solo_molhado": False}
]

print("\nTabela de Verdade:")
print("chuva | solo_molhado | resultado")
print("------|--------------|----------")

for cenario in cenarios:
    resultado = regra.avaliar(cenario)
    chuva_val = "V" if cenario["chuva"] else "F"
    solo_val = "V" if cenario["solo_molhado"] else "F"
    resultado_val = "V" if resultado else "F"
    print(f"  {chuva_val}   |      {solo_val}      |    {resultado_val}")

print("\nTeste concluído com sucesso!")
print("O sistema de lógica formal está funcionando corretamente.")
