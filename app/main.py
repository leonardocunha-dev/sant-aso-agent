from fastapi import FastAPI

from app.esquemas import ResultadoAnalise
from app.servicos.servico_agente import analisar_todos_exames

# Inicializa a aplicação FastAPI
app = FastAPI(
    title="Sant ASO Agent",
    description="Agente de análise administrativa de ASO",
    version="1.0.0",
)


# Endpoint para analisar todos os exames cadastrados
@app.post("/analisar", response_model=list[ResultadoAnalise])
def analisar_exames():
    resultados = analisar_todos_exames()

    return resultados
