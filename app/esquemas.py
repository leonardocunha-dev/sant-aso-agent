from pydantic import BaseModel, Field
from datetime import datetime
from enum import Enum

class Classificacao(str, Enum):
    ENVIO_INFORMADO = "envio_informado"
    EXAME_COMPLEMENTAR_PENDENTE = "exame_complementar_pendente"
    NAO_COMPARECIMENTO = "nao_comparecimento"
    RESPONSAVEL_INDISPONIVEL = "responsavel_indisponivel"
    SEM_RESPOSTA = "sem_resposta"
    RESPOSTA_AMBIGUA = "resposta_ambigua"


class SituacaoPrazo(str, Enum):
    DENTRO_DO_PRAZO = "dentro_do_prazo"
    NO_LIMITE = "no_limite"
    VENCIDO = "vencido"
    NAO_CONFIGURADO = "nao_configurado"
    NAO_APLICAVEL = "nao_aplicavel"

class Exame(BaseModel):
  id_exame: int
  paciente: str
  empresa_cliente: str
  clinica: str
  cidade: str
  data_exame: datetime
  tipo_exame: str
  possui_complementares: bool

class RespostaClinica(BaseModel):
  id_exame: int
  mensagem: str
  data_resposta: datetime | None = None

class ResultadoAnalise(BaseModel):
  id_exame: int
  classificacao: Classificacao
  justificativa: str
  acao_recomendada: str
  situacao_prazo: SituacaoPrazo
  data_limite: datetime | None = None
  revisao_humana: bool = True
