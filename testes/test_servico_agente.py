from datetime import datetime
from unittest.mock import patch

from app.esquemas import (
    Classificacao,
    Exame,
    InterpretacaoGemini,
    RespostaClinica,
    SituacaoPrazo,
)
from app.servicos.servico_agente import analisar_exame


def criar_exame() -> Exame:
    return Exame(
        id_exame=999,
        paciente="Paciente Teste",
        empresa_cliente="Empresa Teste",
        clinica="Clinica Teste",
        cidade="Porto Alegre/RS",
        data_exame=datetime(2026, 12, 8, 10, 0),
        tipo_exame="admissional",
        possui_complementares=False,
    )


def test_analisar_exame_sem_resposta():
    exame = criar_exame()

    resultado = analisar_exame(exame, None)

    assert resultado.classificacao == Classificacao.SEM_RESPOSTA
    assert resultado.situacao_prazo == SituacaoPrazo.NO_LIMITE
    assert resultado.data_limite == datetime(2026, 12, 9, 10, 0)
    assert resultado.revisao_humana is True


def test_analisar_exame_com_resposta():
    exame = criar_exame()

    resposta = RespostaClinica(
        id_exame=999, mensagem="O ASO já foi enviado por e-mail."
    )

    interpretacao = InterpretacaoGemini(
        classificacao=Classificacao.ENVIO_INFORMADO,
        justificativa="A clínica informou o envio do ASO.",
        previsao_informada=None,
        acao_recomendada="Verificar o recebimento do e-mail.",
        informacoes_nao_confirmadas=["Recebimento efetivo do documento"],
    )

    with patch(
        "app.servicos.servico_agente.interpretar_resposta_clinica",
        return_value=interpretacao,
    ) as mock_gemini:
        resultado = analisar_exame(exame, resposta)

    mock_gemini.assert_called_once_with(exame, resposta)

    assert resultado.classificacao == Classificacao.ENVIO_INFORMADO
    assert resultado.situacao_prazo == SituacaoPrazo.NO_LIMITE
    assert resultado.revisao_humana is True
