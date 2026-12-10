# Investigação da demora na API do Gemini

## O que aconteceu?

Durante um teste da demonstração para a entrevista, uma chamada ao Gemini demorou aproximadamente 15 a 18 minutos para retornar.

Minha principal suspeita é que tenha ocorrido uma instabilidade temporária no serviço ou na comunicação com a API, pois tentei novamente em outros momentos e o tempo de resposta voltou ao normal.

Não tenho registros suficientes para confirmar exatamente o que aconteceu.

## O que poderia ser melhorado?

Algumas melhorias que eu consideraria após entender buscando sobre:

**1. Limitar o tempo de espera (timeout)**

Definiria um tempo máximo para aguardar uma resposta da API. Assim, o sistema não ficaria esperando indefinidamente.

**2. Tentar novamente em caso de falha**

Se ocorrer um erro temporário, o sistema poderia realizar uma nova tentativa, com um pequeno intervalo entre elas.

Exemplo simplificado:

```python
import time

for tentativa in range(3):
    try:
        resultado = consultar_gemini(mensagem)
        break
    except Exception:
        if tentativa == 2:
            raise

        time.sleep(2)
```

Esse exemplo é apenas ilustrativo dos materiais que encontrei pela internet. Na aplicação real, seria necessário identificar quais erros permitem uma nova tentativa.

**3. Registrar os erros**

Utilizaria o módulo `logging` do Python para registrar quando uma chamada demora ou apresenta algum problema.

## Conclusão

Acredito que o problema tenha sido uma instabilidade temporária, mas não consigo confirmar sua origem sem registros técnicos daquela execução.

Como melhoria futura, considero importante implementar limites de espera, novas tentativas controladas e registros de erros para facilitar a identificação de problemas.
