horarios = [8, 9, 10, 11, 12, 13, 14, 15]
dias = ["Seg", "Ter", "Qua", "Qui", "Sex"]

agenda_reservas = [
    [{"horario": horario, "situacao": "LIVRE"} for horario in horarios] for dia in dias
]
historico_agendamentos = []


def menu():
    while True:
        opcao = int(input("Digite o número da opção escolhida: "))

        if opcao < 1 or opcao > 6:
            print("Opção inexistente! Escolha uma opção válida: ")
        else:
            if opcao == 1:
                mostrar_agenda(agenda_reservas)
            elif opcao == 2:
                consultar_horario(agenda_reservas)
            elif opcao == 3:
                fazer_reserva(agenda_reservas, historico_agendamentos)
            elif opcao == 4:
                cancelar_reserva(agenda_reservas, historico_agendamentos)
            elif opcao == 5:
                mostrar_relatorios(agenda_reservas)
            else:
                break


def mostrar_agenda(agenda):

    print("Agenda Semanal de Reservas de Sala: ")
    print("-----------------------")
    for i in range(len(agenda)):
        frase = ""
        print(f"{dias[i]}")
        for j in range(len(agenda[i])):
            frase += str(agenda[i][j]["horario"]) + " : "
            frase += str(agenda[i][j]["situacao"]) + " | "
        print(frase)


def consultar_horario(agenda):
    posicao_dia, posicao_horarios = definir_opcoes()

    print(f"Dia: {dias[posicao_dia]}")
    print(
        f"Horário : {agenda[posicao_dia][posicao_horarios]['horario']} | {agenda[posicao_dia][posicao_horarios]['situacao']} "
    )


def fazer_reserva(agenda, historico):
    posicao_dia, posicao_horarios = definir_opcoes()
    situacao_reserva = agenda[posicao_dia][posicao_horarios]["situacao"]

    if situacao_reserva != "LIVRE":
        print("Horário indisponível para reserva!")

    else:
        while True:
            nome = input("Digite o seu nome para fazer a reserva: ")

            if len(nome) >= 3:
                break
            print("Digite um nome válido por favor: ")

        while True:
            motivo = input("Digite o motivo para fazer a reserva: ")

            if len(motivo) >= 3:
                break
            print("Digite um motivo válido por favor: ")

        agenda[posicao_dia][posicao_horarios]["situacao"] = nome + " - " + motivo
        print(agenda[posicao_dia][posicao_horarios])
        mostrar_agenda(agenda)

        historico.append(
            "Reserva criada | "
            + "Dia: "
            + dias[posicao_dia]
            + ", Horário: "
            + str(horarios[posicao_horarios])
            + " : "
            + nome
            + " - "
            + motivo
        )


def definir_opcoes():
    while True:
        print("1 = Segunda-feira ")
        print("2 = Terça-feira ")
        print("3 = Quarta-feira ")
        print("4 = Quinta-feira ")
        print("5 = Sexta-feira ")

        opcao_dia = int(input("Digite o número correspondente ao dia escolhido: "))
        if opcao_dia >= 1 and opcao_dia <= 5:
            break
        print("Opção inexistente!, digite uma opção válida: ")

    while True:
        opcao_horario = int(input("Digite o horário desejado: "))
        if opcao_horario >= 8 and opcao_horario <= 15:
            break
        print("Horário inexistente para reservar!")

    posicao_horarios = horarios.index(opcao_horario)
    posicao_dia = opcao_dia - 1

    return posicao_dia, posicao_horarios


def cancelar_reserva(agenda, historico):
    posicao_dia, posicao_horarios = definir_opcoes()
    situacao_reserva = agenda[posicao_dia][posicao_horarios]["situacao"]

    if situacao_reserva == "LIVRE":
        print("Não há reserva para cancelar neste dia e horário!")
    else:
        while True:
            confirmacao = input(
                "Digite S ou N para confirmar ou não o cancelamento da reserva: "
            )

            if confirmacao.upper() != "S" and confirmacao.upper() != "N":
                print("Digite S para sim ou N para não: ")
            else:
                if confirmacao.upper() == "S":
                    agenda[posicao_dia][posicao_horarios]["situacao"] = "LIVRE"
                    print("Cancelamento feito com sucesso!")
                    mostrar_agenda(agenda)
                    break
                else:
                    break

        historico.append(
            "Reserva cancelada | "
            + "Dia: "
            + dias[posicao_dia]
            + ", Horário: "
            + str(horarios[posicao_horarios])
        )


def mostrar_relatorios(agenda):
    print("Histórico de agendamentos e cancelamentos: ")
    print("-------------")
    for i in historico_agendamentos:
        print(i)

    mostrar_total(agenda)
    buscar_nome(agenda)


def mostrar_total(matriz_base):
    contador_horarios_ocupados = 0
    relacao_ocupacao_dia = []
    relacao_ocupacao_horario = []

    for i in range(len(matriz_base)):
        horarios_ocupados_por_dia = 0

        for j in range(len(matriz_base[i])):
            horarios_ocupados = {}
            if matriz_base[i][j]["situacao"] != "LIVRE":
                contador_horarios_ocupados += 1
                horarios_ocupados_por_dia += 1
                horarios_ocupados = matriz_base[i][j]["horario"]
                relacao_ocupacao_horario.append(horarios_ocupados)
        relacao_ocupacao_dia.append(horarios_ocupados_por_dia)

    relacao_quantidade = []
    for index, i in enumerate(relacao_ocupacao_horario):
        quantidade = relacao_ocupacao_horario.count(i)
        relacao_quantidade.append({i: quantidade})

    if quantidade > 1:
        del relacao_quantidade[index]

    for i in relacao_quantidade:
        for horario, quantidade in i.items():
            print(f"Horário: {horario}h - {quantidade} reserva(s)")

    mais_ocupado = max(relacao_ocupacao_dia)

    dias_mais_ocupados = []

    for index, i in enumerate(relacao_ocupacao_dia):
        if i == mais_ocupado:
            dias_mais_ocupados.append(dias[index])

    print(f"Horários disponíveis: {40 - contador_horarios_ocupados}")
    print(f"Horários ocupados: {contador_horarios_ocupados}")
    print(f"Dias mais ocupados: {', '.join(dias_mais_ocupados)} - {mais_ocupado}")


def buscar_nome(agenda):
    relacao_nomes = []

    for i in range(len(agenda)):
        for j in range(len(agenda[i])):
            if agenda[i][j]["situacao"] != "LIVRE":
                nome = agenda[i][j]["situacao"].split()[0]
                relacao_nomes.append(nome)

    relacao_quantidade = []
    for index, i in enumerate(relacao_nomes):
        quantidade = relacao_nomes.count(i)
        relacao_quantidade.append({i: quantidade})
    if quantidade > 1:
        del relacao_quantidade[index]

    print("Número de reservas por cliente: ")
    for i in relacao_quantidade:
        for nome, quantidade in i.items():
            print(f"Nome: {nome} - {quantidade} reserva(s)")


menu()
