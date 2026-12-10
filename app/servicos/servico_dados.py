import csv
from datetime import datetime

from app.esquemas import Exame, RespostaClinica


def carregar_exames():
    exames = []

    arquivo = open("dados/exames.csv", "r", encoding="utf-8-sig", newline="")

    leitor = csv.DictReader(arquivo)

    for linha in leitor:
        # Converte o campo de complementares para booleano.
        if linha["complementares"].strip().lower() == "sim":
            possui_complementares = True
        else:
            possui_complementares = False

        # Converte a data do CSV para datetime.
        data_exame = datetime.strptime(linha["data_exame"], "%Y-%m-%d %H:%M")

        # Cria um objeto Exame.
        exame = Exame(
            id_exame=int(linha["id_exame"]),
            paciente=linha["paciente"],
            empresa_cliente=linha["empresa_cliente"],
            clinica=linha["clinica"],
            cidade=linha["cidade"],
            data_exame=data_exame,
            tipo_exame=linha["tipo_exame"],
            possui_complementares=possui_complementares,
        )

        exames.append(exame)

    arquivo.close()

    return exames


def carregar_respostas():
    respostas = []
    arquivo = open(
        "dados/respostas_clinicas.csv", "r", encoding="utf-8-sig", newline=""
    )

    leitor = csv.DictReader(arquivo)

    for linha in leitor:
        resposta = RespostaClinica(
            id_exame=int(linha["id_exame"]), mensagem=linha["resposta_da_clinica"]
        )

        respostas.append(resposta)

    arquivo.close()

    return respostas
