# SIGA-Python - Desafio 2 - Tema 1 - Etapa 1
# Sistema Integrado de Gestao Academica

def exibir_menu():
    """Mostra as opcoes principais do sistema."""
    print("\n==============================================")
    print("              SIGA-PYTHON")
    print("             MENU PRINCIPAL")
    print("==============================================")
    print("1 - Cadastrar estudante")
    print("2 - Listar estudantes")
    print("3 - Registrar notas")
    print("4 - Consultar desempenho individual")
    print("5 - Consultar resumo da turma")
    print("0 - Encerrar aplicacao")
    print("==============================================")


def cadastrar_estudante(estudantes):
    """Cadastra um estudante e valida os dados obrigatorios."""
    print("\n===== CADASTRO DE ESTUDANTE =====")

    # A matricula deve ser unica e nao pode ficar vazia.
    while True:
        matricula = input("Informe a matricula: ").strip()

        if matricula == "":
            print("A matricula não pode ficar vazia.")
        elif buscar_estudante(estudantes, matricula) is not None:
            print("Essa matricula já esta cadastrada.")
        else:
            break

    # O nome completo e obrigatorio.
    while True:
        nome = input("Nome completo: ").strip()
        if nome == "":
            print("O nome não pode ficar vazio.")
        else:
            break

    # A idade deve ser um numero inteiro positivo.
    while True:
        try:
            idade = int(input("Idade: "))
            if idade > 0:
                break
            print("A idade deve ser um numero inteiro positivo.")
        except ValueError:
            print("Digite uma idade valida usando numeros inteiros.")

    # A turma tambem e obrigatoria.
    while True:
        turma = input("Nome da turma: ").strip()
        if turma == "":
            print("O nome da turma nao pode ficar vazio.")
        else:
            break

    estudante = {
        "matricula": matricula,
        "nome": nome,
        "idade": idade,
        "turma": turma,
        "notas": [None, None, None]
    }

    estudantes.append(estudante)
    print("\nEstudante cadastrado com sucesso!")


def buscar_estudante(estudantes, matricula):
    """Procura um estudante pela matricula. Retorna o cadastro ou None."""
    for aluno in estudantes:
        if aluno["matricula"] == matricula:
            return aluno
    return None


def listar_estudantes(estudantes):
    """Exibe todos os estudantes na ordem em que foram cadastrados."""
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

    # Se as tres notas ja existem, pede confirmacao antes de alterar.
    if aluno["notas"][0] is not None:
        print(f"Notas atuais: {aluno['notas']}")
        while True:
            confirmar = input("Esse estudante ja possui notas. Deseja atualizar? (S/N): ").strip().upper()
            if confirmar == "S":
                break
            elif confirmar == "N":
                print("Atualizacao cancelada.")
                return
            else:
                print("Digite S para sim ou N para nao.")

    novas_notas = []

    # Cada nota deve estar entre 0 e 10.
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
    """Calcula a media aritmetica das tres notas."""
    if len(notas) != 3 or any(nota is None for nota in notas):
        return None

    return sum(notas) / 3


def classificar_situacao(media):
    """Classifica o estudante sem arredondar a media antes da decisao."""
    if media is None:
        return "Avaliacoes incompletas"
    elif media >= 7:
        return "Aprovado"
    elif media >= 5:
        return "Recuperacao"
    else:
        return "Reprovado"


def consultar_desempenho(estudantes):
    """Mostra o relatorio individual de um estudante."""
    print("\n===== DESEMPENHO ACADEMICO =====")

    if len(estudantes) == 0:
        print("Nao existem estudantes cadastrados.")
        return

    matricula = input("Informe a matricula do estudante: ").strip()
    aluno = buscar_estudante(estudantes, matricula)

    if aluno is None:
        print("Estudante nao encontrado.")
        return

    media = calcular_media(aluno["notas"])

    if media is None:
        print("Esse estudante ainda nao possui as tres notas registradas.")
        return

    print("==============================================")
    print("             DESEMPENHO ACADEMICO")
    print("==============================================")
    print(f"Matricula: {aluno['matricula']}")
    print(f"Estudante: {aluno['nome']}")
    print(f"Turma: {aluno['turma']}")
    print(f"Nota 1: {aluno['notas'][0]:.1f}")
    print(f"Nota 2: {aluno['notas'][1]:.1f}")
    print(f"Nota 3: {aluno['notas'][2]:.1f}")
    print(f"Media Final: {media:.1f}")
    print(f"Situacao: {classificar_situacao(media).upper()}")
    print("==============================================")


def resumo_turma(estudantes):
    """Apresenta os indicadores dos estudantes de uma turma."""
    print("\n===== RESUMO DA TURMA =====")

    turma_pesquisada = input("Informe o nome da turma: ").strip()

    if turma_pesquisada == "":
        print("O nome da turma nao pode ficar vazio.")
        return

    # Seleciona todos os estudantes da turma, inclusive os sem notas.
    alunos_turma = []
    for aluno in estudantes:
        if aluno["turma"].lower() == turma_pesquisada.lower():
            alunos_turma.append(aluno)

    total_estudantes = len(alunos_turma)

    if total_estudantes == 0:
        print("Nao existem estudantes cadastrados nessa turma.")
        return

    completos = 0
    aprovados = 0
    recuperacao = 0
    reprovados = 0
    soma_medias = 0

    # Alunos sem as tres notas entram no total, mas nao nos calculos.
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
    print(f"Total de estudantes cadastrados: {total_estudantes}")
    print(f"Estudantes com avaliacoes completas: {completos}")
    print(f"Aprovados: {aprovados}")
    print(f"Em recuperacao: {recuperacao}")
    print(f"Reprovados: {reprovados}")

    # Evita divisao por zero quando ninguem tem notas completas.
    if completos > 0:
        media_geral = soma_medias / completos
        print(f"Media geral da turma: {media_geral:.1f}")
    else:
        print("Media geral da turma: nao disponivel (sem avaliacoes completas).")

    print("----------------------------------------------")


# Lista principal: os cadastros ficam em memoria enquanto o programa estiver aberto.
estudantes = []


# Loop principal: mostra o menu novamente depois de cada operacao.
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

        case "0":
            print("\nEncerrando o SIGA-Python. Ate mais!")
            break

        case _:
            print("\nOpcao invalida! Escolha uma opcao de 0 a 5.")
