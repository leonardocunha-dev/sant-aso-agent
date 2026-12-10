from datetime import datetime

from app.esquemas import (
    Classificacao,
    Exame,
    InterpretacaoGemini,
    RespostaClinica,
    ResultadoAnalise,
)
from app.servicos.servico_aso import calcular_prazo
from app.servicos.servico_dados import carregar_exames, carregar_respostas
from app.servicos.servico_gemini import consultar_gemini

# Data e horário referência do desafio
DATA_REFERENCIA = datetime(2026, 12, 9, 10, 0)


def carregar_dados_agente():
    # Carrega os exames e as respostas clínicas.
    exames = carregar_exames()
    respostas = carregar_respostas()

    # Cria um dicionário para localizar respostas pelo ID do exame.
    respostas_por_exame = {}

    for resposta in respostas:
        respostas_por_exame[resposta.id_exame] = resposta

    # Associar cada exame à sua respectiva resposta.
    exames_com_respostas = []

    for exame in exames:
        resposta = respostas_por_exame.get(exame.id_exame)

        exames_com_respostas.append({"exame": exame, "resposta": resposta})

    return exames_com_respostas


def tratar_exame_sem_resposta(exame):
    # Calcula o prazo do ASO.
    data_limite, situacao_prazo = calcular_prazo(exame, DATA_REFERENCIA)

    # Monta o resultado da análise.
    resultado = ResultadoAnalise(
        id_exame=exame.id_exame,
        classificacao=Classificacao.SEM_RESPOSTA,
        justificativa="Nenhuma resposta da clínica foi registrada.",
        acao_recomendada="Solicitar atualização à clínica.",
        situacao_prazo=situacao_prazo,
        data_limite=data_limite,
    )

    return resultado


def interpretar_resposta_clinica(exame, resposta):
    # Monta o contexto administrativo para o Gemini.
    mensagem = f"""
  Você é um assistente de análise administrativa de ASOs.

  Analise a resposta clínica considerando:

  Tipo de exame: {exame.tipo_exame}
  Possui exames complementares: {exame.possui_complementares}

  Resposta da clínica:
  {resposta.mensagem}

  Identifique a classificação mais adequada.

  Regras:
    - Não invente informações.
    - Não considere exames complementares pendentes sem confirmação explícita.
    - Não confunda envio informado com recebimento confirmado.
    - Não tome decisões médicas.
    - Se a mensagem for insuficiente, classifique como resposta ambígua.
    - A previsão informada deve refletir somente uma previsão explicitamente mencionada.
    - As informações não confirmadas devem conter apenas fatos relevantes
      que ainda precisam ser verificados.
    - Preserve os termos utilizados pela clínica, sem alterar
      o papel ou a identificação das pessoas.
    - Não presuma que haverá reagendamento; recomende confirmar
      essa necessidade quando não houver informação suficiente.
  """

    # Solicita a interpretação estruturada ao Gemini.
    interpretacao = consultar_gemini(mensagem)

    return interpretacao


def consolidar_resultado(exame, interpretacao: InterpretacaoGemini):
    # Verifica se a clínica informou que o paciente não compareceu.
    nao_compareceu = interpretacao.classificacao == Classificacao.NAO_COMPARECIMENTO

    # Calcula o prazo conforme as regras de negócio.
    data_limite, situacao_prazo = calcular_prazo(exame, DATA_REFERENCIA, nao_compareceu)

    # Monta o resultado final da análise.
    resultado = ResultadoAnalise(
        id_exame=exame.id_exame,
        classificacao=interpretacao.classificacao,
        justificativa=interpretacao.justificativa,
        acao_recomendada=interpretacao.acao_recomendada,
        situacao_prazo=situacao_prazo,
        data_limite=data_limite,
        previsao_informada=interpretacao.previsao_informada,
        informacoes_nao_confirmadas=interpretacao.informacoes_nao_confirmadas,
    )

    return resultado


def analisar_exame(exame: Exame, resposta: RespostaClinica | None) -> ResultadoAnalise:

    # Verifica se existe resposta da clínica.
    if resposta is None:
        return tratar_exame_sem_resposta(exame)

    # Interpreta a resposta utilizando o Gemini.
    interpretacao = interpretar_resposta_clinica(exame, resposta)

    # Consolida a interpretação com as regras de negócio.
    resultado = consolidar_resultado(exame, interpretacao)

    return resultado


def analisar_todos_exames() -> list[ResultadoAnalise]:
    # Carrega os exames associados às respostas clínicas.
    dados = carregar_dados_agente()

    # Armazena os resultados das análises.
    resultados = []

    # Analisa cada exame individualmente.
    for item in dados:
        resultado = analisar_exame(item["exame"], item["resposta"])

        resultados.append(resultado)

    return resultados
