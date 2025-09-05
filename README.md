# Lógica Formal em Inteligência Artificial

Este repositório contém implementações práticas de lógica formal aplicada à Inteligência Artificial, demonstrando como sistemas formais podem ser utilizados para raciocínio automático, tomada de decisões e verificação de consistência.

## Estrutura do Projeto

```
├── logica_proposicional/     # Implementação da lógica proposicional
├── logica_predicados/        # Sistema de lógica de predicados
├── assistente_virtual/       # Exemplo de automação de decisões
├── planejamento_robotico/    # Sistema de planejamento para robótica
├── verificacao_consistencia/ # Ferramentas de verificação e prova
└── exemplos/                 # Casos de uso práticos
```

## Conceitos Implementados

### Lógica Proposicional
- Operadores lógicos: E (∧), OU (∨), NÃO (¬), IMPLICA (→), BICONDICIONAL (↔)
- Tabelas de verdade
- Simplificação de expressões
- Verificação de tautologias e contradições

### Lógica de Predicados
- Predicados e quantificadores (∀, ∃)
- Variáveis e constantes
- Regras de inferência
- Resolução de problemas complexos

### Aplicações Práticas
- **Assistente Virtual**: Automação de decisões baseada em regras
- **Planejamento Robótico**: Sequenciamento de ações usando lógica
- **Sistema de Recomendações**: Lógica de predicados para inferir preferências
- **Verificação de Consistência**: Prova de teoremas e validação de argumentos

## Exemplos de Uso

### Lógica Proposicional
```python
# Exemplo: "Se chover, então o solo ficará molhado"
chuva = Proposicao("chuva")
solo_molhado = Proposicao("solo_molhado")
regra = chuva >> solo_molhado  # Implicação

# Verificar se a regra é válida
if regra.avaliar({"chuva": True}):
    print("O solo ficará molhado")
```

### Lógica de Predicados
```python
# Exemplo: Sistema de recomendação de filmes
gosta_de = Predicado("gosta_de", 2)
tem_genero = Predicado("tem_genero", 2)

# Regra: Se usuário gosta de ação e filme é de ação, então usuário gostará do filme
regra = ParaTodo("u", ParaTodo("f", 
    (gosta_de("u", "acao") & tem_genero("f", "acao")) >> gosta_de("u", "f")
))
```

## Tecnologias Utilizadas
- Python 3.8+
- SymPy (para manipulação simbólica)
- NetworkX (para grafos de dependências)
- Pytest (para testes)

## Como Executar

1. Clone o repositório
2. Instale as dependências: `pip install -r requirements.txt`
3. Execute os exemplos: `python exemplos/demonstracao.py`

## Objetivos de Aprendizado

- Compreender a estruturação sistemática de raciocínios
- Aplicar lógica formal em problemas de IA
- Implementar sistemas de inferência automática
- Desenvolver ferramentas de verificação de consistência
- Criar sistemas de tomada de decisão baseados em regras

## Contribuições

Este projeto é educacional e está aberto para contribuições que demonstrem novos aspectos da lógica formal em IA.
