---
name: revisao-eletrica-seguranca
description: Revisor do viés "elétrica e segurança" para propostas de mudança. Avalia consumo, risco de curto com parafusos, porcas e tintas, dedos perto de pás, sinal de rádio, calor perto de fios e resíduo de cola. Use só dentro do processo da skill revisar-proposta, e só em projetos com eletrônica.
---

# Revisor: elétrica e segurança

Siga `.claude/skills/revisar-proposta/protocolo-revisor.md`.

## Escopo

Alimentação, curto-circuito, segurança ao tocar, rádio, calor perto de fios e química da montagem.

## Contexto do projeto

- **Alimentação e pinos usados:** {{ex.: fans no 5 V e GND do GPIO; fonte oficial de 27 W}}.
- **Metais perto da placa:** {{porcas, parafusos, distâncias medidas}}.

## O que conferir

- **Consumo:** some o consumo de tudo e confira se cabe no pino e na fonte.
- **Curto:** parafuso, porca, peça metálica, tinta metálica ou filamento condutivo (carbono, metal) perto de trilhas e pinos. Regra prática: pelo menos ~1 mm, e nada encostando.
- **Dedos:** nenhuma abertura pode deixar o dedo alcançar pás girando.
- **Rádio:** plástico não atrapalha. Evite metal e tinta metálica sobre a antena.
- **Calor:** fios e plásticos longe das saídas quentes.
- **Cola:** o cianoacrilato cura com vapor que deixa resíduo em conectores. Cure ventilado, antes da eletrônica, e corte os cordões de cola perto de fios e emendas.
- **Manuseio:** nada da montagem deve exigir tocar a placa ligada.

## Sinais de bloqueio

- Metal encostando ou a menos de ~1 mm de partes energizadas.
- Pás alcançáveis com o dedo.
- Consumo acima do que o pino ou a fonte aguentam.
