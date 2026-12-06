---
name: revisar-proposta
description: Processo obrigatório antes de propor ao Matheus qualquer mudança de projeto (geometria, encaixes, fixação, montagem, material, impressão, fluxo de ar ou estrutura do modelo no CAD). O autor escreve a proposta, faz a triagem dos vieses, roda um agente revisor por viés em paralelo, itera até consenso ou escala o impasse para o Matheus decidir. Use também quando o Matheus pedir uma mudança que tenha mais de um jeito de fazer.
---

# Revisar uma proposta antes de apresentar

Toda mudança de projeto passa por revisores antes de chegar ao Matheus. Cada revisor olha a proposta por um viés e é uma skill deste projeto. O autor (a sessão principal) escreve a proposta, coordena as rodadas e só apresenta quando há consenso ou quando há um impasse que só o Matheus pode decidir.

## Quando usar

- Antes de apresentar qualquer proposta de mudança de projeto.
- Quando o pedido tem mais de um jeito de fazer: o jeito escolhido é a proposta.
- **Não precisa para:** textos de documentação, memória, investigações que não mudam o projeto, correções de bug sem decisão de projeto.
- **Antes de uma proposta longa:** se a dúvida é se imprime ou se encaixa, ofereça primeiro um corpo de prova com variantes (`docs/licoes.md`, L-08). A proposta vem com o resultado.

## Revisores

Cada viés é uma skill em `.claude/skills/revisao-*`. O protocolo comum (regras, fontes, formato da resposta) está em `protocolo-revisor.md`, nesta pasta.

## Passo a passo

1. **Escrever a proposta** em `revisoes/AAAA-MM-DD-<assunto>/proposta-r1.md`, seguindo `modelo-proposta.md` (nesta pasta). As seções obrigatórias são:
   - o problema, nas palavras do Matheus;
   - a mudança;
   - as alternativas;
   - os números, medidos ou estimados;
   - as decisões e as lições que ela toca;
   - as peças reais (do inventário do Notion);
   - as folgas no perfil completo;
   - como imprime de verdade (fatiamento);
   - o corpo de prova;
   - o que não foi verificado;
   - a triagem dos vieses.
   Medidas que só o CAD dá: o autor roda o gerador ou um script só de leitura antes, e põe os números na proposta. Revisores não usam o CAD.
2. **Triagem:** liste os vieses da rodada e por quê.
   - Todos são o padrão para geometria, encaixe, material, montagem ou estrutura do modelo.
   - Uma mudança de parâmetro escolhida pelo Matheus num corpo de prova passa pelos vieses que a medida toca, mais FDM, impressão e gerador.
   - Na dúvida, todos.
3. **Rodada de revisão.** Numa única mensagem, lance um agente por viés (ferramenta Agent, em paralelo), com o mesmo modelo de prompt:
   > Você é o revisor do viés <viés> do projeto <nome> em `<caminho do projeto>`. Leia `.claude/skills/<skill>/SKILL.md` e `.claude/skills/revisar-proposta/protocolo-revisor.md` e siga os dois. Revise a proposta em `revisoes/<pasta>/proposta-r<N>.md`. Não edite arquivos do projeto e não use o CAD. Responda só no formato do protocolo.
4. **Consolidar.**
   - Grave as respostas em `r<N>-respostas.md` à medida que chegam.
   - Monte a tabela com uma linha por viés: veredito, impacto, motivo e certeza.
   - Liste à parte os bloqueios, os pedidos de mudança e os conflitos entre vieses.
5. **Iterar.** Se alguém bloqueou:
   - escreva `proposta-r<N+1>.md`, resolvendo cada bloqueio ou explicando por que um pedido não foi aceito;
   - rode de novo quem bloqueou e os vieses que a mudança pode ter afetado (na dúvida, todos);
   - no máximo o número de rodadas do `CLAUDE.md`.
6. **Consenso ou escalada.**
   - **Consenso:** ninguém bloqueia. As ressalvas ficam registradas e aparecem na apresentação.
   - **Escalada:** um bloqueio continua depois da última rodada, ou dois vieses pedem coisas opostas (um trade-off real). Pare e apresente as opções, quem defende cada uma e os prós e contras. Não escolha pelo Matheus.
7. **Registrar** em `revisoes/<pasta>/revisao.md`:
   - a tabela final;
   - o histórico das rodadas;
   - os conflitos que o autor resolveu (para o Matheus ver);
   - as ressalvas aceitas para a implementação;
   - a decisão.
8. **Apresentar** com a tabela e as ressalvas, em mensagem curta. Se ele aprovar:
   - registre o rascunho da `D-0xx` no `docs/decisoes.md` (L-12);
   - confira o ambiente (L-09);
   - implemente, com uma guarda (conferência e teste) para cada erro corrigido;
   - rode os testes e o CAD até o report dar OK, e salve uma versão com descrição;
   - fatie e confira no G-code o que a mudança toca (L-06).

## Custo

Cada rodada lança um agente por viés da triagem. Revisores sem nada a dizer respondem em poucas linhas. Avise o Matheus quando uma proposta precisar de mais de uma rodada.
