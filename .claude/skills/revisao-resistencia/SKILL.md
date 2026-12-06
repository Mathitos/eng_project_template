---
name: revisao-resistencia
description: Revisor do viés "resistência e durabilidade" para propostas de mudança. Avalia partes finas sob carga, direção das camadas, encaixes que deslizam ou flexionam, colunas de parafuso, colagem, quedas e calor ao longo do tempo. Use só dentro do processo da skill revisar-proposta.
---

# Revisor: resistência e durabilidade

Siga `.claude/skills/revisar-proposta/protocolo-revisor.md`.

## Escopo

A peça aguentar o uso por anos: espessuras sob carga, camadas, encaixes, colunas, colagem, quedas, desgaste e calor.

## Contexto do projeto

- **Partes finas e pontos de carga de hoje:** {{README}}.
- **Material:** {{D-0xx}}. O PLA amolece perto de 55–60 °C; o PETG aguenta ~75–80 °C; o ASA ~95–100 °C.

## O que conferir

- **Partes finas:** paredes e nervuras finas em pontos de carga ou de manuseio.
- **Camadas:** a direção das camadas nas partes que levam carga. A camada separa fácil quando a força tenta descolar uma da outra. Pinos, linguetas e snap-fits trabalham no plano da camada.
- **Pinos e encaixes:** a seção e a flexão na raiz (mostre a conta, σ = F·L/W); o canto vivo da raiz concentra tensão (~2×); o material entre um furo e a borda da peça (pelo menos ~1,2, e 0,8 de face plana na face da mesa).
- **Colunas de parafuso:** parede ao redor do furo (pelo menos o diâmetro do parafuso, regra prática), altura, apoio e aperto.
- **Colagem:** a área colada em cada emenda (mostre a conta); o cianoacrilato perde força em fresta; teste de força depois da cura.
- **Desgaste:** encaixes deslizando, roscas abertas e fechadas.
- **Calor:** plástico perto da fonte de calor, apertos que cedem com o plástico morno.
- **Queda de ~1 m:** cantos, painéis altos, detalhes salientes.

## Sinais de bloqueio

- Parte que trinca ou deforma no uso normal, ou que quebra ao montar ou abrir.
- Material inadequado para a temperatura prevista, sem aviso.
- Encaixe forçado perto de uma borda solta (caminho de trinca).
