# SIGA-Python - Desafio 2 - Tema 1 - Etapas 2
# Sistema Integrado de Gestao Academica
#
# Ao encerrar o programa, os cadastros e as notas sao perdidos.

def exibir_menu():
    """Apresenta o menu principal com as funcionalidades das duas etapas."""
    print("\n==================================================")
    print("                  SIGA-PYTHON")
    print("                 MENU PRINCIPAL")
    print("==================================================")
    print("1  - Cadastrar estudante")
    print("2  - Listar estudantes")
    print("3  - Registrar notas")
    print("4  - Consultar desempenho individual")
    print("5  - Consultar resumo da turma")
    print("6  - Alterar cadastro")
    print("7  - Excluir estudante")
    print("8  - Visualizar matriz de notas")
    print("9  - Consultar analise estatistica")
    print("10 - Consultar ranking academico")
    print("11 - Realizar busca recursiva")
    print("12 - Consultar media por recursividade")
    print("13 - Gerar relatorio consolidado")
    print("0  - Encerrar aplicacao")
    print("==================================================")


def buscar_estudante(estudantes, matricula):
    """Busca pela matricula usando repeticao; retorna o cadastro ou None."""
    for aluno in estudantes:
        if aluno["matricula"] == matricula:
            return aluno
    return None


def buscar_estudante_recursivo(estudantes, matricula, indice=0):
    """
    Busca um estudante por recursividade, sem usar for ou while.
    Caso-base: o indice chegou ao fim da lista.
    Retorno: dicionario do estudante encontrado ou None.
    """
    if indice >= len(estudantes):
        return None

    if estudantes[indice]["matricula"] == matricula:
        return estudantes[indice]

    return buscar_estudante_recursivo(estudantes, matricula, indice + 1)


def cadastrar_estudante(estudantes):
    """Cadastra um estudante, validando matricula, nome, idade e turma."""
    print("\n===== CADASTRO DE ESTUDANTE =====")

    while True:
        matricula = input("Informe a matricula: ").strip()
        if matricula == "":
            print("A matricula nao pode ficar vazia.")
        elif buscar_estudante(estudantes, matricula) is not None:
            print("Essa matricula ja esta cadastrada.")
        else:
            break

    while True:
        nome = input("Nome completo: ").strip()
        if nome == "":
            print("O nome nao pode ficar vazio.")
        else:
            break

    while True:
        try:
            idade = int(input("Idade: "))
            if idade > 0:
                break
            print("A idade deve ser um numero inteiro positivo.")
        except ValueError:
            print("Digite uma idade valida usando numeros inteiros.")

    while True:
        turma = input("Nome da turma: ").strip()
        if turma != "":
            break
        print("O nome da turma nao pode ficar vazio.")

    estudante = {
        "matricula": matricula,
        "nome": nome,
        "idade": idade,
        "turma": turma,
        "notas": [None, None, None]
    }
    estudantes.append(estudante)
    print("\nEstudante cadastrado com sucesso!")


def listar_estudantes(estudantes):
    """Lista os estudantes na ordem em que foram cadastrados."""
    print("\n===== LISTA DE ESTUDANTES =====")
    if len(estudantes) == 0:
        print("Nao existem estudantes cadastrados.")
        return

    for aluno in estudantes:
        print("----------------------------------------------")
        print(f"Matricula: {aluno['matricula']}")
        print(f"Nome: {aluno['nome']}")
        print(f"Idade: {aluno['idade']}")
        print(f"Turma: {aluno['turma']}")
    print("----------------------------------------------")


def registrar_notas(estudantes):
    """Registra ou atualiza as tres notas de um estudante."""
    print("\n===== REGISTRO DE NOTAS =====")
    if len(estudantes) == 0:
        print("Nao existem estudantes cadastrados.")
        return

    matricula = input("Informe a matricula do estudante: ").strip()
    aluno = buscar_estudante(estudantes, matricula)
    if aluno is None:
        print("Estudante nao encontrado.")
        return

    if aluno["notas"][0] is not None:
        print(f"Notas atuais: {aluno['notas']}")
        while True:
            confirmar = input("Esse estudante ja possui notas. Deseja atualizar? (S/N): ").strip().upper()
            if confirmar == "S":
                break
            if confirmar == "N":
                print("Atualizacao cancelada.")
                return
            print("Digite S para sim ou N para nao.")

    novas_notas = []
    for numero in range(1, 4):
        while True:
            try:
                entrada = input(f"Digite a nota {numero} (0 a 10): ").strip()
                nota = float(entrada.replace(",", "."))
                if 0 <= nota <= 10:
                    novas_notas.append(nota)
                    break
                print("A nota deve estar entre 0 e 10.")
            except ValueError:
                print("Digite uma nota numerica valida.")

    aluno["notas"] = novas_notas
    print("Notas registradas com sucesso!")


def calcular_media(notas):
    """Calcula a media das tres notas; retorna None se estiverem incompletas."""
    if len(notas) != 3 or any(nota is None for nota in notas):
        return None
    return sum(notas) / 3


def classificar_situacao(media):
    """Classifica a media sem arredondar antes da comparacao."""
    if media is None:
        return "Avaliacoes incompletas"
    if media >= 7:
        return "Aprovado"
    if media >= 5:
        return "Recuperacao"
    return "Reprovado"


def consultar_desempenho(estudantes):
    """Apresenta as notas, a media e a situacao de um estudante."""
    print("\n===== DESEMPENHO ACADEMICO =====")
    matricula = input("Informe a matricula do estudante: ").strip()
    aluno = buscar_estudante(estudantes, matricula)

    if aluno is None:
        print("Estudante nao encontrado.")
        return

    media = calcular_media(aluno["notas"])
    if media is None:
        print("Esse estudante ainda nao possui as tres notas registradas.")
        return

    print("==================================================")
    print("                 DESEMPENHO ACADEMICO")
    print("==================================================")
    print(f"Matricula: {aluno['matricula']}")
    print(f"Estudante: {aluno['nome']}")
    print(f"Turma: {aluno['turma']}")
    print(f"Nota 1: {aluno['notas'][0]:.1f}")
    print(f"Nota 2: {aluno['notas'][1]:.1f}")
    print(f"Nota 3: {aluno['notas'][2]:.1f}")
    print(f"Media Final: {media:.2f}")
    print(f"Situacao: {classificar_situacao(media).upper()}")
    print("==================================================")


def resumo_turma(estudantes):
    """Mostra total de alunos, avaliacoes, situacoes e media de uma turma."""
    print("\n===== RESUMO DA TURMA =====")
    turma_pesquisada = input("Informe o nome da turma: ").strip()
    if turma_pesquisada == "":
        print("O nome da turma nao pode ficar vazio.")
        return

    alunos_turma = []
    for aluno in estudantes:
        if aluno["turma"].casefold() == turma_pesquisada.casefold():
            alunos_turma.append(aluno)

    total = len(alunos_turma)
    if total == 0:
        print("Nao existem estudantes cadastrados nessa turma.")
        return

    completos = 0
    aprovados = 0
    recuperacao = 0
    reprovados = 0
    soma_medias = 0

    for aluno in alunos_turma:
        media = calcular_media(aluno["notas"])
        if media is not None:
            completos += 1
            soma_medias += media
            situacao = classificar_situacao(media)
            if situacao == "Aprovado":
                aprovados += 1
            elif situacao == "Recuperacao":
                recuperacao += 1
            else:
                reprovados += 1

    print("----------------------------------------------")
    print(f"Turma: {turma_pesquisada}")
    print(f"Total de estudantes cadastrados: {total}")
    print(f"Estudantes com avaliacoes completas: {completos}")
    print(f"Aprovados: {aprovados}")
    print(f"Em recuperacao: {recuperacao}")
    print(f"Reprovados: {reprovados}")
    if completos > 0:
        print(f"Media geral dos estudantes avaliados: {soma_medias / completos:.2f}")
    else:
        print("Media geral: nao disponivel (sem avaliacoes completas).")
    print("----------------------------------------------")


# ========================= ETAPA 2 =========================

def alterar_cadastro(estudantes):
    """Altera nome, idade e turma; a matricula permanece como identificador."""
    print("\n===== ALTERAR CADASTRO =====")
    matricula = input("Informe a matricula do estudante: ").strip()
    aluno = buscar_estudante(estudantes, matricula)

    if aluno is None:
        print("Estudante nao encontrado.")
        return

    print(f"Cadastro atual: {aluno['nome']} | {aluno['idade']} anos | Turma {aluno['turma']}")
    print("A matricula nao pode ser alterada.")

    novo_nome = input("Novo nome (Enter para manter o atual): ").strip()
    if novo_nome != "":
        aluno["nome"] = novo_nome

    while True:
        idade_texto = input("Nova idade (Enter para manter a atual): ").strip()
        if idade_texto == "":
            break
        try:
            nova_idade = int(idade_texto)
            if nova_idade > 0:
                aluno["idade"] = nova_idade
                break
            print("A idade deve ser um numero inteiro positivo.")
        except ValueError:
            print("Digite uma idade valida ou pressione Enter para manter.")

    nova_turma = input("Nova turma (Enter para manter a atual): ").strip()
    if nova_turma != "":
        aluno["turma"] = nova_turma

    print("Cadastro atualizado com sucesso!")


def excluir_estudante(estudantes):
    """Exclui um estudante somente depois da confirmacao do usuario."""
    print("\n===== EXCLUIR ESTUDANTE =====")
    matricula = input("Informe a matricula do estudante: ").strip()
    aluno = buscar_estudante(estudantes, matricula)

    if aluno is None:
        print("Estudante nao encontrado.")
        return

    print(f"Estudante: {aluno['nome']} | Matricula: {aluno['matricula']}")
    while True:
        confirmar = input("Confirma a exclusao? (S/N): ").strip().upper()
        if confirmar == "S":
            estudantes.remove(aluno)
            # As notas estao dentro do cadastro; ao remover o aluno,
            # seus dados de avaliacao tambem sao removidos.
            print("Estudante excluido com sucesso.")
            return
        if confirmar == "N":
            print("Exclusao cancelada.")
            return
        print("Digite S para sim ou N para nao.")


def construir_matriz_notas(estudantes):
    """
    Gera a matriz a partir dos cadastros atuais.
    Retorna a matriz e a lista auxiliar de matriculas na mesma ordem.
    """
    matriz = []
    matriculas = []

    for aluno in estudantes:
        if calcular_media(aluno["notas"]) is not None:
            matriz.append(aluno["notas"].copy())
            matriculas.append(aluno["matricula"])

    return matriz, matriculas


def visualizar_matriz_notas(estudantes):
    """Exibe a matriz e estatisticas de cada coluna (avaliacao)."""
    print("\n===== MATRIZ DE NOTAS =====")
    matriz, matriculas = construir_matriz_notas(estudantes)

    if len(matriz) == 0:
        print("Nao ha estudantes com as tres notas registradas.")
        return

    print("Matricula       Nota 1     Nota 2     Nota 3")
    print("----------------------------------------------")
    for indice in range(len(matriz)):
        notas = matriz[indice]
        print(f"{matriculas[indice]:<15} {notas[0]:>7.2f}    {notas[1]:>7.2f}    {notas[2]:>7.2f}")

    print("----------------------------------------------")
    for coluna in range(3):
        soma_coluna = 0
        valores_coluna = []
        for linha in range(len(matriz)):
            nota = matriz[linha][coluna]
            soma_coluna += nota
            valores_coluna.append(nota)

        media_coluna = soma_coluna / len(matriz)
        maior_nota = max(valores_coluna)
        menor_nota = min(valores_coluna)
        print(f"Avaliacao {coluna + 1}: media = {media_coluna:.2f} | maior = {maior_nota:.2f} | menor = {menor_nota:.2f}")


def obter_estudantes_avaliados(estudantes):
    """Retorna pares (estudante, media) apenas para quem tem tres notas."""
    avaliados = []
    for aluno in estudantes:
        media = calcular_media(aluno["notas"])
        if media is not None:
            avaliados.append((aluno, media))
    return avaliados


def consultar_analise_estatistica(estudantes):
    """Calcula indicadores estatisticos considerando apenas avaliados."""
    print("\n===== ANALISE ESTATISTICA =====")
    avaliados = obter_estudantes_avaliados(estudantes)

    if len(avaliados) == 0:
        print("Nao e possivel gerar os indicadores: nenhum estudante possui avaliacao completa.")
        return

    medias = []
    aprovados = 0
    recuperacao = 0
    reprovados = 0

    for aluno, media in avaliados:
        medias.append(media)
        situacao = classificar_situacao(media)
        if situacao == "Aprovado":
            aprovados += 1
        elif situacao == "Recuperacao":
            recuperacao += 1
        else:
            reprovados += 1

    quantidade = len(avaliados)
    maior_media = max(medias)
    menor_media = min(medias)
    media_geral = sum(medias) / quantidade

    print(f"Estudantes avaliados: {quantidade}")
    print(f"Media geral: {media_geral:.2f}")
    print(f"Maior media: {maior_media:.2f}")
    print(f"Menor media: {menor_media:.2f}")
    print(f"Taxa de aprovacao: {aprovados / quantidade * 100:.2f}%")
    print(f"Taxa de recuperacao: {recuperacao / quantidade * 100:.2f}%")
    print(f"Taxa de reprovacao: {reprovados / quantidade * 100:.2f}%")
    print(f"Desvio entre extremos: {maior_media - menor_media:.2f}")


def consultar_ranking(estudantes):
    """Gera ranking por media decrescente e, em empate, nome alfabetico."""
    print("\n===== RANKING ACADEMICO =====")
    avaliados = obter_estudantes_avaliados(estudantes)

    if len(avaliados) == 0:
        print("Nao ha estudantes com avaliacoes completas para montar o ranking.")
        return

    # sorted cria uma nova lista; nao altera a ordem dos cadastros originais.
    ranking = sorted(avaliados, key=lambda item: (-item[1], item[0]["nome"].casefold()))

    print("Pos.  Matricula       Nome                         Media    Situacao")
    print("-----------------------------------------------------------------------")
    for posicao, (aluno, media) in enumerate(ranking, start=1):
        situacao = classificar_situacao(media)
        print(f"{posicao:<5} {aluno['matricula']:<15} {aluno['nome']:<28} {media:>6.2f}   {situacao}")


def realizar_busca_recursiva(estudantes):
    """Executa a busca convencional e recursiva e compara os resultados."""
    print("\n===== BUSCA RECURSIVA =====")
    matricula = input("Informe a matricula que deseja localizar: ").strip()

    resultado_normal = buscar_estudante(estudantes, matricula)
    resultado_recursivo = buscar_estudante_recursivo(estudantes, matricula, 0)

    if resultado_recursivo is None:
        print("Busca recursiva: estudante nao encontrado (retorno None).")
    else:
        print(f"Busca recursiva: estudante encontrado - {resultado_recursivo['nome']}.")

    if resultado_normal == resultado_recursivo:
        print("Comparacao: as buscas retornaram o mesmo resultado.")
    else:
        print("Comparacao: as buscas retornaram resultados diferentes.")


def somar_medias_recursivo(medias):
    """
    Soma os valores de uma lista por recursividade.
    Caso-base: lista vazia, cuja soma e zero.
    """
    if len(medias) == 0:
        return 0
    return medias[0] + somar_medias_recursivo(medias[1:])


def consultar_media_recursiva(estudantes):
    """Calcula a media geral das medias finais usando soma recursiva."""
    print("\n===== MEDIA POR RECURSIVIDADE =====")
    avaliados = obter_estudantes_avaliados(estudantes)

    if len(avaliados) == 0:
        print("Nao ha medias disponiveis para calcular.")
        return

    medias = []
    for aluno, media in avaliados:
        medias.append(media)

    soma = somar_medias_recursivo(medias)
    media_geral = soma / len(medias)

    print(f"Quantidade de estudantes avaliados: {len(medias)}")
    print(f"Soma das medias (recursiva): {soma:.2f}")
    print(f"Media geral calculada por recursividade: {media_geral:.2f}")


def gerar_relatorio_consolidado(estudantes):
    """Apresenta os indicadores gerais da instituicao sem dividir por zero."""
    print("\n===== RELATORIO FINAL CONSOLIDADO =====")

    if len(estudantes) == 0:
        print("Nao ha estudantes cadastrados para gerar o relatorio.")
        return

    # Monta a lista de turmas sem duplicatas, desconsiderando maiusculas/minusculas.
    turmas = {}
    for aluno in estudantes:
        chave = aluno["turma"].casefold()
        if chave not in turmas:
            turmas[chave] = aluno["turma"]

    avaliados = obter_estudantes_avaliados(estudantes)
    completos = len(avaliados)
    pendentes = len(estudantes) - completos

    aprovados = 0
    recuperacao = 0
    reprovados = 0

    for aluno, media in avaliados:
        situacao = classificar_situacao(media)
        if situacao == "Aprovado":
            aprovados += 1
        elif situacao == "Recuperacao":
            recuperacao += 1
        else:
            reprovados += 1

    print(f"Quantidade de turmas cadastradas: {len(turmas)}")
    print(f"Quantidade total de estudantes: {len(estudantes)}")
    print(f"Estudantes com avaliacoes completas: {completos}")
    print(f"Estudantes com avaliacoes pendentes: {pendentes}")
    print(f"Aprovados: {aprovados}")
    print(f"Em recuperacao: {recuperacao}")
    print(f"Reprovados: {reprovados}")

    if completos == 0:
        print("Media geral da instituicao: nao disponivel (sem avaliados).")
        print("Estudante com maior media: nao disponivel.")
        print("Estudante com menor media: nao disponivel.")
        print("Turma com maior media geral: nao disponivel.")
        return

    medias = [media for aluno, media in avaliados]
    media_instituicao = sum(medias) / completos
    print(f"Media geral da instituicao: {media_instituicao:.2f}")

    # Ordenacao tambem resolve os empates pela ordem alfabetica do nome.
    maior_lista = sorted(avaliados, key=lambda item: (-item[1], item[0]["nome"].casefold()))
    menor_lista = sorted(avaliados, key=lambda item: (item[1], item[0]["nome"].casefold()))

    melhor_aluno, melhor_media = maior_lista[0]
    pior_aluno, pior_media = menor_lista[0]

    print(f"Estudante com maior media: {melhor_aluno['nome']} ({melhor_media:.2f})")
    print(f"Estudante com menor media: {pior_aluno['nome']} ({pior_media:.2f})")

    # Calcula a media de cada turma usando somente alunos avaliados.
    medias_por_turma = {}
    nomes_turma = {}
    for aluno, media in avaliados:
        chave = aluno["turma"].casefold()
        if chave not in medias_por_turma:
            medias_por_turma[chave] = []
            nomes_turma[chave] = aluno["turma"]
        medias_por_turma[chave].append(media)

    resumo_turmas = []
    for chave in medias_por_turma:
        media_turma = sum(medias_por_turma[chave]) / len(medias_por_turma[chave])
        resumo_turmas.append((nomes_turma[chave], media_turma))

    # Maior media primeiro; em empate, nome da turma em ordem alfabetica.
    resumo_turmas.sort(key=lambda item: (-item[1], item[0].casefold()))
    turma_destaque, media_destaque = resumo_turmas[0]
    print(f"Turma com maior media geral: {turma_destaque} ({media_destaque:.2f})")


# ======================== PROGRAMA PRINCIPAL ========================

estudantes = []

while True:
    exibir_menu()
    opcao = input("Informe a opcao desejada: ").strip()

    match opcao:
        case "1":
            cadastrar_estudante(estudantes)
        case "2":
            listar_estudantes(estudantes)
        case "3":
            registrar_notas(estudantes)
        case "4":
            consultar_desempenho(estudantes)
        case "5":
            resumo_turma(estudantes)
        case "6":
            alterar_cadastro(estudantes)
        case "7":
            excluir_estudante(estudantes)
        case "8":
            visualizar_matriz_notas(estudantes)
        case "9":
            consultar_analise_estatistica(estudantes)
        case "10":
            consultar_ranking(estudantes)
        case "11":
            realizar_busca_recursiva(estudantes)
        case "12":
            consultar_media_recursiva(estudantes)
        case "13":
            gerar_relatorio_consolidado(estudantes)
        case "0":
            print("\nEncerrando o SIGA-Python. Ate mais!")
            break
        case _:
            print("\nOpcao invalida! Escolha uma opcao de 0 a 13.")
