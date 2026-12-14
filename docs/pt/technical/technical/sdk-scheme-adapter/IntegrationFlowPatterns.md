---
i18n_source_sha: b7814a1a11b92f5e86b94d211eee57bcfe914665
---

# Padrões de integração de sistemas de core banking com o Mojaloop

A integração de um sistema de core banking num fluxo de transações moderno, em tempo real e baseado no modelo «push» pode apresentar alguns desafios. Estes dependem, em grande medida, das APIs de integração disponibilizadas pelos fornecedores. Este documento aborda como deveria ser uma integração ideal, algumas das limitações típicas observadas nas APIs dos fornecedores, bem como os padrões de fluxo utilizados para superar algumas dessas limitações e uma análise dos riscos envolvidos.

## Padrões de integração do DFSP pagador

Existem três padrões que podem ser utilizados na criação das integrações do DFSP pagador
1. Integração de transferência **em três fases**. Esta alinha-se com as três fases da transação do Mojaloop. Ou seja: Descoberta, Acordo e Transferência.
1. **Integração com API dupla**. Este padrão é descrito em pormenor no diagrama de sequência abaixo. Envolve a combinação das fases de Descoberta e Acordo como primeira fase; os resultados são apresentados ao Pagador para confirmação; seguindo-se a execução da fase de Transferência como segunda fase.
![DFSP pagador Double Integration API Flow Pattern](../../../../technical/technical/sdk-scheme-adapter/assets/sequence/PayerDFSPDoubleIntegrationApiPattern.svg)
1. **Integração com API única**. Este padrão é descrito em pormenor no diagrama de sequência abaixo. Aqui, as três fases são combinadas para produzir uma única chamada de transferência síncrona.
![DFSP pagador Single Integration API Flow Pattern](../../../../technical/technical/sdk-scheme-adapter/assets/sequence/PayerDFSPSingleIntegrationApiPattern.svg)

::: tip Confirmação em duas fases
Todos os padrões de integração do DFSP pagador permitem uma confirmação em duas fases (fase de reserva e fase de confirmação).
:::

## Padrão de integração ideal do DFSP beneficiário
Idealmente, as APIs de um fornecedor deverão fornecer o seguinte.
1. Para poder realizar verificações no âmbito da prevenção do branqueamento de capitais antes da transferência e de forma independente desta.
1. Para poder calcular as comissões de uma transferência antecipadamente e independentemente da mesma.
1. Para poder realizar a transferência em duas fases. Ou seja, uma fase de reserva e, em seguida, uma fase de confirmação.

Se estas estiverem disponíveis na API do fornecedor, é possível criar uma integração ideal que reduza os erros de reconciliação quando ocorrem erros inesperados e que apresente o menor risco para o DFSP.

### Padrão de fluxo de integração ideal do beneficiário

Neste caso, as verificações AML e as comissões são calculadas na fase de acordo, e a fase de transferência é realizada em duas etapas, nomeadamente uma fase de reserva e uma fase de confirmação.

![DFSP beneficiário Integration Ideal Pattern](../../../../technical/technical/sdk-scheme-adapter/assets/sequence/PayeeDFSPIdealPattern.svg)

::: warning Limitação comum
Uma limitação comum no Fornecedor API é o facto de todas estas funções estarem combinadas numa única chamada de fase única API para efetuar uma transferência.
:::

## A API do fornecedor só permite uma única chamada à API
Caso o Sistema Bancário Central apenas permita uma única chamada API para realizar todas as verificações e fases relacionadas com transferências, há dois padrões que devem ser tidos em conta.
1. Transferência de chamada na notificação de ligação
![DFSP beneficiário Integration during Patch Notification](../../../../technical/technical/sdk-scheme-adapter/assets/sequence/PayeeDFSPSingleIntegrationApiOnPatchPattern.svg)
Uma falha a qualquer momento após a notificação PATCH **[Passo 17]** resultará num erro de reconciliação. Esta situação pode ser contornada através da implementação de métodos de compensação. Por exemplo, iniciar uma transferência de reembolso caso ocorra um erro após o passo 17.
1. Transferência de chamada na fase de transferência.
![DFSP beneficiário Integration during transfer phase](../../../../technical/technical/sdk-scheme-adapter/assets/sequence/PayeeDFSPSingleIntegrationApiOnTransferPattern.svg)
Este procedimento não é, em geral, recomendado, uma vez que normalmente não é possível cancelar uma transferência. Se a transferência for para uma conta interna — por exemplo, para o reembolso de um empréstimo —, então este procedimento torna-se vantajoso.
