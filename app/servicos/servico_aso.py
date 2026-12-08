from datetime import datetime, timedelta
from app.esquemas import Exame, SituacaoPrazo

def calcular_prazo(
  exame: Exame,
  referencia: datetime,
  nao_compareceu: bool = False
  ):
    # Verifica se o cliente compareceu ao exame.
    if nao_compareceu:
        return None, SituacaoPrazo.NAO_APLICAVEL

    # Define o prazo conforme o tipo de exame.
    if exame.possui_complementares:
        horas_prazo = 72
    else:
        horas_prazo = 24

    # Calcula a data limite para envio do ASO.
    data_limite = exame.data_exame + timedelta(hours=horas_prazo)

    # Verifica a situação do prazo.
    if referencia < data_limite:
        situacao = SituacaoPrazo.DENTRO_DO_PRAZO
    elif referencia == data_limite:
        situacao = SituacaoPrazo.NO_LIMITE
    else:
        situacao = SituacaoPrazo.VENCIDO

    return data_limite, situacao
