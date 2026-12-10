# Diário de raciocínio e desenvolvimento

## Sant ASO Agent

### 1. Entendendo o problema

Quando recebi o desafio, procurei primeiro entender o problema que estava por trás da solicitação, antes de pensar em tecnologias ou começar a escrever código.

O cenário envolvia o acompanhamento de exames ocupacionais e o recebimento dos respectivos Atestados de Saúde Ocupacional (ASO). Quando o documento não chega dentro do prazo esperado, alguém precisa entrar em contato com a clínica, interpretar a resposta recebida e decidir qual deve ser a próxima ação.

Percebi que uma parte importante desse trabalho não estava simplesmente em identificar documentos atrasados, mas em interpretar respostas que podem apresentar situações diferentes: um documento que já foi enviado, um exame complementar ainda pendente, um paciente que não compareceu, entre outras possibilidades.

Minha ideia foi desenvolver um agente que auxiliasse nessa análise administrativa, organizando as informações e sugerindo ações para facilitar o acompanhamento.

Preferi manter a participação humana nas decisões, sem permitir que a IA assumisse responsabilidades que não cabem a ela.

### 2. Escolhas técnicas e arquitetura

Optei por utilizar Python e FastAPI para desenvolver uma API, pois tenho mais afinidade com Python e considerei uma solução adequada ao tamanho do desafio, simples de executar e que permitiria demonstrar o funcionamento por meio da documentação interativa do próprio FastAPI.

Escolhi utilizar arquivos CSV como fonte de dados. Para este protótipo, considerei desnecessário introduzir um banco de dados, pois poderia trabalhar diretamente com os casos apresentados no desafio e demonstrar o fluxo de análise sem aumentar a complexidade da implementação.

Para a interpretação das respostas das clínicas, escolhi integrar o Gemini. A ideia foi utilizar a IA na parte em que existe maior necessidade de interpretação de linguagem natural, deixando as regras objetivas sob responsabilidade do Python.

Essa separação foi uma das decisões mais importantes da arquitetura:

- O Gemini interpreta o conteúdo das respostas das clínicas e identifica a situação apresentada.
- O Python calcula os prazos, consolida as informações e organiza o resultado.
- O Pydantic valida a estrutura dos dados utilizados e retornados pela aplicação.
- O FastAPI disponibiliza o processo por meio de um endpoint.

Dessa forma, procurei evitar que a IA ficasse totalmente responsável por cálculos ou regras de negócio que poderiam ser implementados diretamente no código.

### 3. Regras de negócio e pontos de atenção

Durante a análise do desafio, identifiquei que o cálculo dos prazos precisava respeitar algumas regras específicas informadas pela Sant.

Os prazos definidos foram:

- 24 horas para exames sem necessidade de exames complementares.
- 72 horas para exames com necessidade de exames complementares.

Também considerei que as horas são corridas, incluindo noites, finais de semana e feriados.

Outro cuidado foi não confundir a existência de exames complementares com a confirmação de que algum deles ainda está pendente. A informação de que um exame possui complementares não significa, por si só, que existe uma pendência.

Também identifiquei situações que exigiam tratamento específico:

- Um ASO informado como enviado não deve ser considerado automaticamente recebido.
- A ausência de resposta da clínica não significa necessariamente que existe uma pendência de exame complementar.
- Quando o paciente não comparece, não faz sentido calcular um prazo de entrega de ASO como se o exame tivesse sido realizado.
- Quando a resposta informa uma previsão de entrega, essa previsão precisa ser preservada como informação de acompanhamento, e não tratada como garantia de cumprimento.

Esses detalhes influenciaram tanto a implementação quanto as instruções fornecidas ao Gemini.

### 4. Utilização da inteligência artificial durante o desenvolvimento

Utilizei o ChatGPT (OpenAI) como apoio durante o desenvolvimento, principalmente para discutir alternativas de arquitetura, compreender recursos das bibliotecas utilizadas, revisar implementações e investigar problemas encontrados.

Procurei desenvolver o projeto por etapas. Em vez de simplesmente solicitar uma implementação completa, fui trabalhando módulo por módulo, buscando entender a responsabilidade de cada parte e o motivo das decisões tomadas.

Também utilizei a IA na própria aplicação, por meio da integração com o Gemini. Nesse caso, precisei preparar instruções para limitar a interpretação ao contexto administrativo, evitar informações inventadas e deixar claras as informações que ainda precisavam de confirmação.

Considerei importante que a resposta do modelo tivesse uma estrutura previsível. Por isso, utilizei modelos Pydantic e a saída estruturada do Gemini, facilitando a validação e a utilização das informações pela aplicação.

Procurei não depender apenas das respostas da IA. Sempre que possível, validei o funcionamento por meio de testes e regras implementadas diretamente no código.

### 5. Desenvolvimento e validação

Organizei a aplicação separando os esquemas de dados, as configurações, o carregamento dos arquivos, as regras de prazo, a comunicação com o Gemini e a lógica principal do agente.

Essa divisão teve como objetivo facilitar a compreensão e a manutenção do projeto, evitando concentrar todas as responsabilidades em um único arquivo.

Durante a implementação, procurei validar os componentes individualmente antes de avançar para a integração.

Também desenvolvi testes automatizados para verificar situações importantes, como:

- Cálculo do prazo de 24 horas.
- Cálculo do prazo de 72 horas.
- Exame exatamente no limite do prazo.
- Exame com prazo vencido.
- Situação de não comparecimento.
- Análise de exame sem resposta da clínica.
- Consolidação de uma análise com resposta da clínica.

Ao final dessa etapa, executei a suíte de testes e obtive sete testes aprovados.

Também utilizei a documentação interativa do FastAPI para executar o endpoint de análise e verificar o retorno da aplicação com os dados do desafio.

### 6. Decisões de escopo e limitações

Procurei manter o projeto dentro do que foi solicitado, evitando acrescentar funcionalidades que aumentariam a complexidade sem contribuir diretamente para o objetivo do desafio.

Por isso, optei por não desenvolver uma interface visual, banco de dados ou outras integrações. Preferi concentrar o tempo disponível no funcionamento do agente.

Como se trata de um protótipo, os dados ainda são armazenados em CSV, a análise é iniciada manualmente pela API e os resultados da IA precisam de revisão humana. São pontos que poderiam ser evoluídos em uma implementação voltada à utilização real.

### 7. Considerações finais

O desenvolvimento do Sant ASO Agent foi uma oportunidade incrível, didática e desafiadora. Pude trabalhar com um problema operacional realista e explorar uma aplicação prática de inteligência artificial integrada a regras de negócio.

Um dos principais aprendizados foi perceber que utilizar IA em uma aplicação não significa deixar toda a lógica sob responsabilidade de um modelo. É importante entender quais partes exigem interpretação, quais podem ser resolvidas diretamente pelo código e onde a participação humana continua sendo necessária.

Também procurei manter a solução simples e organizada, sem acrescentar componentes que não fossem necessários para o objetivo proposto.

Minha intenção foi entregar um protótipo funcional, demonstrar meu processo de desenvolvimento e, principalmente, construir uma solução cujas escolhas técnicas eu consiga explicar e justificar.
