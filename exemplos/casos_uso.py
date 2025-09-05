"""
Casos de Uso Práticos da Lógica Formal em IA
Exemplos específicos de aplicação em diferentes domínios
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from logica_proposicional import criar_proposicao, e, ou, implica, nao, TabelaVerdade
from logica_predicados import criar_predicado, criar_variavel, para_todo, existe
from assistente_virtual import AssistenteVirtual
from planejamento_robotico import Ambiente, Objeto, Posicao, Estado, SistemaRoboCompleto


def caso_uso_1_sistema_seguranca():
    """Caso de Uso 1: Sistema de Segurança Inteligente"""
    print("=" * 60)
    print("CASO DE USO 1: SISTEMA DE SEGURANÇA INTELIGENTE")
    print("=" * 60)
    
    # Proposições do sistema de segurança
    sensor_movimento = criar_proposicao("sensor_movimento")
    sensor_porta = criar_proposicao("sensor_porta")
    sistema_armado = criar_proposicao("sistema_armado")
    alarme_ativado = criar_proposicao("alarme_ativado")
    usuario_autorizado = criar_proposicao("usuario_autorizado")
    
    # Regras de segurança
    regra1 = implica(
        e(sensor_movimento, sistema_armado),
        alarme_ativado
    )
    
    regra2 = implica(
        e(sensor_porta, nao(usuario_autorizado)),
        alarme_ativado
    )
    
    regra3 = implica(
        usuario_autorizado,
        nao(alarme_ativado)
    )
    
    print("Regras de Segurança:")
    print(f"1. {regra1}")
    print(f"2. {regra2}")
    print(f"3. {regra3}")
    
    # Cenários de teste
    cenarios = [
        {
            "nome": "Intrusão detectada",
            "valores": {
                "sensor_movimento": True,
                "sensor_porta": False,
                "sistema_armado": True,
                "usuario_autorizado": False
            }
        },
        {
            "nome": "Usuário autorizado",
            "valores": {
                "sensor_movimento": True,
                "sensor_porta": True,
                "sistema_armado": True,
                "usuario_autorizado": True
            }
        },
        {
            "nome": "Sistema desarmado",
            "valores": {
                "sensor_movimento": True,
                "sensor_porta": False,
                "sistema_armado": False,
                "usuario_autorizado": False
            }
        }
    ]
    
    print("\nTeste de Cenários:")
    for cenario in cenarios:
        print(f"\n{cenario['nome']}:")
        valores = cenario['valores']
        
        # Avalia cada regra
        resultado1 = regra1.avaliar(valores)
        resultado2 = regra2.avaliar(valores)
        resultado3 = regra3.avaliar(valores)
        
        print(f"  Regra 1: {resultado1}")
        print(f"  Regra 2: {resultado2}")
        print(f"  Regra 3: {resultado3}")
        
        # Determina se alarme deve ser ativado
        alarme_necessario = resultado1 or resultado2
        print(f"  Alarme ativado: {alarme_necessario}")


def caso_uso_2_sistema_medico():
    """Caso de Uso 2: Sistema de Diagnóstico Médico"""
    print("\n" + "=" * 60)
    print("CASO DE USO 2: SISTEMA DE DIAGNÓSTICO MÉDICO")
    print("=" * 60)
    
    # Predicados médicos
    tem_sintoma = criar_predicado("tem_sintoma", 2)
    tem_doenca = criar_predicado("tem_doenca", 2)
    causa = criar_predicado("causa", 2)
    tem_fator_risco = criar_predicado("tem_fator_risco", 2)
    
    # Variáveis
    paciente = criar_variavel("paciente")
    sintoma = criar_variavel("sintoma")
    doenca = criar_variavel("doenca")
    fator = criar_variavel("fator")
    
    # Regras de diagnóstico
    regra_diagnostico = para_todo("paciente", para_todo("sintoma", para_todo("doenca",
        implica(
            e(tem_sintoma(paciente, sintoma), causa(sintoma, doenca)),
            tem_doenca(paciente, doenca)
        )
    )))
    
    regra_fator_risco = para_todo("paciente", para_todo("doenca", para_todo("fator",
        implica(
            e(tem_fator_risco(paciente, fator), causa(fator, doenca)),
            tem_doenca(paciente, doenca)
        )
    )))
    
    print("Regras de Diagnóstico:")
    print(f"1. {regra_diagnostico}")
    print(f"2. {regra_fator_risco}")
    
    # Base de conhecimento médico
    print("\nBase de Conhecimento Médico:")
    print("- Febre causa gripe")
    print("- Tosse causa gripe")
    print("- Diabetes causa problemas cardíacos")
    print("- Fumo causa problemas cardíacos")
    print("- Paciente João tem febre")
    print("- Paciente Maria tem diabetes")
    
    # Simulação de diagnóstico
    interpretacao = {
        'dominio': {"joao", "maria", "febre", "tosse", "gripe", "diabetes", "problemas_cardiacos", "fumo"},
        'tem_sintoma': {("joao", "febre")},
        'tem_fator_risco': {("maria", "diabetes")},
        'causa': {
            ("febre", "gripe"),
            ("tosse", "gripe"),
            ("diabetes", "problemas_cardiacos"),
            ("fumo", "problemas_cardiacos")
        }
    }
    
    print("\nDiagnósticos inferidos:")
    # João tem gripe (por ter febre)
    if ("joao", "febre") in interpretacao['tem_sintoma'] and ("febre", "gripe") in interpretacao['causa']:
        print("- João provavelmente tem gripe")
    
    # Maria tem problemas cardíacos (por ter diabetes)
    if ("maria", "diabetes") in interpretacao['tem_fator_risco'] and ("diabetes", "problemas_cardiacos") in interpretacao['causa']:
        print("- Maria tem risco de problemas cardíacos")


def caso_uso_3_assistente_pessoal():
    """Caso de Uso 3: Assistente Pessoal Inteligente"""
    print("\n" + "=" * 60)
    print("CASO DE USO 3: ASSISTENTE PESSOAL INTELIGENTE")
    print("=" * 60)
    
    assistente = AssistenteVirtual()
    
    # Simula um dia típico de trabalho
    print("Simulando um dia típico de trabalho...")
    
    comandos_dia = [
        "Agendar reunião para hoje às 14h sobre projeto",
        "Criar tarefa urgente para preparar apresentação",
        "Agendar reunião de 1 hora amanhã sobre orçamento",
        "Criar tarefa para revisar contratos",
        "Qual é minha agenda hoje?",
        "Quais são minhas tarefas pendentes?",
        "Agendar reunião de 30 minutos sobre recursos humanos"
    ]
    
    print("\nInterações do dia:")
    for i, comando in enumerate(comandos_dia, 1):
        print(f"\n{i}. Usuário: {comando}")
        resposta = assistente.processar_comando(comando)
        print(f"   Assistente: {resposta}")
    
    # Análise de produtividade
    print(f"\n\nAnálise de Produtividade:")
    print(f"- Total de eventos agendados: {len(assistente.base_conhecimento.eventos)}")
    print(f"- Total de tarefas criadas: {len(assistente.base_conhecimento.tarefas)}")
    print(f"- Tarefas urgentes: {len([t for t in assistente.base_conhecimento.tarefas if t.prioridade >= 4])}")
    print(f"- Consistência da agenda: {assistente.verificar_consistencia()}")


def caso_uso_4_robo_limpeza():
    """Caso de Uso 4: Robô de Limpeza Inteligente"""
    print("\n" + "=" * 60)
    print("CASO DE USO 4: ROBÔ DE LIMPEZA INTELIGENTE")
    print("=" * 60)
    
    # Cria ambiente de escritório
    ambiente = Ambiente(8, 8)
    
    # Adiciona móveis e objetos
    objetos_escritorio = [
        Objeto("mesa_1", Posicao(2, 2), Estado.SUJO),
        Objeto("mesa_2", Posicao(5, 2), Estado.LIMPO),
        Objeto("cadeira_1", Posicao(2, 3), Estado.SUJO),
        Objeto("cadeira_2", Posicao(5, 3), Estado.LIMPO),
        Objeto("armario", Posicao(1, 6), Estado.SUJO),
        Objeto("estante", Posicao(6, 6), Estado.LIMPO),
        Objeto("lixeira", Posicao(3, 7), Estado.SUJO)
    ]
    
    for obj in objetos_escritorio:
        ambiente.adicionar_objeto(obj)
    
    # Adiciona robô de limpeza
    ambiente.adicionar_robo("robo_limpeza", Posicao(0, 0))
    
    # Cria sistema de robô
    sistema = SistemaRoboCompleto("robo_limpeza", ambiente)
    
    print("Estado inicial do escritório:")
    print(f"- Robô em: {ambiente.robos['robo_limpeza']}")
    print("- Objetos sujos:")
    objetos_sujos = [obj for obj in ambiente.objetos.values() if obj.estado == Estado.SUJO]
    for obj in objetos_sujos:
        print(f"  * {obj.nome} em {obj.posicao}")
    
    print(f"- Objetos limpos: {len([obj for obj in ambiente.objetos.values() if obj.estado == Estado.LIMPO])}")
    
    # Executa missão de limpeza
    print("\n\nIniciando missão de limpeza...")
    sucesso = sistema.executar_missao("objeto_limpo")
    
    print(f"\nEstado final:")
    print(f"- Robô em: {ambiente.robos['robo_limpeza']}")
    print("- Objetos sujos:")
    objetos_sujos_final = [obj for obj in ambiente.objetos.values() if obj.estado == Estado.SUJO]
    for obj in objetos_sujos_final:
        print(f"  * {obj.nome} em {obj.posicao}")
    
    print(f"- Objetos limpos: {len([obj for obj in ambiente.objetos.values() if obj.estado == Estado.LIMPO])}")
    print(f"- Missão {'concluída' if sucesso else 'falhou'}")


def caso_uso_5_sistema_controle_qualidade():
    """Caso de Uso 5: Sistema de Controle de Qualidade"""
    print("\n" + "=" * 60)
    print("CASO DE USO 5: SISTEMA DE CONTROLE DE QUALIDADE")
    print("=" * 60)
    
    # Proposições para controle de qualidade
    produto_ok = criar_proposicao("produto_ok")
    teste_passed = criar_proposicao("teste_passed")
    especificacao_ok = criar_proposicao("especificacao_ok")
    material_ok = criar_proposicao("material_ok")
    processo_ok = criar_proposicao("processo_ok")
    aprovado_venda = criar_proposicao("aprovado_venda")
    
    # Regras de qualidade
    regra_qualidade = implica(
        e(e(especificacao_ok, material_ok), processo_ok),
        produto_ok
    )
    
    regra_teste = implica(
        e(produto_ok, teste_passed),
        aprovado_venda
    )
    
    regra_rejeicao = implica(
        nao(produto_ok),
        nao(aprovado_venda)
    )
    
    print("Regras de Controle de Qualidade:")
    print(f"1. {regra_qualidade}")
    print(f"2. {regra_teste}")
    print(f"3. {regra_rejeicao}")
    
    # Testa diferentes produtos
    produtos = [
        {
            "nome": "Produto A",
            "valores": {
                "especificacao_ok": True,
                "material_ok": True,
                "processo_ok": True,
                "teste_passed": True
            }
        },
        {
            "nome": "Produto B",
            "valores": {
                "especificacao_ok": True,
                "material_ok": False,
                "processo_ok": True,
                "teste_passed": False
            }
        },
        {
            "nome": "Produto C",
            "valores": {
                "especificacao_ok": True,
                "material_ok": True,
                "processo_ok": True,
                "teste_passed": False
            }
        }
    ]
    
    print("\nAvaliação de Produtos:")
    for produto in produtos:
        print(f"\n{produto['nome']}:")
        valores = produto['valores']
        
        produto_ok_resultado = regra_qualidade.avaliar(valores)
        aprovado_resultado = regra_teste.avaliar(valores)
        
        print(f"  Produto OK: {produto_ok_resultado}")
        print(f"  Aprovado para venda: {aprovado_resultado}")
        print(f"  Status: {'APROVADO' if aprovado_resultado else 'REJEITADO'}")


def main():
    """Executa todos os casos de uso"""
    print("CASOS DE USO PRÁTICOS: LÓGICA FORMAL EM IA")
    print("Demonstração de aplicações reais em diferentes domínios")
    
    try:
        caso_uso_1_sistema_seguranca()
        caso_uso_2_sistema_medico()
        caso_uso_3_assistente_pessoal()
        caso_uso_4_robo_limpeza()
        caso_uso_5_sistema_controle_qualidade()
        
        print("\n" + "=" * 60)
        print("TODOS OS CASOS DE USO EXECUTADOS COM SUCESSO!")
        print("=" * 60)
        print("\nEstes exemplos demonstram como a lógica formal pode ser")
        print("aplicada em diversos domínios práticos da IA:")
        print("- Sistemas de segurança e monitoramento")
        print("- Diagnóstico médico e análise de sintomas")
        print("- Assistência pessoal e automação de tarefas")
        print("- Robótica e planejamento de ações")
        print("- Controle de qualidade e tomada de decisões")
        
    except Exception as e:
        print(f"\nErro durante execução dos casos de uso: {e}")


if __name__ == "__main__":
    main()
