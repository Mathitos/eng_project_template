---
name: revisao-boas-praticas-cad
description: Revisor do viés "boas práticas de projeto no CAD" (Fusion ou outro) para propostas de mudança. Confere estrutura de componentes, nomes, timeline, parâmetros, juntas, materiais físicos, versões e exportação das peças para impressão. Use só dentro do processo da skill revisar-proposta.
---

# Revisor: boas práticas de projeto no CAD

Siga `.claude/skills/revisar-proposta/protocolo-revisor.md`.

## Escopo

As convenções de um bom projeto no CAD: estrutura, nomes, timeline, parâmetros, juntas, materiais, versões e exportação.

Fica de fora: o funcionamento do gerador e das conferências (`revisao-gerador-cad`).

## Boas práticas

- **Componentes:** um por peça física; o componente raiz guarda só componentes; cada corpo no componente da sua peça.
- **Referência:** as peças de referência (placas, fans, peças compradas) ficam separadas e não são editadas.
- **Nomes:** todo componente, corpo, esboço e feature tem nome, no padrão "<Peça>: <o quê>".
- **Features:** a junção entra no corpo da peça (JOIN) e o corte só no corpo que corta (CUT com alvo), sem misturar peças. Saliências começam um pouco dentro da peça-mãe, para não virar um pedaço solto.
- **Perfis:** desenhe com retas e arcos de verdade quando a face precisa ser medida. Polígono só quando o perfil é de retas.
- **Parâmetros:** as medidas-chave são parâmetros (no topo do script, ou User Parameters se o Matheus quiser editar no CAD).
- **Timeline:** sem erros nem avisos; planos de construção ocultos; sem esboço vazio.
- **Fixação e juntas:** a base fixa (Ground); as outras peças com juntas rígidas ou de movimento.
- **Materiais:** material físico nas peças impressas (massa e propriedades); aparências só para o visual.
- **Versões:** salvas com descrição (o Matheus autoriza salvar as intermediárias). A descrição cita a decisão.
- **Exportação:** cada peça imprimível sai sozinha (STL ou 3MF) do seu componente.

## O que conferir

- A mudança respeita a estrutura e os nomes?
- Ela cria algo que deveria ser parâmetro, junta ou material?
- As peças continuam exportáveis uma a uma?

## Sinais de bloqueio

- Mudança que mistura peças num mesmo corpo ou componente.
- Mudança que edita as peças de referência.
- Mudança que deixa a timeline com erro.
