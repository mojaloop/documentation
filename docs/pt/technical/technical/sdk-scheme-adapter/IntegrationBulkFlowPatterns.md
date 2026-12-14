---
i18n_source_sha: 6e70d5a2185e59c1c6fa32d50cb4d7807bb1e05d
---

# Integração de sistemas de core banking através de transferências em massa
Existem três modelos que podem ser utilizados na criação das integrações do DFSP pagador para transferências em massa.
1. Integração da transferência **em três fases**. Isto está em consonância com as três fases da transação do Mojaloop: Descoberta, Acordo e Transferência.
1. **Integração «Double API»**. Este padrão é descrito em pormenor no diagrama de sequência abaixo. Implica a combinação das fases de Descoberta e Acordo; na primeira fase, os resultados são apresentados ao Pagador para confirmação; em seguida, a fase de Transferência é executada como segunda fase.
![DFSP pagador Double Integration API Flow Pattern](../../../../technical/technical/sdk-scheme-adapter/assets/sequence/PayerDFSPBulkDoubleIntegrationApiPattern.svg)
1. **Integraçãa API Única**. Este padrão é descrito em pormenor no diagrama de sequência abaixo. Aqui, as três fases são combinadas para produzir uma única chamada de transferência síncrona.
![DFSP pagador Single Integration API Flow Pattern](../../../../technical/technical/sdk-scheme-adapter/assets/sequence/PayerDFSPBulkSingleIntegrationApiPattern.svg)


::: tip Confirmação em duas fases
Todos os padrões de integração do DFSP pagador permitem uma confirmação em duas fases (fase de reserva e fase de confirmação).
:::

## Requisitos do DFSP beneficiário
As atualizações do SDK Scheme Adapter garantirão que os DFSPs que tenham integrado o Mojaloop não tenham de efetuar qualquer alteração para poderem suportar a receção de transferências em massa. Ou seja, o SDK Scheme Adapter receberá mensagens de transferência em massa e convertê-las-á em mensagens de transferência individuais.
Caso um DFSP beneficiário pretenda tirar partido da mensagem de transferência em massa, a integração para mensagens em massa pode ser implementada sempre que tal se justifique para cada DFSP beneficiário.


## Padrão de fluxo de integração ideal do beneficiário

Neste caso, as verificações AML e as comissões são calculadas na fase de acordo, e a fase de transferência é realizada em duas etapas, nomeadamente uma fase de reserva e uma fase de confirmação.

![DFSP beneficiário Bulk Integration Ideal Pattern](../../../../technical/technical/sdk-scheme-adapter/assets/sequence/PayeeDFSPBulkIdealPattern.svg)

## A API do fornecedor só permite uma única chamada à API
Se os sistemas de core banking permitirem apenas uma única chamada API para realizar todas as verificações e fases relacionadas com a transferência. Este é o padrão com suporte mais comum.
### Chamar a transferência na notificação PATCH
![DFSP beneficiário Integration during Patch Notification](../../../../technical/technical/sdk-scheme-adapter/assets/sequence/PayeeDFSPBulkSingleIntegrationApiOnPatch.svg)
Uma falha a qualquer momento após a notificação PATCH **[Passo 19]** resultará num erro de reconciliação. Esta situação pode ser contornada através da implementação de métodos de compensação. Por exemplo, iniciar uma transferência de reembolso caso ocorra um erro após o passo 19.
