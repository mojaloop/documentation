---
i18n_source_sha: bcd3d0afcfed509dacbb7b7221dba1a342c882dd
---

# Triagem de erros do Mojaloop OSS

**Divulgação de IA** Este documento inclui conteúdo gerado com a assistência do Claude Opus 5.5. Todo o conteúdo foi revisto e validado pelo autor.

## Comunicar um erro / uma issue

Quando existe um erro ou um problema em geral, é registada uma issue como erro ou pedido de funcionalidade no repositório [project](https://github.com/mojaloop/project/issues/new/choose) e, nalguns casos, ligada a uma issue registada no repositório desse componente específico.

Existe um [modelo](https://github.com/mojaloop/project/issues/new?assignees=&labels=bug&template=bug_report.md&title=) de erro que pode ser utilizado e que incentiva a indicação de detalhes como versões, resultados esperados e outros detalhes, que ajudam na triagem e na reprodução do problema.

## Depois de um erro ser registado

1. Normalmente, o erro é inicialmente triado no canal público [#ml-oss-bug-triage](https://mojaloop.slack.com/messages/CMCVBHPUH) do Slack do Mojaloop
2. No caso de problemas de segurança e de outros problemas sensíveis, o erro é triado num canal privado com os contribuidores atuais, antes de a informação ser tornada pública no momento adequado. Os detalhes sobre os problemas de segurança são abordados em [Divulgação de vulnerabilidades de segurança](./cvd.md).
3. Durante a triagem de erros, a prioridade e a gravidade são atribuídas ao erro após consenso da maioria e consulta ao(s) notificador(es), utilizando o [processo de categorização](#categorizar-um-erro) abaixo
4. Com base na prioridade e na gravidade, o erro é assumido pela equipa nuclear ou por outros contribuidores, num esforço colaborativo.
5. Depois de assumido, a conversa e as atualizações decorrem na issue do GitHub e no canal do Slack.

## Categorizar um erro

A cada erro triado são atribuídas uma **gravidade** e uma **prioridade**. Trata-se de avaliações distintas:

- A **gravidade** descreve o impacto que o erro tem, ou teria, num scheme (o conjunto de regras do sistema de pagamentos) Mojaloop em produção.
- A **prioridade** descreve a urgência com que é necessária uma correção e, por conseguinte, o momento para o qual é agendada.

As duas estão habitualmente relacionadas, mas nem sempre. Por exemplo, a um erro de gravidade alta num componente do qual nenhum adotante fez ainda o deployment em produção pode ser atribuída uma prioridade mais baixa, ao passo que a um erro de gravidade baixa que impede um scheme de entrar em produção pode ser atribuída uma prioridade mais alta.

### Gravidade

A gravidade é avaliada colocando a pergunta: _se este erro ocorresse num scheme em produção, quais seriam as consequências?_

| Gravidade | Descrição | Exemplos |
| --- | --- | --- |
| **S1 - Crítica** | O scheme não consegue operar, ou a integridade financeira do scheme está comprometida. Não existe solução de contorno disponível. | Não é possível processar transferências; as posições, os saldos ou os valores de liquidação estão incorretos; há fundos duplicados ou perdidos; há dados perdidos ou corrompidos. |
| **S2 - Alta** | Uma função essencial está significativamente comprometida para alguns ou todos os participantes, ou existe um risco para a integridade financeira que só pode ser contido com intervenção manual. Pode existir uma solução de contorno, mas é impraticável de operar. | Um tipo de transferência ou um caso de uso falha para um subconjunto de participantes; as transações exigem reconciliação manual; degradação grave do desempenho sob carga normal. |
| **S3 - Média** | Uma função não essencial está comprometida, ou uma função essencial é afetada de forma limitada. Existe uma solução de contorno viável. | Uma função administrativa ou de relatórios devolve resultados incorretos; um caso-limite numa API é tratado incorretamente; as ferramentas operacionais não funcionam conforme documentado. |
| **S4 - Baixa** | O impacto operacional no scheme é reduzido ou nulo. | Problemas estéticos; mensagens de registo enganadoras; erros na documentação. |

### Prioridade

A prioridade é avaliada colocando a pergunta: _com que brevidade é necessário corrigir isto, e em que release?_

| Prioridade | Descrição | Alvo |
| --- | --- | --- |
| **P1 - Imediata** | É necessária uma correção o mais rapidamente possível. Pede-se aos contribuidores que deem prioridade a este trabalho em relação a outras atividades. | Release de hotfix da(s) versão(ões) afetada(s) ainda mantida(s). |
| **P2 - Alta** | É necessária uma correção em breve, mas que não justifica a interrupção de outro trabalho. | Próxima release de patch agendada. |
| **P3 - Média** | Deve ser planeada uma correção. | Agendada para uma próxima release minor. |
| **P4 - Baixa** | Uma correção é desejável quando a capacidade o permitir. | Backlog; pode ser adequado como «good first issue». |

Ao atribuir a prioridade, é tido em conta o seguinte:

- A gravidade do erro
- Se o erro afeta schemes atualmente em produção ou schemes que se preparam para entrar em produção
- O número de adotantes que provavelmente serão afetados
- Se está disponível uma solução de contorno e quão prático é operá-la
- Que versões lançadas são afetadas e se ainda são mantidas
- Se o erro tem implicações de segurança (consulte [Divulgação coordenada de vulnerabilidades](./cvd.md))

A gravidade e a prioridade são registadas na issue do GitHub e podem ser revistas à medida que mais informação fica disponível, por exemplo, depois de compreendida a causa raiz.

## Triagem

1. A discussão sobre o problema é aberta ao público no caso de erros / problemas normais
2. Com base nas discussões, a decisão final sobre a prioridade e a gravidade do problema é tomada pela equipa nuclear, em consulta com o(s) notificador(es).
3. A lista e o processo serão atualizados à medida que forem evoluindo.
4. Canal do Slack de triagem de erros do Mojaloop #[ml-oss-bug-triage](https://mojaloop.slack.com/archives/CMCVBHPUH)

## Notificações de defeitos

Os integradores de sistemas (SIs) e os adotantes que estejam ativamente a fazer o deployment do Mojaloop ou a operá-lo podem inscrever-se para serem notificados sobre os defeitos à medida que estes avançam pelas seguintes fases:

1. **Identificado** - foi registado um novo erro
2. **Triado** - foram atribuídas a gravidade e a prioridade
3. **Corrigido** - foi feito o merge de uma correção
4. **Lançado** - está disponível uma release que contém a correção

As notificações incluem, quando disponíveis, uma ligação para a issue do GitHub, um resumo do erro, a sua gravidade e prioridade, os componentes e as versões afetados, qualquer solução de contorno conhecida e a release que contém a correção.

### Inscrição

Para efetuar a inscrição, envie um e-mail para [bugs@mojaloop.io](mailto:bugs@mojaloop.io) com:

- O seu nome e a sua organização
- O(s) endereço(s) de e-mail para o(s) qual(ais) devem ser enviadas as notificações
- A sua função em relação ao Mojaloop (por exemplo, integrador de sistemas, operador do scheme ou DFSP (Digital Financial Services Provider))
- Opcionalmente, a(s) versão(ões) do Mojaloop e os componentes dos quais fez o deployment

Para deixar de receber notificações, ou para alterar os seus dados, envie um e-mail para [bugs@mojaloop.io](mailto:bugs@mojaloop.io).

### Problemas de segurança

Os erros com implicações de segurança são tratados no âmbito do processo de [Divulgação coordenada de vulnerabilidades](./cvd.md). Os detalhes destes erros não são incluídos nas notificações de defeitos até poderem ser divulgados publicamente ao abrigo desse processo.
