# {{NOME DO PROJETO}}

{{Uma frase: o que é a peça ou o produto, em que CAD é gerado, em que impressora sai.}}

> Template: troque o que está entre `{{ }}`, apague as seções que não servem e mantenha o resto. As regras abaixo vêm de erros reais do projeto "case pi" (25/11 a 03/12/2026); a lista está em `docs/licoes.md`.

## Learned rules
- Make project edits yourself and leave the developer only to review them, rather than handing manual steps back to them.

## Onde está cada coisa

| O quê | Onde |
|---|---|
| Pedidos do Matheus, com as palavras dele e o que está feito | `docs/estado.md` |
| Decisões de projeto (`D-0xx`) e a guarda de cada uma | `docs/decisoes.md` |
| Erros que já custaram caro e como não repetir | `docs/licoes.md` |
| Propostas, respostas dos revisores e revisão final | `revisoes/AAAA-MM-DD-<assunto>/` |
| Inventário de peças reais (parafusos, cola, filamentos, o que ele **não** tem) | **Notion**, "Dados dos agentes" > "Oficina: peças e insumos" |
| Máquinas e configs (impressora, perfil, calibração medida, softwares) | **Notion**, "Dados dos agentes" > "Oficina: máquinas e configs" |
| Gerador paramétrico (parâmetros, `layout()`, `geometry_checks()`) | `gerador.py` (renomeie) |
| Testes offline | `tests/` |
| Ferramentas (lock e cliente do Fusion, medir furo no G-code, corpo de prova de furos) | `ferramentas/` |

**O Notion é onde o Matheus centraliza peças e máquinas para todos os agentes.** Não copie essas informações no repositório. Leia antes de desenhar uma fixação ou escolher uma folga, e escreva seguindo as regras da página "Dados dos agentes" (Chave, Status_reg, Escrito por, prévia antes de lote).

## Fluxo de trabalho

- **`docs/estado.md` é a lista única dos pedidos**, por parte do projeto:
  - para cada pedido: as palavras dele, a data, se ele decidiu, o que está feito e o que é só proposta;
  - leia antes de agir e atualize a cada pedido ou decisão;
  - o que ficar obsoleto é marcado lá no mesmo dia.
- **Trabalhe por parte do projeto:** uma proposta cobre todos os pedidos pendentes daquela parte de uma vez.
- **Antes de pedir uma decisão, uma impressão ou uma medida**, confira o `docs/estado.md`. Nunca peça algo que outro pedido pendente pode tornar obsoleto.
- **Teste antes de teorizar** (L-08): quando a dúvida é se imprime ou se encaixa, o primeiro passo é oferecer um corpo de prova de 5 a 15 min, com as variantes gravadas, impresso como a peça final. A proposta longa vem depois, com o resultado.
- **Peças de teste**, só de geometria aprovada e que nenhum pedido pendente muda. Um corpo de prova de variantes para escolher uma medida conta como aprovado quando ele diz sim ao teste.
- **Peças reais primeiro** (L-05): pergunte qual parafuso, pino ou cola ele tem (ou leia no Notion) antes de desenhar uma fixação.
- **Um pedido nunca fica parado sem aviso.** Se parar, diga e registre no `docs/estado.md`.
- **Mensagens:**
  - cada uma se explica sozinha: explique os termos e cite o pedido com as palavras dele;
  - separe o que ele aprovou do que é proposta;
  - curta: o que mudou, a tabela quando houver proposta, uma pergunta. O detalhe fica nos documentos;
  - um resumo quando a rodada de revisão fechar, não uma mensagem por revisor.

## Revisão antes de propor

- **Toda mudança de projeto passa pela skill `revisar-proposta`** antes de chegar ao Matheus: geometria, encaixes, fixação, montagem, material, impressão, fluxo de ar e estrutura do modelo no CAD. Vale também quando o pedido tem mais de um jeito de fazer.
- **Triagem:** o autor escolhe os vieses e diz por quê.
  - Todos são o padrão para geometria, encaixe, material, montagem ou estrutura do modelo.
  - Uma mudança de parâmetro escolhida pelo Matheus num corpo de prova passa pelos vieses que a medida toca, sempre com FDM, impressão e gerador.
  - Na dúvida, todos.
- **Rodadas:** no máximo {{5}}. Bloqueio que continua, ou dois vieses pedindo coisas opostas, vai para o Matheus decidir, com as opções e os prós e contras.
- **Formato:** uma tabela com uma linha por viés: veredito, impacto (melhora, neutro, piora), motivo e certeza ("medido no modelo", "estimado" ou "só testando de verdade").
- **Vieses** (skills em `.claude/skills/`; apague os que não servem ao projeto): `revisao-impressao`, `revisao-boas-praticas-fdm`, `revisao-termica`, `revisao-usabilidade-ruido`, `revisao-montagem`, `revisao-resistencia`, `revisao-compatibilidade`, `revisao-eletrica-seguranca`, `revisao-estetica`, `revisao-gerador-cad`, `revisao-boas-praticas-cad`.

## Antes de implementar

- **Confira o ambiente antes de escrever código** (L-09):
  - `python ferramentas/fmcp.py ping` para ver se o Fusion está aberto, com o MCP;
  - `python ferramentas/fusion_lock.py status` para ver o lock;
  - a CLI do fatiador rodando.
  Se faltar algo, avise o Matheus antes, não depois de horas de código.
- **A decisão entra no registro antes do código** (L-12): o rascunho da `D-0xx` vai para o `docs/decisoes.md` no começo da implementação, e os números finais entram no fim.
- **Edição por script confere que achou o texto exatamente uma vez** (L-11), e para com erro se não achar.
- **Fusion compartilhado:** antes de usar, `fusion_lock.py acquire`. Se outro projeto tiver o lock, espere. Solte o lock ao fim de cada bloco de trabalho e faça pausas.

## Regressões e registro de decisões

- **`docs/decisoes.md`:** cada decisão tem um código (`D-0xx`), com contexto, decisão, quem decidiu, alternativas descartadas e a guarda que a protege. Uma decisão não se edita: uma entrada nova a substitui. Os comentários do gerador citam os códigos.
- **Todo erro corrigido ganha uma guarda:**
  - uma conferência em `geometry_checks()` (Python puro) ou no report do CAD (medida no modelo);
  - um teste em `tests/` que volta o valor antigo e confere que a guarda pega;
  - sem guarda, a entrada do registro diz "sem conferência automática" e por quê;
  - e uma lição em `docs/licoes.md`, se o erro pode se repetir em outra parte.
- **Antes de rodar no CAD:** `python -m unittest discover -s tests` tem que passar.
- **Depois de rodar no CAD:** o report tem que terminar em OK. Com falha, não salve a versão como pronta.
- **Fatie antes de aprovar** (L-06) qualquer mudança em face à vista, canal, fenda ou encaixe, e confira no G-code.

## Resposta final após várias iterações

Quando houver várias iterações desde a última mensagem do Matheus, a mensagem final é um compilado autossuficiente, nesta ordem:
1. O que foi feito
2. O que foi confirmado ou descoberto (com os dados concretos)
3. O que foi decidido e por quem (ele, você, ou decisão automática ainda sujeita a aprovação)
4. O que ficou pendente
5. Só então a pergunta ou decisão que você precisa dele, com contexto suficiente para responder sem ler as mensagens intermediárias
