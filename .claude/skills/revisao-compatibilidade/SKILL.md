---
name: revisao-compatibilidade
description: Revisor do viés "compatibilidade com as peças reais" para propostas de mudança. Confere se o modelo bate com as peças compradas e com o inventário do Matheus (placas, fans, parafusos, plugues, cola), se a folga cobre a variação real e se os usos previstos continuam possíveis. Use só dentro do processo da skill revisar-proposta.
---

# Revisor: compatibilidade com as peças reais

Siga `.claude/skills/revisar-proposta/protocolo-revisor.md`.

## Escopo

O modelo bater com as peças de verdade e com os usos que o Matheus pretende.

## Contexto do projeto

- **Inventário:** no Notion ("Dados dos agentes" > "Oficina: peças e insumos"). É o que ele tem e o que **não** tem.
- **Modelos de referência:** {{STEP oficial, desenho do fabricante; o que é medido e o que é estimado}}.
- **Usos previstos:** {{lista}}.

## O que conferir

- **Folgas:** cada folga é maior que a variação real da peça e do furo impresso? Use a calibração medida (Notion), não a regra genérica.
- **Peças estimadas:** a proposta depende de uma medida estimada? Peça a medida ou a folga de segurança.
- **Peças que ele não tem:** a proposta usa algo fora do inventário? Isso é pergunta para ele antes de aprovar (`docs/licoes.md`, L-05).
- **Usos:** algum uso previsto deixa de ser possível, ou passa a ser?
- **Espaços reservados:** emendas de fio, conectores, cabos e plugues que não estão no modelo precisam de um volume reservado e de uma conferência. Senão, uma peça nova pode ocupar o espaço.
- **Ordem das impressões:** uma peça grande que depende de duas escolhas (por exemplo, o furo-guia e o encaixe) só vai para a impressão depois das duas.

## Sinais de bloqueio

- Folga menor que a variação real.
- Perda de um uso que o Matheus pediu.
- Dependência de uma medida estimada sem margem e sem pedido de medir.
