# Instruções de Uso - Lógica Formal em IA

## Visão Geral

Este projeto implementa sistemas de lógica formal aplicados à Inteligência Artificial, demonstrando como a lógica proposicional e de predicados podem ser utilizadas para criar sistemas de raciocínio automático, tomada de decisões e verificação de consistência.

## Estrutura do Projeto

```
easynext_logica_formal_ia/
├── logica_proposicional/          # Sistema de lógica proposicional
│   ├── __init__.py
│   └── proposicao.py
├── logica_predicados/             # Sistema de lógica de predicados
│   ├── __init__.py
│   └── predicado.py
├── assistente_virtual/            # Assistente com automação de decisões
│   ├── __init__.py
│   └── assistente.py
├── planejamento_robotico/         # Sistema de planejamento para robótica
│   ├── __init__.py
│   └── planejador.py
├── verificacao_consistencia/      # Verificação de consistência e provas
│   ├── __init__.py
│   └── verificador.py
├── exemplos/                      # Exemplos e demonstrações
│   ├── demonstracao.py
│   └── casos_uso.py
├── README.md                      # Documentação principal
├── requirements.txt               # Dependências
├── teste_simples.py              # Teste básico
└── INSTRUCOES_USO.md             # Este arquivo
```

## Como Executar

### Pré-requisitos

1. **Python 3.8 ou superior** instalado no sistema
2. **Dependências** listadas em `requirements.txt`

### Instalação

1. Clone ou baixe o repositório
2. Navegue até o diretório do projeto
3. Instale as dependências (opcional):
   ```bash
   pip install -r requirements.txt
   ```

### Execução dos Exemplos

#### 1. Teste Simples
```bash
python teste_simples.py
```
Este arquivo contém um teste básico que não requer dependências externas.

#### 2. Demonstração Completa
```bash
python exemplos/demonstracao.py
```
Executa todas as demonstrações dos sistemas implementados.

#### 3. Casos de Uso Práticos
```bash
python exemplos/casos_uso.py
```
Demonstra aplicações práticas em diferentes domínios.

## Módulos Principais

### 1. Lógica Proposicional (`logica_proposicional/`)

**Funcionalidades:**
- Operadores lógicos: E (∧), OU (∨), NÃO (¬), IMPLICA (→), BICONDICIONAL (↔)
- Tabelas de verdade
- Verificação de tautologias, contradições e satisfatibilidade

**Exemplo de uso:**
```python
from logica_proposicional import criar_proposicao, implica

# Cria proposições
chuva = criar_proposicao("chuva")
solo_molhado = criar_proposicao("solo_molhado")

# Cria regra: "Se chover, então o solo ficará molhado"
regra = implica(chuva, solo_molhado)

# Avalia com interpretação específica
interpretacao = {"chuva": True, "solo_molhado": False}
resultado = regra.avaliar(interpretacao)
```

### 2. Lógica de Predicados (`logica_predicados/`)

**Funcionalidades:**
- Predicados n-ários
- Quantificadores universal (∀) e existencial (∃)
- Sistema de recomendação baseado em regras
- Inferência automática

**Exemplo de uso:**
```python
from logica_predicados import criar_predicado, para_todo, existe

# Cria predicados
gosta_de = criar_predicado("gosta_de", 2)
tem_genero = criar_predicado("tem_genero", 2)

# Cria regra: "Para todo usuário e filme, se usuário gosta do gênero e filme tem o gênero, então usuário gostará do filme"
regra = para_todo("u", para_todo("f", 
    implica(
        e(gosta_de("u", "acao"), tem_genero("f", "acao")),
        gosta_de("u", "f")
    )
))
```

### 3. Assistente Virtual (`assistente_virtual/`)

**Funcionalidades:**
- Interpretação de comandos em linguagem natural
- Agendamento automático de reuniões
- Criação e gerenciamento de tarefas
- Verificação de consistência da agenda

**Exemplo de uso:**
```python
from assistente_virtual import AssistenteVirtual

assistente = AssistenteVirtual()

# Processa comandos
resposta = assistente.processar_comando("Agendar reunião para amanhã")
print(resposta)
```

### 4. Planejamento Robótico (`planejamento_robotico/`)

**Funcionalidades:**
- Planejamento de ações baseado em lógica
- Algoritmo A* para busca de caminhos
- Verificação de consistência de planos
- Simulação de ambiente robótico

**Exemplo de uso:**
```python
from planejamento_robotico import Ambiente, SistemaRoboCompleto

# Cria ambiente
ambiente = Ambiente(5, 5)
ambiente.adicionar_robo("robo1", Posicao(0, 0))

# Cria sistema de robô
sistema = SistemaRoboCompleto("robo1", ambiente)

# Executa missão
sucesso = sistema.executar_missao("objeto_limpo")
```

### 5. Verificação de Consistência (`verificacao_consistencia/`)

**Funcionalidades:**
- Verificação de consistência usando tabela de verdade
- Prova de teoremas por resolução
- Dedução natural
- Métodos formais de verificação

**Exemplo de uso:**
```python
from verificacao_consistencia import SistemaProvaCompleto, MetodoProva

sistema = SistemaProvaCompleto()

# Verifica consistência
formulas = ["p ∨ q", "¬p", "q"]
consistente, mensagem = sistema.verificar_consistencia(formulas)

# Prova teorema
premissas = ["p → q", "p"]
conclusao = "q"
prova = sistema.provar_teorema(premissas, conclusao, MetodoProva.RESOLUCAO)
```

## Casos de Uso Implementados

### 1. Sistema de Segurança Inteligente
- Monitoramento de sensores
- Ativação automática de alarmes
- Verificação de autorização de usuários

### 2. Sistema de Diagnóstico Médico
- Análise de sintomas
- Inferência de doenças
- Avaliação de fatores de risco

### 3. Assistente Pessoal
- Agendamento de reuniões
- Gerenciamento de tarefas
- Análise de produtividade

### 4. Robô de Limpeza
- Planejamento de rotas
- Detecção de objetos sujos
- Execução de ações de limpeza

### 5. Sistema de Controle de Qualidade
- Avaliação de produtos
- Verificação de especificações
- Aprovação para venda

## Conceitos Demonstrados

### Lógica Proposicional
- **Tautologia**: Fórmula sempre verdadeira
- **Contradição**: Fórmula sempre falsa
- **Satisfatibilidade**: Fórmula verdadeira em pelo menos uma interpretação
- **Equivalência**: Fórmulas com mesmas tabelas de verdade

### Lógica de Predicados
- **Predicados**: Propriedades e relações entre objetos
- **Quantificadores**: Universal (∀) e existencial (∃)
- **Variáveis**: Objetos genéricos
- **Constantes**: Objetos específicos

### Aplicações em IA
- **Representação de Conhecimento**: Como estruturar informações
- **Raciocínio Automático**: Como inferir novas informações
- **Tomada de Decisões**: Como escolher ações baseadas em regras
- **Verificação de Consistência**: Como garantir que o sistema é coerente

## Benefícios da Lógica Formal em IA

1. **Precisão**: Representação exata e não ambígua do conhecimento
2. **Verificabilidade**: Possibilidade de verificar a correção do raciocínio
3. **Automação**: Raciocínio automático baseado em regras
4. **Escalabilidade**: Sistemas que podem crescer mantendo a consistência
5. **Transparência**: Raciocínio explicável e auditável

## Limitações e Considerações

1. **Complexidade Computacional**: Alguns problemas podem ser computacionalmente caros
2. **Representação de Incerteza**: Lógica clássica não lida bem com incerteza
3. **Conhecimento Incompleto**: Dificuldade em lidar com informações parciais
4. **Aprendizado**: Lógica formal tradicional não aprende automaticamente

## Extensões Possíveis

1. **Lógica Difusa**: Para lidar com incerteza
2. **Lógica Temporal**: Para raciocínio sobre tempo
3. **Lógica Modal**: Para raciocínio sobre possibilidade e necessidade
4. **Machine Learning**: Combinação com técnicas de aprendizado
5. **Processamento de Linguagem Natural**: Interface mais natural

## Conclusão

Este projeto demonstra como a lógica formal fornece uma base sólida para o desenvolvimento de sistemas de IA robustos e confiáveis. Através de exemplos práticos e implementações funcionais, mostra como conceitos teóricos podem ser aplicados em problemas reais, desde assistentes virtuais até sistemas robóticos complexos.

A lógica formal continua sendo fundamental na IA moderna, especialmente em aplicações que requerem raciocínio preciso, verificação de propriedades e sistemas críticos onde a confiabilidade é essencial.
