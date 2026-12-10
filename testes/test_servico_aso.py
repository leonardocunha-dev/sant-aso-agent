from datetime import datetime

from app.esquemas import Exame, SituacaoPrazo
from app.servicos.servico_aso import calcular_prazo


def criar_exame(possui_complementares: bool) -> Exame:
    return Exame(
        id_exame=999,
        paciente="Paciente Teste",
        empresa_cliente="Empresa Teste",
        clinica="Clinica Teste",
        cidade="Porto Alegre/RS",
        data_exame=datetime(2026, 12, 8, 10, 0),
        tipo_exame="admissional",
        possui_complementares=possui_complementares,
    )


def test_prazo_de_24_horas():
    exame = criar_exame(False)
    referencia = datetime(2026, 12, 9, 9, 0)

    data_limite, situacao = calcular_prazo(exame, referencia)

    assert data_limite == datetime(2026, 12, 9, 10, 0)
    assert situacao == SituacaoPrazo.DENTRO_DO_PRAZO


def test_prazo_de_72_horas():
    exame = criar_exame(True)
    referencia = datetime(2026, 12, 11, 9, 0)

    data_limite, situacao = calcular_prazo(exame, referencia)

    assert data_limite == datetime(2026, 12, 11, 10, 0)
    assert situacao == SituacaoPrazo.DENTRO_DO_PRAZO


def test_prazo_exatamente_no_limite():
    exame = criar_exame(False)
    referencia = datetime(2026, 12, 9, 10, 0)

    data_limite, situacao = calcular_prazo(exame, referencia)

    assert data_limite == referencia
    assert situacao == SituacaoPrazo.NO_LIMITE


def test_prazo_vencido():
    exame = criar_exame(False)
    referencia = datetime(2026, 12, 9, 10, 1)

    data_limite, situacao = calcular_prazo(exame, referencia)

    assert situacao == SituacaoPrazo.VENCIDO


def test_nao_comparecimento():
    exame = criar_exame(False)
    referencia = datetime(2026, 12, 9, 10, 0)

    data_limite, situacao = calcular_prazo(exame, referencia, nao_compareceu=True)

    assert data_limite is None
    assert situacao == SituacaoPrazo.NAO_APLICAVEL
