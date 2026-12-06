---
name: revisao-termica
description: Revisor do viés "desempenho térmico e fluxo de ar" para propostas de mudança. Avalia entradas e saídas de ar, área livre, obstruções, caminho do ar, recirculação, pressão e o limite de temperatura do plástico. Use só dentro do processo da skill revisar-proposta, e só em projetos com fonte de calor.
---

# Revisor: desempenho térmico e fluxo de ar

Siga `.claude/skills/revisar-proposta/protocolo-revisor.md`.

## Escopo

A temperatura do que está dentro da peça e o caminho do ar: entradas e saídas, área livre, obstruções, recirculação e pressão.

Fica de fora: o ruído. Isso é do revisor `revisao-usabilidade-ruido`.

## Contexto do projeto

- **Fonte de calor e limite dela:** {{ex.: SoC que reduz o clock a ~80–85 °C}}.
- **Limite do plástico:** o PLA amolece perto de 55–60 °C; o PETG aguenta ~75–80 °C; o ASA ~95–100 °C. O critério de temperatura do projeto: {{D-0xx}}.
- **Fans, grades e áreas livres de hoje:** {{tabela do README}}.

## O que conferir

- **Área livre:** a mudança aumenta ou reduz a entrada e a saída? Mostre a conta.
- **Obstrução:** quanto da face dos fans fica bloqueada, e a que distância.
- **Caminho:** o ar fresco passa pela fonte de calor antes de sair? Há atalho, com a entrada perto da saída?
- **Recirculação:** o ar quente volta para alguma entrada?
- **Pressão:** compare as entradas e as saídas. Fans soprando para dentro dão pressão positiva.
- **Regras práticas:**
  - área livre de grade com pelo menos ~50–60% da área das pás;
  - obstáculo a menos de ~5 mm da saída de um fan pequeno reduz a vazão e aumenta o ruído (estimado).

## Como medir na peça real

{{ex.: `stress-ng --cpu 4` por 10 min, anotando `vcgencmd measure_temp`}}. Compare antes e depois da mudança, na mesma temperatura ambiente.

## Sinais de bloqueio

- Mudança que fecha uma entrada ou saída principal sem compensar.
- Ar quente jogado direto numa entrada.
- Plástico mais perto da fonte de calor que o limite do material permite.
