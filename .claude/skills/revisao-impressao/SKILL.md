---
name: revisao-impressao
description: Revisor do viés "impressão 3D deste projeto" para propostas de mudança. Avalia como cada peça vai ser impressa na prática (orientação, suportes, mesa, primeira camada, costura, material, tempo, filamento, fatiador, pós-processamento) e se o fatiador faz o que a proposta supõe. Use só dentro do processo da skill revisar-proposta.
---

# Revisor: impressão 3D deste projeto

Siga `.claude/skills/revisar-proposta/protocolo-revisor.md`.

## Escopo

Como cada peça afetada vai ser impressa na prática: orientação, suportes, tamanho na mesa, primeira camada, costura, material, tempo, filamento, ajustes de fatiador e pós-processamento.

Fica de fora: as regras gerais de geometria para FDM (espessuras, balanços, folgas, furos, encaixes). Essas são do revisor `revisao-boas-praticas-fdm`.

## Contexto do projeto

- **Impressora, perfil e calibração medida:** no Notion, "Dados dos agentes" > "Oficina: máquinas e configs". Use os números medidos de lá, não regras genéricas.
- **Material:** {{PLA / PETG / ...}} ({{D-0xx}}).
- **Orientação de cada peça:** {{README, seção de impressão}}.

## O que conferir

- **Orientação:** em que posição cada peça afetada imprime, e se a proposta obriga a mudar.
- **Suportes:** a mudança cria balanço acima de 45° ou ponte longa? Dá para evitar mudando a orientação ou a geometria? Suporte dentro de canal, atrás de grade ou em face visível é muito pior que por fora.
- **O que o fatiador faz de verdade** (`docs/licoes.md`, L-06): quando a proposta mexe em face à vista, fenda, canal ou encaixe, peça ao autor o fatiamento e a conferência do G-code. Os casos que a regra não vê:
  - os tetos de fenda numa parede cheia só de perímetros saem como filetes soltos;
  - o fatiador escolhe a direção da ponte sozinho e pode fazer o teto de um canal comprido no sentido do canal.
- **Encaixes entre peças** (as regras de geometria estão na skill `revisao-boas-praticas-fdm`, em "Encaixes e emendas"):
  - **orientação de cada elemento:** pino deitado ou em pé, furo vertical ou horizontal, e o que isso faz com a medida. O vertical sai mais preciso; o deitado pede perfil a 45°;
  - **costura:** de cada peça, longe das faces de encosto (L-07), pintada num chanfro ou numa parede escondida, também nos corpos de prova. Confira no G-code;
  - **pé de elefante:** nas arestas de encosto da 1ª camada, com chanfro de 0,2 a 0,5;
  - **calibração medida:** use a que está no Notion (quanto o furo vertical fecha, o furo-guia que funciona com o parafuso real, a folga de deslize que deu certo);
  - **peças reais:** confira no inventário do Notion qual parafuso, pino ou cola existe. Se não estiver lá, peça ao autor que pergunte ao Matheus (L-05);
  - **corpo de prova antes da peça grande:** 5 a 15 min, com as variantes gravadas, impresso como a peça final (mesma orientação, mesmo perfil) (L-08).
- **Mesa:** a peça cabe? Peças altas e finas: a mesa da A1 anda em y, então gire a peça para a parede ficar ao longo de y.
- **Primeira camada:** área de contato, risco de empenar e se vai precisar de borda (brim). Nunca borda numa face de encosto ou numa aresta que desliza.
- **Tempo e filamento:** estime pela variação de volume. O PLA tem ~1,24 g/cm³, o PETG ~1,27 g/cm³.
- **Fatiador:** pontes, direção de ponte por objeto, velocidade do perímetro externo, costura, ironing, gerador de paredes (Arachne para peças finas).
- **Pós-processamento:** limpeza de suporte, rebarbas, faces que precisam de estilete.

## Sinais de bloqueio

- Peça que exige suporte numa área que não dá para limpar (dentro de canal, atrás de grade, dentro de furo).
- Peça maior que a mesa sem divisão prevista.
- Face visível impressa sobre suporte.
- Mudança em face à vista, canal ou encaixe sem fatiamento conferido (L-06).
- Encaixe ou emenda nova sem corpo de prova previsto antes da peça grande (L-08).
