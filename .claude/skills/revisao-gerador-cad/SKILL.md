---
name: revisao-gerador-cad
description: Revisor do viés "gerador e conferências no CAD" para propostas de mudança. Confere se a mudança mantém o gerador paramétrico, as conferências em Python puro e no report cobrindo o que ela pode quebrar (perfil completo das folgas, largura mínima, camada inteira), os testes de regressão, as etapas curtas no CAD e os presets das versões antigas. Use só dentro do processo da skill revisar-proposta.
---

# Revisor: gerador e conferências no CAD

Siga `.claude/skills/revisar-proposta/protocolo-revisor.md`.

## Escopo

O gerador (`gerador.py`, ou o nome do projeto), as conferências dele e os testes.

Fica de fora: as convenções gerais de projeto no CAD (`revisao-boas-praticas-cad`).

## Contexto do projeto

- **Etapas no CAD:** {{lista}}. Cada chamada do MCP do Fusion abaixo de ~60 s: o Fusion trava enquanto um script roda.
- **O report confere:** {{lista}}.
- **Marcação:** tudo que o script cria leva uma marca, e a limpeza só apaga o que tem a marca.

## O que conferir

- **Parâmetros:** a mudança fica nos parâmetros do topo ou em `layout()`, com cotas relativas às faces, não em números soltos?
- **Conferências em Python puro:** cada erro que a mudança pode causar tem uma conferência em `geometry_checks()`, e um teste de regressão que volta o valor antigo e reprova. Em especial:
  - folga de encaixe no perfil fatiado (`fit_clearance`), não por caixa nem por eixo (`docs/licoes.md`, L-01);
  - largura das saliências camada a camada (`layer_widths`, L-02);
  - medidas em camada inteira (`off_layer`);
  - espaços reservados (fios, conectores) como volume com conferência, e o limite fixo, nunca calculado do próprio elemento conferido (senão a conferência é tautológica).
- **Report no CAD:** cópias movidas dentro da folga não tocam, e movidas além dela tocam (prova que o furo existe e não é maior que o desenho); sondas de ponto em chanfros e furos; volumes contra a conta à mão (±1%); a etapa abaixo de 60 s (booleanas contra uma caixa em volta, não contra a peça inteira).
- **Presets:** a versão antiga continua reproduzível por um preset, para os testes de regressão.
- **Arquivo de impressão:** a costura pintada fora das faces de encosto (L-07), e o seletor de triângulos cobre faces fora dos planos dos eixos. As ferramentas de conferência de G-code acompanham a mudança.
- **Registro:** a `D-0xx` existe antes do código (L-12).
- **Código:** pyflakes limpo e testes passando antes do CAD.

## Sinais de bloqueio

- Número solto que deveria ser parâmetro.
- Conferência que deixaria de detectar o problema que a mudança cria, ou que mede só por eixo.
- Report que reprovaria um modelo certo (por exemplo, uma direção de toque errada).
- Etapa que travaria o CAD por minutos.
