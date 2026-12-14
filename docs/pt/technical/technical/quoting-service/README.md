---
version: 1.1
i18n_source_sha: 82d89526e232f48b143414b63f43383e3e1a3a98
---

# Visão geral do Quoting Service
O **Serviço de Cotação** (**QS**) _(ver secção `5.1`), de acordo com a [Mojaloop  {{ $page.frontmatter.version }} Specification](/technical/api/), implementa a fase de cotação dos vários casos de uso.

_Nota: Para além das cotações individuais, o serviço de cotação também permite a emissão de cotações em massa._

## Diagrama de sequência

![](../../../../technical/technical/quoting-service/assets/diagrams/sequence/seq-quotes-1.0.0.svg)

## Cotações individuais

- [GET: recuperar uma cotação pelo identificador](qs-get-quotes.md)
- [POST: cotação](qs-post-quotes.md)

## Cotações em massa

- [GET: recuperar uma cotação em massa pelo identificador](qs-get-bulk-quotes.md)
- [POST: pedido de cotação em massa](qs-post-bulk-quotes.md)
