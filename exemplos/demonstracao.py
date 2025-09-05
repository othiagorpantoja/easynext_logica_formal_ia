"""
Demonstração Completa dos Sistemas de Lógica Formal em IA
Este arquivo demonstra todas as funcionalidades implementadas
"""

import sys
import os

# Adiciona os diretórios do projeto ao path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from logica_proposicional import (
    criar_proposicao, e, ou, implica, nao, TabelaVerdade
)
from logica_predicados import (
    criar_predicado, criar_variavel, para_todo, existe,
    SistemaRecomendacao
)
from assistente_virtual import AssistenteVirtual
from planejamento_robotico import (
    Ambiente, Objeto, Posicao, Estado, SistemaRoboCompleto
)
from verificacao_consistencia import (
    SistemaProvaCompleto, MetodoProva
)


def demonstrar_logica_proposicional():
    """Demonstra o sistema de lógica proposicional"""
    print("=" * 60)
    print("DEMONSTRAÇÃO: LÓGICA PROPOSICIONAL")
    print("=" * 60)
    
    # Exemplo 1: "Se chover, então o solo ficará molhado"
    print("\n1. Exemplo: 'Se chover, então o solo ficará molhado'")
    chuva = criar_proposicao("chuva")
    solo_molhado = criar_proposicao("solo_molhado")
    regra = implica(chuva, solo_molhado)
    
    print(f"Expressão: {regra}")
    print("\nTabela de Verdade:")
    tabela = TabelaVerdade(regra)
    tabela.exibir_tabela()
    
    print(f"\nAnálise:")
    print(f"- É tautologia: {tabela.eh_tautologia()}")
    print(f"- É contradição: {tabela.eh_contradicao()}")
    print(f"- É satisfatível: {tabela.eh_satisfativel()}")
    
    # Exemplo 2: Lei de De Morgan
    print("\n\n2. Exemplo: Lei de De Morgan ¬(A ∧ B) ↔ (¬A ∨ ¬B)")
    A = criar_proposicao("A")
    B = criar_proposicao("B")
    
    lado_esquerdo = nao(e(A, B))
    lado_direito = ou(nao(A), nao(B))
    lei_de_morgan = e(lado_esquerdo, lado_direito)
    
    print(f"Expressão: {lei_de_morgan}")
    print("\nTabela de Verdade:")
    tabela_dm = TabelaVerdade(lei_de_morgan)
    tabela_dm.exibir_tabela()
    print(f"\nÉ tautologia: {tabela_dm.eh_tautologia()}")


def demonstrar_logica_predicados():
    """Demonstra o sistema de lógica de predicados"""
    print("\n" + "=" * 60)
    print("DEMONSTRAÇÃO: LÓGICA DE PREDICADOS")
    print("=" * 60)
    
    # Exemplo 1: Sistema de recomendação
    print("\n1. Sistema de Recomendação de Filmes")
    sistema = SistemaRecomendacao()
    
    # Adiciona fatos sobre usuários e filmes
    sistema.adicionar_fato(sistema.gosta_de("joao", "acao"))
    sistema.adicionar_fato(sistema.gosta_de("maria", "comedia"))
    sistema.adicionar_fato(sistema.gosta_de("pedro", "drama"))
    
    sistema.adicionar_fato(sistema.tem_genero("filme1", "acao"))
    sistema.adicionar_fato(sistema.tem_genero("filme2", "comedia"))
    sistema.adicionar_fato(sistema.tem_genero("filme3", "acao"))
    sistema.adicionar_fato(sistema.tem_genero("filme4", "drama"))
    
    sistema.adicionar_fato(sistema.assistiu("joao", "filme1"))
    sistema.adicionar_fato(sistema.similar("filme1", "filme3"))
    
    # Domínio de filmes
    filmes = {"filme1", "filme2", "filme3", "filme4", "filme5"}
    
    # Inferir recomendações
    print("Recomendações geradas:")
    for usuario in ["joao", "maria", "pedro"]:
        recomendacoes = sistema.inferir_recomendacoes(usuario, filmes)
        print(f"- {usuario.capitalize()}: {recomendacoes}")
    
    # Exemplo 2: Quantificadores
    print("\n\n2. Exemplo com Quantificadores")
    x = criar_variavel("x")
    y = criar_variavel("y")
    
    # ∀x ∃y gosta_de(x, y) - "Para todo x, existe y tal que x gosta de y"
    expressao = para_todo("x", existe("y", sistema.gosta_de(x, y)))
    print(f"Expressão: {expressao}")
    
    # Interpretação de teste
    interpretacao = {
        'dominio': {"joao", "maria", "pedro", "filme1", "filme2", "filme3"},
        'gosta_de': {("joao", "filme1"), ("maria", "filme2"), ("pedro", "filme3")}
    }
    
    resultado = expressao.avaliar(interpretacao)
    print(f"Resultado: {resultado}")


def demonstrar_assistente_virtual():
    """Demonstra o assistente virtual"""
    print("\n" + "=" * 60)
    print("DEMONSTRAÇÃO: ASSISTENTE VIRTUAL")
    print("=" * 60)
    
    assistente = AssistenteVirtual()
    
    print("\nComandos de teste:")
    comandos = [
        "Agendar uma reunião para amanhã sobre projeto de IA",
        "Criar uma tarefa urgente para revisar documentos",
        "Qual é minha agenda hoje?",
        "Quais são minhas tarefas pendentes?",
        "Agendar uma reunião de 2 horas sobre planejamento"
    ]
    
    for i, comando in enumerate(comandos, 1):
        print(f"\n{i}. Usuário: {comando}")
        resposta = assistente.processar_comando(comando)
        print(f"   Assistente: {resposta}")
    
    # Verifica consistência
    print(f"\n\nConsistência da base de conhecimento: {assistente.verificar_consistencia()}")


def demonstrar_planejamento_robotico():
    """Demonstra o sistema de planejamento robótico"""
    print("\n" + "=" * 60)
    print("DEMONSTRAÇÃO: PLANEJAMENTO ROBÓTICO")
    print("=" * 60)
    
    # Cria ambiente
    ambiente = Ambiente(6, 6)
    
    # Adiciona objetos
    objeto1 = Objeto("caixa_vermelha", Posicao(2, 2), Estado.SUJO)
    objeto2 = Objeto("caixa_azul", Posicao(4, 4), Estado.LIMPO)
    objeto3 = Objeto("caixa_verde", Posicao(1, 5), Estado.SUJO)
    ambiente.adicionar_objeto(objeto1)
    ambiente.adicionar_objeto(objeto2)
    ambiente.adicionar_objeto(objeto3)
    
    # Adiciona robô
    ambiente.adicionar_robo("robo_limpeza", Posicao(0, 0))
    
    # Cria sistema de robô
    sistema = SistemaRoboCompleto("robo_limpeza", ambiente)
    
    print("\nEstado inicial do ambiente:")
    print(f"- Robô em: {ambiente.robos['robo_limpeza']}")
    print("- Objetos:")
    for nome, obj in ambiente.objetos.items():
        print(f"  * {nome}: posição {obj.posicao}, estado {obj.estado.value}")
    
    # Executa missão: limpar todos os objetos sujos
    print("\n\nExecutando missão: limpar objetos sujos...")
    sucesso = sistema.executar_missao("objeto_limpo")
    
    print(f"\nEstado final:")
    print(f"- Robô em: {ambiente.robos['robo_limpeza']}")
    print("- Objetos:")
    for nome, obj in ambiente.objetos.items():
        print(f"  * {nome}: posição {obj.posicao}, estado {obj.estado.value}")
    
    print(f"\nMissão {'concluída com sucesso' if sucesso else 'falhou'}")


def demonstrar_verificacao_consistencia():
    """Demonstra o sistema de verificação de consistência"""
    print("\n" + "=" * 60)
    print("DEMONSTRAÇÃO: VERIFICAÇÃO DE CONSISTÊNCIA")
    print("=" * 60)
    
    sistema = SistemaProvaCompleto()
    
    # Exemplo 1: Verificação de consistência
    print("\n1. Verificação de Consistência")
    formulas_consistentes = ["p ∨ q", "¬p", "q"]
    formulas_inconsistentes = ["p", "¬p"]
    
    print(f"Fórmulas consistentes: {formulas_consistentes}")
    consistente, mensagem = sistema.verificar_consistencia(formulas_consistentes)
    print(f"Resultado: {mensagem}")
    
    print(f"\nFórmulas inconsistentes: {formulas_inconsistentes}")
    consistente, mensagem = sistema.verificar_consistencia(formulas_inconsistentes)
    print(f"Resultado: {mensagem}")
    
    # Exemplo 2: Prova de teorema
    print("\n\n2. Prova de Teorema (Modus Ponens)")
    premissas = ["p → q", "p"]
    conclusao = "q"
    
    print(f"Premissas: {premissas}")
    print(f"Conclusão: {conclusao}")
    
    prova = sistema.provar_teorema(premissas, conclusao, MetodoProva.RESOLUCAO)
    prova.exibir_prova()
    
    # Exemplo 3: Dedução Natural
    print("\n\n3. Exemplo de Dedução Natural")
    from verificacao_consistencia import DeducaoNatural
    
    deducao = DeducaoNatural()
    
    # Modus Ponens
    resultado = deducao.aplicar_regra('eliminacao_implicacao', ["p → q", "p"])
    print(f"Modus Ponens: p → q, p ⊢ {resultado}")
    
    # Introdução da conjunção
    resultado = deducao.aplicar_regra('introducao_e', ["p", "q"])
    print(f"Introdução da Conjunção: p, q ⊢ {resultado}")
    
    # Eliminação da negação
    resultado = deducao.aplicar_regra('eliminacao_negacao', "¬¬p")
    print(f"Eliminação da Negação: ¬¬p ⊢ {resultado}")


def demonstrar_aplicacoes_praticas():
    """Demonstra aplicações práticas combinadas"""
    print("\n" + "=" * 60)
    print("DEMONSTRAÇÃO: APLICAÇÕES PRÁTICAS COMBINADAS")
    print("=" * 60)
    
    print("\n1. Sistema de Controle de Tráfego Inteligente")
    
    # Lógica proposicional para semáforos
    semaforo_verde = criar_proposicao("semaforo_verde")
    carro_aproximando = criar_proposicao("carro_aproximando")
    pedestre_esperando = criar_proposicao("pedestre_esperando")
    
    # Regras de tráfego
    regra_trafego = implica(
        e(carro_aproximando, nao(pedestre_esperando)),
        semaforo_verde
    )
    
    print(f"Regra de tráfego: {regra_trafego}")
    
    # Testa diferentes cenários
    cenarios = [
        {"carro_aproximando": True, "pedestre_esperando": False},
        {"carro_aproximando": True, "pedestre_esperando": True},
        {"carro_aproximando": False, "pedestre_esperando": False}
    ]
    
    for i, cenario in enumerate(cenarios, 1):
        resultado = regra_trafego.avaliar(cenario)
        print(f"Cenário {i}: {cenario} → Semaforo verde: {resultado}")
    
    print("\n\n2. Sistema de Diagnóstico Médico")
    
    # Lógica de predicados para diagnóstico
    tem_sintoma = criar_predicado("tem_sintoma", 2)
    tem_doenca = criar_predicado("tem_doenca", 2)
    causa = criar_predicado("causa", 2)
    
    x = criar_variavel("x")
    y = criar_variavel("y")
    z = criar_variavel("z")
    
    # Regra: Se x tem sintoma y e y é causado por doença z, então x tem doença z
    regra_diagnostico = para_todo("x", para_todo("y", para_todo("z",
        implica(
            e(tem_sintoma(x, y), causa(y, z)),
            tem_doenca(x, z)
        )
    )))
    
    print(f"Regra de diagnóstico: {regra_diagnostico}")


def main():
    """Função principal que executa todas as demonstrações"""
    print("DEMONSTRAÇÃO COMPLETA: LÓGICA FORMAL EM INTELIGÊNCIA ARTIFICIAL")
    print("Este programa demonstra os principais conceitos e aplicações")
    print("da lógica formal em sistemas de IA.")
    
    try:
        demonstrar_logica_proposicional()
        demonstrar_logica_predicados()
        demonstrar_assistente_virtual()
        demonstrar_planejamento_robotico()
        demonstrar_verificacao_consistencia()
        demonstrar_aplicacoes_praticas()
        
        print("\n" + "=" * 60)
        print("DEMONSTRAÇÃO CONCLUÍDA COM SUCESSO!")
        print("=" * 60)
        print("\nEste projeto demonstra como a lógica formal é fundamental")
        print("para o desenvolvimento de sistemas de IA robustos e confiáveis.")
        print("\nPrincipais benefícios demonstrados:")
        print("- Representação precisa de conhecimento")
        print("- Raciocínio automático e consistente")
        print("- Verificação de propriedades lógicas")
        print("- Aplicação em domínios práticos")
        
    except Exception as e:
        print(f"\nErro durante a demonstração: {e}")
        print("Verifique se todos os módulos estão corretamente implementados.")


if __name__ == "__main__":
    main()
