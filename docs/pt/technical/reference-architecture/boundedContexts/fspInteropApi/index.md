---
i18n_source_sha: 8e275f1dcc0523d64f96eab8f41c42b7b01ac4a1
---

# BC da API de Interoperabilidade de FSPs

O Contexto Delimitado da API de Interoperabilidade de FSPs proporciona acesso às operações e recursos internos que o ecossistema Mojaloop disponibiliza a um determinado participante. Este Contexto Delimitado é responsável por fornecer a um Participante interfaces através das quais este pode realizar e executar tarefas no Mojaloop. É também responsável por fornecer feedback ao Participante relativamente a diferentes notificações e mensagens do sistema que um participante deve esperar receber.

## Visão geral das funcionalidades

A FSP IOP API interage com diversos contextos delimitados e, por isso, apresenta-se aqui uma visão simplificada; para mais informações sobre os eventos e as ligações que a FSP IOP API fornece e consome, consulte as Interfaces Comuns do Mojaloop [^1]. Os contextos delimitados que estão integrados com a FSP IOP API são:

-   Contexto Delimitado de Pesquisa e Descoberta de Contas [^14]
- Contexto Delimitado de Notificações e Alertas [^27]
- Contexto Delimitado de Gestão do Ciclo de Vida do Participante [^26]
- Contexto Delimitado de Cotação/Acordo [^19]
- Contexto Delimitado de Transferências [^22]
- Contexto Delimitado de Liquidação [^21]

![Use Case - FSP Interoperability API Functional Overview](../../../../../technical/reference-architecture/boundedContexts/fspInteropApi/assets/0-0-functional-overview.jpg)

> Visão geral funcional da API de Interoperabilidade de FSPs

## Termos

Termos com um significado específico e geralmente aceite no Contexto Delimitado em que são utilizados.

| Termo        | Descrição                                                                                                                                                      |
| ----------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **(D) FSP**      | Prestador de serviços financeiros (digitais)                                                                                                                             |
| **Participante** | Prestador de serviços financeiros (FSP) que se registou no ecossistema Mojaloop. Permite que o referido FSP efetue transações com outros participantes                 |
| **FSP IOP API** | Interface de Programação de Aplicações para a Interoperabilidade de Prestadores de Serviços Financeiros, a API que proporciona acesso às funções e funcionalidades do ecossistema Mojaloop. |
| **Pagador**       | O pagador dos fundos eletrónicos numa transação de pagamento.                                                                                                          |
| **FSP pagador**   | Prestador de serviços financeiros do pagador.                                                                                                                              |
| **Beneficiário**       | O destinatário dos fundos eletrónicos numa transação de pagamento.                                                                                                      |
| **FSP beneficiário**   | Prestador de serviços financeiros do beneficiário.                                                                                                                              |

## Casos de uso

### Nota

As definições dos casos de uso estipuladas na Especificação de Interoperabilidade Open API para FSP [^2] não foram alteradas e, por conseguinte, a Arquitetura de Referência foi concebida de forma a alterar apenas a orquestração em segundo plano dos serviços internos do Mojaloop e dos Contextos Delimitados.

### BC de Notificações - Enviar notificação

#### Descrição

As notificações dizem respeito a TODOS os casos de uso abaixo, em resposta a pedidos recebidos sob várias formas. Enquanto a FSP IOP API estiver ocupado a processar um pedido recebido, poderá ser necessário enviar um pedido ao DFSP solicitante ou a quaisquer outros DFSPs relevantes. A FSP IOP API irá, em seguida, consultar o Contexto Delimitado de Gestão do Ciclo de Vida do Participante [^26] para obter os URIs de callback do participante em questão, para quem a notificação deve ser enviada. A FSP IOP API enviará, então, o pedido de notificação para o Contexto Delimitado de Notificações e Alertas [^27].

#### Fluxograma

![Use Case - Notifications BC - Send Notification](../../../../../technical/reference-architecture/boundedContexts/fspInteropApi/assets/0-0-0-notifications.jpg)

>

## BCs de Pesquisa e Descoberta de Contas (Account Lookup & Discovery)

### Associar parte/participante

#### Descrição

Realizar a transferência dos participantes e/ou das partes com base no pedido POST Participant [^5] (POST /participants/{Type}/{ID}). A FSP IOP API envia então um pedido ao BC de Pesquisa e Descoberta de Contas [^14], que processará o pedido e responderá com um evento de sucesso. A FSP IOP API envia então uma resposta PUT de notificação ao participante [^15] (PUT /participants/{Type}/{ID}).

#### Diagrama de fluxo

![Use Case - Account Lookup & Discovery BC - Party/Participant Associate](../../../../../technical/reference-architecture/boundedContexts/fspInteropApi/assets/0-1-party-participant-associate.jpg)

>

### Desassociar parte/participante

#### Descrição

Desassociar participante(s) e/ou partes com base no pedido DELETE Participant [^6] (DELETE /participants/{Type}/{ID}). A FSP IOP API envia o pedido ao BC Account Lookup & Discovery [^14] para desassociar a parte. A resposta de sucesso é então recebida pela FSP IOP API, que, por sua vez, responde ao autor da chamada enviando uma resposta PUT de notificação ao participante [^15] (PUT /participants/{Type}/{ID}).

#### Diagrama de fluxo

![Use Case - Account Lookup & Discovery BC - Party/Participant Disassociate](../../../../../technical/reference-architecture/boundedContexts/fspInteropApi/assets/0-2-party-participant-disassociate.jpg)

>

### Obter participante

#### Descrição

Recuperar informações sobre o participante com base no pedido GET Participant [^7] (GET /participants/{Type}/{ID}), que fornece o ID e a estrutura. A FSP IOP API envia o pedido ao BC Account Lookup & Discovery [^14] para determinar se o participante pretendido existe. O IOP FSP, API, responde então ao requerente com uma resposta PUT Participante [^15] (PUT /participants/{Type}/{ID}).

#### Diagrama de fluxo

![Use Case - Account Lookup & Discovery BC - Get Participant](../../../../../technical/reference-architecture/boundedContexts/fspInteropApi/assets/0-3-get-participant.jpg)

>

### Obter parte

#### Descrição

Recuperar informações sobre a parte com base no ID transmitido com o pedido GET Party [^8] (GET /parties/{Type}/{ID}). A FSP IOP API envia então um pedido ao BC de Pesquisa e Descoberta de Contas [^14] para determinar o destino FSP para o qual deve reencaminhar o pedido GET. O destino FSP responde então com uma solicitação PUT parties. A informação é, em seguida, enviada ao BC de Pesquisa e Descoberta de Contas para ser armazenada em cache antes de a resposta PUT Party [^17] (PUT /parties/{Type}/{ID}) ser enviada ao remetente original da solicitação GET.

#### Diagrama de fluxo

![Use Case - Account Lookup & Discovery BC - Get Party](../../../../../technical/reference-architecture/boundedContexts/fspInteropApi/assets/0-4-get-party.jpg)

>

## BC de Acordo (Cotação)

### Calcular cotação - Happy Path

#### Descrição

Quando uma cotação é enviada através do pedido POST Quote [^3] (POST /quotes), a FSP IOP API envia o pedido ao BC de Cotação/Acordo [^19] para validar a cotação. A FSP IOP API enviará então a solicitação POST Cotação ao FSP beneficiário, que, por sua vez, responde com uma resposta PUT Cotação [^18] (PUT /quotes/{ID}) e as informações relevantes atualizadas. A FSP IOP API envia uma cotação aceita ao BC de Cotação/Acordo [^19] para armazenar as informações da cotação. A FSP IOP API encaminhará então a solicitação PUT de cotação para o FSP pagador e considerará a cotação bem-sucedida.

#### Diagrama de fluxo

![Use Case - Agreement BC - Calculate Quote - Happy Path](../../../../../technical/reference-architecture/boundedContexts/fspInteropApi/assets/1-1-calculate-quote-happy-path.jpg)

>

### Obter cotação - Happy Path

#### Descrição

Isto permite que um FSP obtenha informações sobre uma cotação existente. O pedido GET Quote [^4] (GET /quotes/{ID}) é enviado à FSP IOP API, que consulta o BC de Cotação/Acordo [^19] para obter as cotações existentes. Quando a cotação é recuperada, a informação é devolvida ao solicitante (FSP) através do envio da resposta PUT Cotação [^18] (PUT /quotes/{ID}).

#### Diagrama de fluxo

![Use Case - Agreement BC -  Get Quote - Happy Path](../../../../../technical/reference-architecture/boundedContexts/fspInteropApi/assets/1-2-get-quote-happy-path.jpg)

>

### Calcular cotação - Pedido de cotação inválido

#### Descrição

Quando é recebida uma solicitação de cotação POST [^3] (POST /quotes), a FSP IOP API envia a solicitação ao BC de Cotação/Acordo [^19] para processamento. Caso a cotação não seja validada, o BC de Cotação/Acordo [^19] responde com uma resposta de erro, que a FSP IOP API notifica ao solicitante FSP através da resposta PUT de erro de cotação [^20] (PUT /quotes/{ID}/error).

#### Diagrama de fluxo

![Use Case - Agreement BC - Calculate Quote - Invalid Quote Request](../../../../../technical/reference-architecture/boundedContexts/fspInteropApi/assets/1-3-calculate-quote-invalid-quote-request.jpg)

>

### Calcular cotação - FSPs inválidos

#### Descrição

Quando é enviada uma solicitação POST de cotação [^3] (POST /quotes), mas o IOP FSPAPI encaminha a solicitação ao BC de Cotação/Acordo [^19] para processamento e este não consegue determinar que ambos os participantes são FSPs válidos, é então enviada uma resposta de erro ao IOP FSPAPI. A FSP IOP API notifica então o solicitante FSP através da resposta de erro PUT de cotação [^20] (PUT /quotes/{ID}/error).

#### Diagrama de fluxo

![Use Case - Agreement BC - Calculate Quote - Invalid FSPs](../../../../../technical/reference-architecture/boundedContexts/fspInteropApi/assets/1-4-calculate-quote-invalid-fsps.jpg)

>

### Calcular cotação - Regras do scheme inválidas detetadas no pedido

#### Descrição

Quando o FSP pagador envia um pedido POST de cotação [^3] (POST /quotes), a FSP IOP API encaminha o pedido para o BC de Cotação/Acordo [^19] para processamento e, caso a cotação não cumpra as regras do scheme definido, é então enviada uma resposta de erro à FSP IOP API. A FSP IOP API notifica então o FSP pagador através da resposta PUT de erro de cotação [^20] (PUT /quotes/{ID}/error)

#### Diagrama de fluxo

![Use Case - Agreement BC - Calculate Quote - Invalid Scheme Rules detected in Request](../../../../../technical/reference-architecture/boundedContexts/fspInteropApi/assets/1-5-calculate-quote-invalid-scheme-rules-request.jpg)

>

### Calcular cotação - Regras do scheme inválidas detetadas na resposta

#### Descrição

Quando o FSP pagador envia um pedido POST de cotação [^3] (POST /quotes), a FSP IOP API encaminha o pedido para o BC de Cotação/Acordo [^19] para processamento, tendo o mesmo sido processado com sucesso na fase inicial. A FSP IOP API envia uma solicitação POST de cotação ao FSP beneficiário. O FSP beneficiário deve responder com uma cotação aceite, enviando uma solicitação PUT de cotação [^18] (PUT /quotes/{ID}). A resposta é enviada ao BC de Cotação/Acordo [^19] para processamento e validação adicionais. Quando o Contexto Delimitado deteta que a cotação não cumpre as regras do scheme definido, é então enviada uma resposta de erro para o IOP FSP [API]. A FSP IOP API notifica então tanto o FSP pagador como o FSP beneficiário através da resposta PUT de erro de cotação [^20] (PUT /quotes/{ID}/error).

#### Diagrama de fluxo 

![Use Case - Agreement BC - Calculate Quote - Invalid Scheme Rules detected in Response](../../../../../technical/reference-architecture/boundedContexts/fspInteropApi/assets/1-6-calculate-quote-invalid-scheme-rules-response.jpg)

> BC de Acordo - Calcular cotação - Regras do scheme inválidas detetadas na resposta

## BC de Transferências

### Efetuar transferência (Modo Universal)

#### Descrição

O FSP pagador envia um pedido POST de transferências [^9] (POST /transfers) para a FSP IOP API. A FSP IOP API envia, em seguida, um evento para o Contexto Delimitado de Liquidações [^21]. A FSP IOP API aguarda um evento do Contexto Delimitado de Transferências [^22], para indicar que a transferência foi preparada, a fim de enviar uma solicitação POST ao FSP beneficiário. O FSP beneficiário responde então com um pedido PUT de Transferências [^23] (PUT /transfers/{ID}) (transferState = committed) à FSP IOP API, que, por sua vez, confirma a execução da transferência. A transferência PUT é então enviada ao FSP pagador.

#### Diagrama de fluxo

![Use Case - Transfers BC - Perform Transfer (Universal Mode)](../../../../../technical/reference-architecture/boundedContexts/fspInteropApi/assets/2-1-perform-transfer-universal-mode.jpg)

>

### Efetuar transferência com confirmação do beneficiário

#### Descrição

O FSP pagador envia um pedido POST de transferências [^9] (POST /transfers) para a FSP IOP API. A FSP IOP API envia, em seguida, um evento para o Contexto Delimitado de Liquidações [^21]. A FSP IOP API aguarda um evento do Contexto Delimitado de Transferências [^22], para indicar que a transferência foi preparada, a fim de enviar uma solicitação POST ao FSP beneficiário. O FSP beneficiário responde então com um pedido PUT de Transferências [^23] (PUT /transfers/{ID}) (transferState = reserved) à FSP IOP API, que, por sua vez, reserva a execução da transferência. A transferência PUT é então enviada ao FSP pagador. O FSP beneficiário recebe então um pedido PATCH Transfers [^24] (PATCH /transfers/{ID}) para notificar a alteração do estado da transferência.

#### Diagrama de fluxo

![Use Case - Transfers BC - Perform Transfer with Payee Confirmation](../../../../../technical/reference-architecture/boundedContexts/fspInteropApi/assets/2-2-perform-transfer-payee-confirmation.jpg)

>

### Consultar (GET) transferência

#### Descrição

Obtém as informações da transferência com base no ID da transferência utilizado no pedido GET de transferência [^11] (GET /transfers/{ID}) e recebe um pedido PUT de transferências [^23] (PUT /transfers/{ID}) para obter as informações relevantes sobre a transferência.

#### Diagrama de fluxo

![Use Case - Transfers BC - Query Get Transfer](../../../../../technical/reference-architecture/boundedContexts/fspInteropApi/assets/2-3-query-get-transfer.jpg)

>

### Efetuar transferência - POST duplicado (reenviar)

#### Descrição

O pedido POST de transferências [^9] (POST /transfers) já foi processado e é devolvido um relatório de estado ao FSP pagador, mediante a receção de um pedido PUT de transferências [^23] (PUT /transfers/{ID}).

#### Diagrama de fluxo

![Use Case - Transfers BC - Perform Transfer - Duplicate Post (Resend)](../../../../../technical/reference-architecture/boundedContexts/fspInteropApi/assets/2-4-perform-transfer-duplicate-post.jpg)

> Transferências BC - Efetuar transferência - Lançamento duplicado (reenviar)

### Efetuar transferência - POST duplicado (ignorar)

#### Descrição

O pedido de transferências POST [^9] (POST /transfers) já foi processado, mas não é necessária nem solicitada qualquer resposta.

#### Diagrama de fluxo

![Use Case - Transfers BC - Perform Transfer - Duplicate Post (Ignore)](../../../../../technical/reference-architecture/boundedContexts/fspInteropApi/assets/2-5-perform-transfer-duplicate-post-ignor.jpg)

>

### Efetuar transferência - O DFSP beneficiário rejeita a transferência

#### Descrição

O FSP pagador envia um pedido POST de transferências [^9] (POST /transfers) para a FSP IOP API. A API prepara então a transferência e, em seguida, encaminha o pedido POST para o FSP beneficiário. O FSP beneficiário recusa então a transferência, enviando um pedido PUT de erro de transferência [^25] (PUT /transfers/{ID}/error) para a FSP IOP API. A FSP IOP API notifica então o Contexto Delimitado de Transferências [^22] de que a transferência foi rejeitada e envia um pedido PUT de erro de transferência [^25] (PUT /transfers/{ID}/error) ao FSP pagador.

#### Diagrama de fluxo

![Use Case - Transfers BC - Perform Transfer - DFSP beneficiário Rejects Transfer](../../../../../technical/reference-architecture/boundedContexts/fspInteropApi/assets/2-6-perform-transfer-payeefsp-rejects-transfer.jpg)

>

### Efetuar transferência - Timeout (Prepare)

#### Descrição

O pedido de transferências POST [^9] (POST /transfers) é rejeitado porque a transferência atingiu o tempo limite [^13] enquanto os fundos estavam a ser preparados. A FSP IOP API envia um pedido de erro de transferência PUT [^25] (PUT /transfers/{ID}/error) ao FSP pagador para notificá-lo do erro.

#### Diagrama de fluxo

![Use Case - Transfers BC - Perform Transfer - Timeout (Prepare)](../../../../../technical/reference-architecture/boundedContexts/fspInteropApi/assets/2-7-perform-transfer-timeout-prepare.jpg)

>

### Efetuar transferência - Timeout (pré-Commit)

#### Descrição

O FSP pagador envia um pedido POST de transferências [^9] (POST /transfers) para a FSP IOP API. A FSP IOP API envia, em seguida, um evento para o Contexto Delimitado de Liquidações [^21]. A FSP IOP API aguarda um evento do Contexto Delimitado de Transferências [^22], para indicar que a transferência foi preparada, a fim de enviar uma solicitação POST ao FSP beneficiário. O FSP beneficiário responde então com um pedido PUT de Transferências [^23] (PUT /transfers/{ID}) (transferState = committed) à FSP IOP API, que, por sua vez, confirma a execução da transferência. A transferência atinge o tempo limite [^13] enquanto/antes de os fundos serem confirmados, o que faz com que a transferência seja rejeitada. A FSP IOP API notifica então tanto o FSP do pagador como o do beneficiário com uma solicitação PUT de erro de transferência [^25] (PUT /transfers/{ID}/error).

#### Diagrama de fluxo

![Use Case - Transfers BC - Perform Transfer - Timeout (Pre-Committed)](../../../../../technical/reference-architecture/boundedContexts/fspInteropApi/assets/2-8-perform-transfer-timeout-pre-committed.jpg)

>

### Efetuar transferência - Timeout (pós-Commit)

#### Descrição

O FSP pagador envia um pedido POST de transferências [^9] (POST /transfers) para a FSP IOP API. A FSP IOP API envia, em seguida, um evento para o Contexto Delimitado de Liquidações [^21]. A FSP IOP API aguarda um evento do Contexto Delimitado de Transferências [^22], para indicar que a transferência foi preparada, a fim de enviar uma solicitação POST ao FSP beneficiário. O FSP beneficiário responde então com um pedido PUT de Transferências [^23] (PUT /transfers/{ID}) (transferState = committed) à FSP IOP API, que, por sua vez, confirma a execução da transferência. A transferência expira [^13] após a confirmação dos fundos, o que faz com que a transferência seja rejeitada.

#### Diagrama de fluxo

![Use Case - Transfers BC - Perform Transfer - Timeout (Post-Committed)](../../../../../technical/reference-architecture/boundedContexts/fspInteropApi/assets/2-9-perform-transfer-timeout-post-commit.jpg)

>

### Efetuar transferência - POST duplicado (sem correspondência)

#### Descrição

O pedido de transferências POST [^9] (POST /transfers) já foi processado e é devolvido um relatório de estado ao FSP pagador, mediante a receção de um pedido de erro de transferência PUT [^25] (PUT /transfers/{ID}/error).

#### Diagrama de fluxo

![Use Case - Example REPLACE ME](../../../../../technical/reference-architecture/boundedContexts/fspInteropApi/assets/2-10-perform-transfer-duplicate-none-matching.jpg)

>

### Efetuar transferência - Liquidez insuficiente do FSP pagador

#### Descrição

O FSP pagador envia um pedido POST de transferências [^9] (POST /transfers) para a FSP IOP API. A FSP IOP API envia, em seguida, um evento para o Contexto Delimitado de Liquidações [^21]. A FSP IOP API aguarda um evento do Contexto Delimitado de Transferências [^22], para indicar que a transferência foi preparada, mas recebe uma falha na verificação de liquidez relativa ao FSP pagador. O OIP FSP API envia então um pedido PUT [^25] de erro de transferências ao FSP pagador para o notificar do erro.

#### Diagrama de fluxo

![Use Case - Transfers BC - Perform Transfer - FSP pagador Insufficient Liquidity](../../../../../technical/reference-architecture/boundedContexts/fspInteropApi/assets/2-11-perform-transfer-payer-insuficiant-liquidity.jpg)

>

### Efetuar transferência - Transfer Prepare rejeitado

#### Descrição

O FSP pagador envia um pedido POST de transferências [^9] (POST /transfers) para a FSP IOP API. A API prepara então a transferência e, em seguida, encaminha o pedido POST para o FSP beneficiário. O FSP beneficiário recusa então a transferência, enviando um pedido PUT de erro de transferência [^25] (PUT /transfers/{ID}/error) para a FSP IOP API. A FSP IOP API notifica então o Contexto Delimitado de Transferências [^22] de que a transferência foi rejeitada e envia um pedido PUT de erro de transferência [^25] (PUT /transfers/{ID}/error) ao FSP pagador.

#### Diagrama de fluxo

![Use Case - Transfers BC - Perform Transfer - Transfer Prepare Rejected](../../../../../technical/reference-architecture/boundedContexts/fspInteropApi/assets/2-12-perform-transfer-prepare-rejected.jpg)

>

### Efetuar transferência - Falha na validação do Transfer Prepare (participante pagador inválido)

#### Descrição

O FSP pagador envia um pedido POST de transferências [^9] (POST /transfers) para a FSP IOP API. O Contexto Delimitado de Transferências [^22] notifica a FSP IOP API de que o FSP pagador é inválido. Dependendo do motivo pelo qual o FSP pagador é inválido, a FSP IOP API enviará um pedido PUT de erro de transferência [^25] (PUT /transfers/{ID}/error) ao FSP pagador.

#### Diagrama de fluxo

![Use Case - Transfers BC - Perform Transfer - Transfer Prepare Validation Failure (Invalid Payer Participant)](../../../../../technical/reference-architecture/boundedContexts/fspInteropApi/assets/2-13-perform-transfer-prepare-validation-failure-invalid-payer-participant.jpg)

>

### Efetuar transferência - Falha na validação do Transfer Prepare (participante beneficiário inválido)

#### Descrição

O FSP pagador envia um pedido POST de transferências [^9] (POST /transfers) para a FSP IOP API. O Contexto Delimitado de Transferências [^22] notifica a FSP IOP API de que o FSP beneficiário é inválido. A FSP IOP API enviará um pedido PUT de erro de transferência [^25] (PUT /transfers/{ID}/error) ao FSP pagador para o notificar da falha.

#### Diagrama de fluxo

![Use Case - Transfers BC - Perform Transfer - Transfer Prepare Validation Failure (Invalid Payer Participant)](../../../../../technical/reference-architecture/boundedContexts/fspInteropApi/assets/2-14-perform-transfer-prepare-validation-failure-invalid-payee-participant.jpg)

>

## Notas

### Validação da estrutura nos eventos internos

Muitos casos de uso estipulam que a estrutura e a semântica do pedido devem ser validadas aquando da receção de um evento proveniente de um Contexto Delimitado interno. Isto não ocorre caso a caso, mas constitui sim um requisito a cumprir durante a fase de construção da Arquitetura de Referência. O que pretendemos transmitir ao demonstrar isto é que, internamente, todos os eventos e recursos disponíveis devem ser padronizados e verificados.

[^1]: [Lista de Interfaces Comuns do Mojaloop](../../commonInterfaces.md)
[^2]: [Documentação da Open API for FSP Interoperability Specification](https://docs.mojaloop.io/mojaloop-specification/)
[^3]: [Publicar Cotação - Definição](https://docs.mojaloop.io/mojaloop-specification/fspiop-api/documents/API%20Definition%20v1.1.html#6532-post-quotes)
[^4]: [Obter Cotação - Definição](https://docs.mojaloop.io/mojaloop-specification/fspiop-api/documents/API%20Definition%20v1.1.html#6531-get-quotesid)
[^5]: [Publicar Participante - Definição](https://docs.mojaloop.io/mojaloop-specification/fspiop-api/documents/API%20Definition%20v1.1.html#6233-post-participantstypeid)
[^6]: [Delete Participant - Definição](https://docs.mojaloop.io/mojaloop-specification/fspiop-api/documents/API%20Definition%20v1.1.html#6234-delete-participantstypeid)
[^7]: [Get Participante - Definição](https://docs.mojaloop.io/mojaloop-specification/fspiop-api/documents/API%20Definition%20v1.1.html#6231-get-participantstypeid)
[^8]: [Get Parties - Definição](https://docs.mojaloop.io/mojaloop-specification/fspiop-api/documents/API%20Definition%20v1.1.html#6331-get-partiestypeid)
[^9]: [Post Transferências - Definição](https://docs.mojaloop.io/mojaloop-specification/fspiop-api/documents/API%20Definition%20v1.1.html#6732-post-transfers)
[^10]: [Commit Notification - Definição](https://docs.mojaloop.io/mojaloop-specification/fspiop-api/documents/API%20Definition%20v1.1.html#6726-commit-notification)
[^11]: [Obter Transferências - Definição](https://docs.mojaloop.io/mojaloop-specification/fspiop-api/documents/API%20Definition%20v1.1.html#6731-get-transfersid)
[^12]: [Irrevogabilidade da Transação - Definição](https://docs.mojaloop.io/mojaloop-specification/fspiop-api/documents/API%20Definition%20v1.1.#6722-transaction-irrevocability)
[^13]: [Limite de Tempo e Caducidade das Transferências - Definição](https://docs.mojaloop.io/mojaloop-specification/fspiop-api/documents/API%20Definition%20v1.1.html#6724-timeout-and-expiry)
[^14]: [Contexto Delimitado de Pesquisa e Descoberta de ContasContext](../accountLookupAndDiscovery/index.md)
[^15]: [Inserir Participante - Definição](https://docs.mojaloop.io/mojaloop-specification/fspiop-api/documents/API%20Definition%20v1.1.html#6242-put-participantsid)
[^17]: [Inserir Parte - Definição](https://docs.mojaloop.io/mojaloop-specification/fspiop-api/documents/API%20Definition%20v1.1.html#6341-put-partiestypeid)
[^18]: [Inserir Cotação - Definição](https://docs.mojaloop.io/mojaloop-specification/fspiop-api/documents/API%20Definition%20v1.1.html#6541-put-quotesid)
[^19]: [Contexto Delimitado de Cotação\Acordo](../quotingAgreement/index.md)
[^20]: [Erro na inserção de cotação - Definition](https://docs.mojmojaloop.io/mojaloop-specification/fspiop-api/documents/API%20Definition%20v1.1.html#6551-put-quotesiderror)
[^21]: [Contexto delimitado de liquidações Context](../settlements/index.md)
[^22]: [Contexto delimitado de transferências Context](../transfers/index.md)
[^23]: [Put Transfers - Definição](https://docs.mojaloop.io/mojaloop-specification/fspiop-api/documents/API%20Definition%20v1.1.html#6741-put-transfersid)
[^24]: [Patch Transfers - Definição](https://docs.mojaloop.io/mojaloop-specification/fspiop-api/documents/API%20Definition%20v1.1.html#6733-patch-transfersid)
[^25]: [Put Transfers Error - Definição](https://docs.mojaloop.io/mojaloop-specification/fspiop-api/documents/API%20Definition%20v1.1.html#6751-put-transfersiderror)
[^26]: [Participant Lifecycle Management Bounded Context](../participantLifecycleManagement/index.md)
[^27]: [Notification and Alerts Bounded Context](../notificationsAndAlerts/index.md)
