# Sant ASO Agent

Agente de IA para análise administrativa de respostas clínicas relacionadas à emissão de Atestados de Saúde Ocupacional (ASO).

## 1. Sobre o projeto

O Sant ASO Agent é um protótipo desenvolvido como solução para um desafio técnico da Sant Saúde.

O objetivo é reduzir o trabalho manual de acompanhamento de ASOs, interpretando respostas enviadas pelas clínicas, identificando situações que exigem atenção e recomendando próximas ações administrativas.

A solução combina interpretação de linguagem natural com regras determinísticas de negócio, mantendo a revisão humana como parte do processo.

## 2. Problema que a solução busca resolver

O acompanhamento de ASOs envolve diferentes clínicas, prazos e situações administrativas.

Respostas como:

- Documento enviado por e-mail;
- Exame complementar ainda pendente;
- Paciente não compareceu;
- Responsável pelo atendimento indisponível;
- Ausência de resposta da clínica.

Exigem interpretação e acompanhamento individual.

O agente organiza essas informações e apresenta uma classificação, a situação do prazo e uma ação recomendada.

## 3. Tecnologias utilizadas

| Tecnologia    | Responsabilidade                       |
| ------------- | -------------------------------------- |
| Python 3.12   | Linguagem principal                    |
| FastAPI       | Construção da API REST                 |
| Uvicorn       | Servidor ASGI                          |
| Google Gemini | Interpretação das respostas clínicas   |
| Pydantic      | Modelagem e validação dos dados        |
| Python-dotenv | Gerenciamento de variáveis de ambiente |
| Pytest        | Testes automatizados                   |

## 4. Arquitetura

A aplicação foi organizada em serviços com responsabilidades separadas.

```text
sant-aso-agent/
│
├── app/
│   ├── main.py
│   ├── config.py
│   ├── esquemas.py
│   │
│   └── servicos/
│       ├── servico_agente.py
│       ├── servico_aso.py
│       ├── servico_dados.py
│       └── servico_gemini.py
│
├── dados/
│   ├── exames.csv
│   └── respostas_clinicas.csv
│
├── testes/
│   ├── test_servico_agente.py
│   └── test_servico_aso.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

### Responsabilidades

- `main.py`: disponibiliza o endpoint HTTP.
- `esquemas.py`: define os modelos e classificações utilizados pela aplicação.
- `config.py`: carrega as configurações e credenciais.
- `servico_agente.py`: coordena a análise dos exames.
- `servico_aso.py`: calcula os prazos administrativos.
- `servico_dados.py`: carrega os dados dos arquivos CSV.
- `servico_gemini.py`: realiza a integração com o Google Gemini.

## 5. Fluxo de funcionamento

```text
Requisição HTTP
      |
      v
FastAPI
      |
      v
Serviço do agente
      |
      +----------------------+
      |                      |
      v                      v
Dados dos exames       Respostas clínicas
      |                      |
      +----------+-----------+
                 |
                 v
        Interpretação Gemini
                 |
                 v
       Consolidação em Python
                 |
                 v
        Cálculo dos prazos
                 |
                 v
        Resultado estruturado
                 |
                 v
            Resposta JSON
```

### Separação de responsabilidades entre IA e Python

O Gemini é responsável pela interpretação das mensagens em linguagem natural.

As regras de negócio, especialmente o cálculo dos prazos, permanecem sob responsabilidade do Python.

Essa separação evita delegar cálculos determinísticos à IA e proporciona maior previsibilidade ao processamento.

## 6. Regras de negócio

Os prazos considerados no protótipo são:

| Condição                 | Prazo para emissão do ASO |
| ------------------------ | ------------------------: |
| Exame sem complementares |                  24 horas |
| Exame com complementares |                  72 horas |
| Não comparecimento       |             Não aplicável |

Os prazos são calculados em horas corridas, considerando a data e o horário de realização do exame.

A classificação temporal considera:

- `dentro_do_prazo`: antes do vencimento;
- `no_limite`: exatamente no horário limite;
- `vencido`: após o horário limite;
- `nao_aplicavel`: situação em que o exame não foi realizado.

A existência de exames complementares não significa, por si só, que estejam pendentes. Essa condição depende de confirmação explícita na resposta da clínica.

## 7. Classificações administrativas

O agente contempla as seguintes classificações:

- `envio_informado`
- `exame_complementar_pendente`
- `nao_comparecimento`
- `responsavel_indisponivel`
- `sem_resposta`
- `resposta_ambigua`
- `falha_interpretacao`

As classificações são utilizadas para organizar o acompanhamento e orientar a próxima ação administrativa.

## 8. Instalação e execução

### Pré-requisitos

- Python 3.12 ou superior;
- Chave de API do Google Gemini;
- Git.

### Clonar o repositório

```bash
git clone URL_DO_REPOSITORIO
cd sant-aso-agent
```

### Criar ambiente virtual

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Instalar dependências

```powershell
pip install -r requirements.txt
```

### Configurar variáveis de ambiente

Copie `.env.example` para `.env`:

```powershell
Copy-Item .env.example .env
```

Configure sua chave de API:

```env
GEMINI_API_KEY=sua_chave_aqui
GEMINI_MODEL=gemini-3.5-flash-lite
```

Nunca publique o arquivo `.env` ou compartilhe sua chave de API.

### Executar a aplicação

```powershell
uvicorn app.main:app --reload
```

A API ficará disponível em:

`http://127.0.0.1:8000`

### Documentação interativa

Acesse:

`http://127.0.0.1:8000/docs`

## 9. Endpoint

### POST `/analisar`

Processa os exames cadastrados nos arquivos CSV e retorna os resultados das análises.

A resposta contém:

- Identificador do exame;
- Classificação administrativa;
- Justificativa;
- Ação recomendada;
- Situação do prazo;
- Data limite;
- Indicação de revisão humana;
- Previsão informada;
- Informações ainda não confirmadas.

## 10. Testes automatizados

Para executar os testes:

```powershell
python -m pytest -v
```

O projeto possui sete testes automatizados, contemplando:

- Processamento de exames sem resposta;
- Consolidação de uma resposta interpretada;
- Prazo de 24 horas;
- Prazo de 72 horas;
- Prazo exatamente no limite;
- Prazo vencido;
- Não comparecimento.

## 11. Segurança e privacidade

Foram adotadas medidas básicas de proteção:

- Credenciais armazenadas em variáveis de ambiente;
- Arquivo `.env` excluído do versionamento;
- Arquivo `.env.example` disponibilizado sem credenciais;
- Minimização dos dados enviados ao Gemini;
- Identificadores internos não enviados no prompt;
- Revisão humana mantida nos resultados.

As mensagens originais das clínicas ainda podem conter informações pessoais. O uso em produção exige avaliação adicional de privacidade, proteção de dados, controles de acesso e tratamento adequado das informações enviadas a serviços externos.

## 12. Limitações do protótipo

Esta implementação foi desenvolvida para demonstrar o fluxo administrativo proposto no desafio.

Atualmente:

- Os dados são carregados de arquivos CSV;
- O processamento é iniciado por uma requisição HTTP;
- A interpretação depende da disponibilidade da API Gemini;
- Não existe banco de dados;
- Não existe integração automática com e-mail ou sistemas clínicos;
- Os resultados exigem revisão humana.

O protótipo não realiza diagnósticos médicos nem determina aptidão ocupacional.

---

**Projeto desenvolvido como demonstração técnica para o desafio Sant Saúde.**
