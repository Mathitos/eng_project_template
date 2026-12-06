# Registro de decisões

Cada decisão de projeto tem um código `D-0xx`. **Uma decisão não se edita:** quando ela muda, uma entrada nova a substitui e diz o que substitui. Antes de mudar um parâmetro ou uma parte do gerador, procure o código aqui (os comentários do gerador citam os códigos). O rascunho entra no começo da implementação (L-12), e os números finais entram no fim.

## Modelo de entrada

```
## D-0xx: <título curto> (substitui <D-0yy, parte>, se for o caso)

- **Contexto:** o pedido do Matheus, com as palavras dele e a data; o problema medido.
- **Decisão:** o que muda, com os parâmetros e os números.
- **Quem decidiu:** o Matheus ("<palavras>", data), ou eu na implementação (e por quê), para ele ver.
- **Revisão:** pasta em `revisoes/`, rodadas, bloqueios e consenso.
- **Alternativas descartadas:** cada uma com o motivo.
- **Números:** medidos no modelo (report), no G-code ou no corpo de prova; o que é estimado.
- **Guardas:**
  - conferências em `geometry_checks()` e no report;
  - testes em `tests/` (incluindo a regressão que volta o valor antigo);
  - lições em `docs/licoes.md`, se for o caso.
- **Sem conferência automática:** o que só a peça real responde, e por quê.
- **Modelo:** versão salva no CAD, com o report.
- **Pendente:** o que falta e de quem depende.
```

## D-000: {{exemplo: o pino em losango do `gerador.py`; apague quando o projeto tiver a primeira decisão}}
