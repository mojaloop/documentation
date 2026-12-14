---
i18n_source_sha: eff17e54b551fdd1e52d962d4be0d6d891d50a17
---

# SDK Scheme Adapter
Um scheme adapter é um serviço que faz a ligação entre um switch compatível com a API do Mojaloop e uma plataforma de backend de um DFSP que não implementa nativamente a API do Mojaloop.

A API entre o Scheme Adapter e o backend do DFSP é HTTP síncrono, enquanto a interface entre o Scheme Adapter e o switch é a API nativa do Mojaloop. Existe uma exceção a esta regra: as integrações em massa, que podem ser configuradas para serem síncronas ou assíncronas.

O SDK-Scheme-Adapter tem o suporte da Comunidade Mojaloop e é considerado uma referência quanto às melhores práticas para que um DFSP se ligue a uma API do Mojaloop. Normalmente, o SDK-Scheme-Adapter é utilizado diretamente na solução, onde é feito o seu deploy. A seguir, apresenta-se um resumo das diferentes formas como tal pode ser feito.

## Modelos de adoção do SDK
Dependendo das Regras do Scheme, existem quatro modos comuns através dos quais os DFSPs interagem com o hub Mojaloop central. Este resumo destaca o papel que o SDK-Scheme-Adapter desempenha em cada um desses modos, apresenta uma breve visão geral de cada um deles e destaca os benefícios para os DFSPs.

### 1. DFSP que utiliza uma solução de terceiros, por exemplo, o Payment Manager, que recorre ao SDK Scheme Adapter

Existem várias soluções de terceiros que oferecem suporte, ferramentas e integrações com sistemas de back-end que utilizam o SDK-Scheme-Adapter, com o objetivo de proporcionar suporte à integração síncrona (de acordo com as melhores práticas do Mojaloop) para estabelecer ligação à API do Mojaloop.

O Payment Manager, uma ferramenta de código aberto*, é um exemplo disso. O Payment Manager oferece vantagens adicionais; pode encontrar mais informações [aqui](https://rtplex.io/). Os deployments do Payment Manager podem ser do tipo SaaS ou auto-hospedados.

![SDK-Scheme-Adapter Mode 1](../../../../technical/technical/sdk-scheme-adapter/assets/SDKSchemeAdapterMode1.svg)

- O SDK Scheme Adapter é utilizado diretamente na implementação da integração personalizada.
- Uma vez que o SDK-Scheme-Adapter é mantido pela comunidade, esta ferramenta proporciona um percurso de atualização para a utilização das novas versões da API do Mojaloop.
- Solução padronizada para um processo de onboarding rápido
- Core Connector desenvolvido em colaboração com integradores de sistemas ou fornecedores de software bancário
- A experiência do utilizador (UX) do Payment Manager inclui funcionalidades de apoio às operações comerciais e ao onboarding e à automatização da integração e manutenção das medidas de segurança

:::tip Componentes de código aberto
Todos estes estão abrangidos pela Licença Apache v2.0. Esta foi especificamente escolhida, uma vez que não violaria as políticas de muitas organizações. A Licença Apache v2.0 não impõe restrições de «copy-left», pelo que os adotantes podem personalizar elementos, tais como core connectors, sem terem de partilhar esses detalhes privados com a comunidade.  
:::


### 2. DFSP que utiliza o seu próprio Core Connector com o SDK Scheme Adapter

Neste caso, o DFSP opta por desenvolver um Core Connector personalizado entre o seu back-end e o SDK Scheme Adapter do Mojaloop. Podem utilizar as diretrizes de código aberto para desenvolver o Core Connector.

![SDK-Scheme-Adapter Mode 2](../../../../technical/technical/sdk-scheme-adapter/assets/SDKSchemeAdapterMode2.svg)

- O SDK Scheme Adapter é utilizado diretamente na implementação da integração personalizada.
- Uma vez que o SDK-Scheme-Adapter é mantido pela comunidade, esta ferramenta proporciona um percurso de atualização para a utilização das novas versões da API do Mojaloop.
- Desenvolvido de acordo com as diretrizes do Core Connector de código aberto
- Mojaloop Apoio à comunidade
- Gerido pelo Departamento de Operações Técnicas da DFSP

### 3. Solução de ligação ao Mojaloop desenvolvida pelo próprio DFSP

Não é utilizada nenhuma ligação padrão e o DFSP opta por estabelecer a sua própria ligação ao hub Mojaloop.

![SDK-Scheme-Adapter Mode 3](../../../../technical/technical/sdk-scheme-adapter/assets/SDKSchemeAdapterMode3.svg)

- Desenvolvido com base em documentação de projeto de código aberto
- Mojaloop Apoio à comunidade
- Gerido por DFSP Tech Ops
- O SDK Scheme Adapter é possivelmente utilizado como referência
- Esta implementação interage diretamente com as APIs assíncronas do Mojaloop




