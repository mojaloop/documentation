---
i18n_source_sha: d4aa81c5d30e3863a304694786f1951c2ac5d986
---

# Sequência de atualização dos repositórios do Mojaloop

Este documento fornece orientações sobre a ordem em que os repositórios NodeJS do Mojaloop devem ser atualizados aquando do lançamento de novas funcionalidades e/ou da manutenção do Mojaloop. Isto é importante para garantir que cada um dos serviços que fazem parte de uma release do Mojaloop utiliza a dependência correta dos repositórios do Mojaloop. Esta é a atualização relativa ao Mojaloop RC v17; à medida que o Mojaloop evolui, esta informação deverá ser atualizada com novos componentes (e eliminar os componentes que forem removidos).

## Índice

- [Sequência de atualização dos repositórios NodeJS](#sequencia-de-atualizacao-dos-repositorios-do-mojaloop)
  - [Índice](#indice)
  - [Categorias de repositórios](#categorias-de-repositorios)
  - [Processo de atualização](#processo-de-atualizacao)
  - [Requisitos de teste](#requisitos-de-teste)
  - [Sequência de repositórios do Mojaloop](#sequencia-de-repositorios-do-mojaloop)

## Categorias de repositórios

A seguir, apresentam-se as categorias dos repositórios NodeJS do Mojaloop:

1. **Bibliotecas dos Serviços Centrais**
   - `central-services-shared`
   - `central-services-error-handling`
   - `central-services-database`
   - `central-services-stream`
   - `central-services-metrics`
   - `central-services-error`
   - `central-services-logger`
   - `sdk-standard-components`

2. **Serviços Principais**
   - `account-lookup-service`
   - `quoting-service`
   - `central-ledger`
   - `central-settlement`
   - `central-bulk-transfers`
   - `transaction-requests-service`
   - `ml-api-adapter`

3. **Componentes do evento**
   - `central-event-processor`
   - `event-framework`
   - `event-stream-processor`
   - `elastic-apm-node`
   - `elastic-apm-node-opentracing`
   - `email-notifier`
   - `event-sidecar`

4. **Adaptadores, SDK e API**
   - `sdk-scheme-adapter`
   - `event-sdk`
   - `thirdparty-sdk`
   - `bulk-api-adapter`
   - `thirdparty-api-svc`
   - `als-consent-oracle`
   - `als-oracle-pathfinder`

5. **Testes**
   - `ml-testing-toolkit`
   - `ml-testing-toolkit-client-lib`
   - `ml-testing-toolkit-ui`
   - `ml-testing-toolkit-shared-lib`
   - `mojaloop-simulator`
   - `simulator`

6. **Outras bibliotecas**
   - `api-snippets`
   - `auth-service`
   - `ml-number`
   - `object-store-lib`
   - `inter-scheme-proxy-cache-lib`
   - `database-lib`

## Processo de atualização

1. **Identificar dependências**
   - Utilize o valor `npm audit` para identificar vulnerabilidades
   - Analisar `package.json` ficheiros para detetar dependências desatualizadas
   - Verifique se existem alterações que causam incompatibilidades nas atualizações de versão principal

2. **Criar plano de atualização**
   - Registe todos os repositórios que necessitam de atualizações
   - Identificar potenciais alterações que possam causar incompatibilidades
   - Planear a estratégia de testes para cada componente

3. **Executar atualizações**
   - Comece pelas bibliotecas principais
   - Atualize um repositório de cada vez
   - Execute testes após cada atualização
   - Registe quaisquer problemas ou soluções alternativas

4. **Testes de integração**
   - Testar os componentes atualizados em conjunto
   - Verificar a funcionalidade de ponta a ponta
   - Verifique se há impactos no desempenho (roadmap, após a v17)

## Requisitos de teste

Para cada repositório, siga as instruções de teste indicadas no ficheiro README e execute:

1. **Testes unitários**
   - Executar o conjunto de testes existente
   - Adicionar novos testes para as funcionalidades atualizadas
   - Verificar a cobertura dos testes

2. **Testes de integração**
   - Teste com serviços dependentes
   - Verifique a compatibilidade com a versãa API
   - Verifique o tratamento de eventos

3. **Testes de ponta a ponta**
   - Executar o conjunto de ferramentas de teste Mojaloop
   - Verificar os fluxos de transações
   - Testar cenários de erro


## Sequência de repositórios do Mojaloop

A tabela seguinte apresenta uma visão detalhada dos repositórios do Mojaloop e das respetivas dependências. Esta informação é fundamental para compreender a ordem correta das atualizações ao lidar com alterações nas dependências ou vulnerabilidades.

| Sequência | Repo | Dependências |
|---|---|---|
| 1 | api-snippets |  |
| 2 | ml-number |  |
| 3 | database-lib |  |
| 4 | central-services-logger |  |
| 5 | central-services-metrics |  |
| 6 | central-services-error-handling |  |
| 7 | ml-testing-toolkit-shared-lib |  |
| 8 | logging-bc-public-types-lib |  |
| 9 | platform-shared-lib-messaging-types-lib |  |
| 10 | elastic-apm-node |  |
| 11 | elastic-apm-node-opentracing |  |
| 12 | object-store-libp | central-services-logger |
| 13 | central-services-stream |  |
| 14 | central-services-health | central-services-error-handling, central-services-logger |
| 15 | event-sdk | central-services-stream, central-services-logger, central-services-stream |
| 16 | inter-scheme-proxy-cache-lib | central-services-logger, central-services-shared, inter-scheme-proxy-cache-lib, central-services-error-handling, central-services-logger, central-services-metrics, event-sdk |
| 17 | ml-schema-transformer-lib | central-services-error-handling, central-services-logger, central-services-shared, sdk-standard-components, ml-schema-transformer-lib |
| 18 | sdk-standard-components |  |
| 19 | central-services-shared |  |
| 20 | platform-shared-lib-nodejs-kafka-client-lib |  |
| 21 | logging-bc-client-lib |  |
| 22 | **account-lookup-service** | central-services-error-handling, central-services-health, central-services-logger, central-services-metrics, central-services-shared, central-services-stream, database-lib, event-sdk, inter-scheme-proxy-cache-lib, sdk-standard-components, sdk-standard-components, central-services-logger, central-services-shared, central-services-stream |
| 23 | **als-consent-oracle** | api-snippets, central-services-health, central-services-shared, sdk-standard-components, central-services-error-handling, central-services-logger, central-services-metrics, event-sdk |
| 24 | **als-oracle-pathfinder** | central-services-logger, central-services-shared |
| 25 | **auth-service** | api-snippets, central-services-health, central-services-shared, event-sdk, sdk-standard-components, central-services-error-handling, central-services-logger, central-services-metrics, event-sdk |
| 26 | **bulk-api-adapter** | central-services-error-handling, central-services-health, central-services-logger, central-services-metrics, central-services-shared, central-services-stream, event-sdk, object-store-lib |
| 27 | **central-event-processor** | central-services-error-handling, central-services-health, central-services-logger, central-services-metrics, central-services-shared, central-services-stream, event-sdk |
| 28 | **central-ledger** | central-services-error-handling, central-services-health, central-services-logger, central-services-metrics, central-services-shared, central-services-stream, database-lib, event-sdk, inter-scheme-proxy-cache-lib, ml-number, object-store-lib |
| 29 | **central-settlement** | central-ledger, central-services-database, central-services-error-handling, central-services-health, central-services-logger, central-services-shared, central-services-stream, event-sdk, ml-number |
| 30 | **email-notifier** | central-services-error-handling, central-services-health, central-services-logger, central-services-metrics, central-services-shared, central-services-stream, event-sdk |
| 31 | **event-sidecar** | central-services-logger, central-services-metrics, central-services-stream, event-sdk |
| 32 | **event-stream-processor** | central-services-health, central-services-logger, central-services-metrics, central-services-shared, central-services-stream, elastic-apm-node, elastic-apm-node-opentracing, event-sdk |
| 33 | **mojaloop-simulator** | central-services-logger |
| 34 | **ml-api-adapter** | central-services-error-handling, central-services-health, central-services-logger, central-services-metrics, central-services-shared, central-services-stream, event-sdk, sdk-standard-components, database-lib, inter-scheme-proxy-cache-lib |
| 35 | **ml-testing-toolkit** | central-services-logger, central-services-metrics, ml-schema-transformer-lib, ml-testing-toolkit-shared-lib, sdk-standard-components |
| 36 | **ml-testing-toolkit-client-lib** | central-services-logger, ml-testing-toolkit-shared-lib, sdk-standard-components |
| 37 | **ml-testing-toolkit-ui** | ml-testing-toolkit-shared-lib |
| 38 | **quoting-service** | central-services-error-handling, central-services-health, central-services-logger, central-services-metrics, central-services-shared, central-services-stream, event-sdk, inter-scheme-proxy-cache-lib, ml-number, sdk-standard-components |
| 39 | **simulator** (legacy, ALS oracle) | central-services-error-handling, central-services-logger, central-services-metrics, central-services-shared, event-sdk, sdk-standard-components |
| 40 | **sdk-scheme-adapter** | api-snippets, central-services-error-handling, central-services-logger, central-services-metrics, central-services-shared, event-sdk, sdk-standard-components |
| 41 | **thirdparty-api-svc** | api-snippets, central-services-shared, central-services-stream, central-services-error-handling, central-services-logger, central-services-metrics, event-sdk |
| 42 | **thirdparty-sdk** | api-snippets, central-services-error-handling, central-services-metrics, central-services-shared, sdk-scheme-adapter, sdk-standard-components |
| 43 | **transaction-requests-service** | central-services-error-handling, central-services-health, central-services-logger, central-services-metrics, central-services-shared, event-sdk, ml-testing-toolkit-shared-lib |

### Visualização da sequência de atualização

O diagrama seguinte ilustra a sequência de atualização recomendada para os repositórios do Mojaloop, tendo em conta as suas dependências e relações:

![Repository Update Sequence](../../../../technical/technical/deployment-guide/assets/diagrams/repositoryUpdate/repository-update-sequence.svg)

Este diagrama apresenta uma representação visual da sequência de atualização, mostrando:
1. O agrupamento lógico dos repositórios
2. As dependências entre os diferentes grupos
3. Casos especiais, como as dependências circulares
4. As possibilidades de atualização em paralelo
5. Os diferentes tipos de dependências a ter em conta 