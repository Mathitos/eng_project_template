# Revisões

Uma pasta por proposta: `AAAA-MM-DD-<assunto>/`, com:
- `proposta-r1.md`, `proposta-r2.md`, ...: cada rodada parte da anterior e diz o que mudou (modelo em `.claude/skills/revisar-proposta/modelo-proposta.md`);
- `r1-respostas.md`, `r2-respostas.md`, ...: a resposta de cada revisor, no formato do protocolo;
- `revisao.md`: a tabela final (o último veredito de cada viés), o histórico das rodadas, os conflitos resolvidos e por quem, as ressalvas aceitas para a implementação, e a decisão (consenso, escalada, aprovada ou obsoleta);
- os anexos que provam números: report do CAD, G-code fatiado, posições, imagens.

Quando uma proposta fica obsoleta, o `revisao.md` diz isso no topo, com a data e o motivo, no mesmo dia em que o `docs/estado.md` muda.
