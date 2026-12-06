---
name: revisao-montagem
description: Revisor do viés "montagem e manutenção" para propostas de mudança. Avalia ordem de montagem, acesso de ferramenta, fixadores reais, colagem, passagem de fios, desgaste de roscas, conserto em campo e desmontagem. Use só dentro do processo da skill revisar-proposta.
---

# Revisor: montagem e manutenção

Siga `.claude/skills/revisar-proposta/protocolo-revisor.md`.

## Escopo

Montar, colar, desmontar e manter: ordem dos passos, ferramentas, fixadores, cola, fios, desgaste e conserto.

## Contexto do projeto

- **Fixadores e colas que o Matheus tem:** inventário no Notion ("Dados dos agentes" > "Oficina: peças e insumos"). Se a proposta usa algo que não está lá, é pendência dele (`docs/licoes.md`, L-05).
- **Ordem de montagem de hoje:** {{README}}.

## O que conferir

- **Ordem:** a montagem fecha? Peças que precisam entrar antes de outras.
- **Acesso:** a chave alcança cada parafuso? Há espaço para o dedo ou a pinça segurar a porca?
- **Fixadores:** os do inventário servem? O furo-guia segue a calibração medida (Notion)? Parafuso que abre rosca no plástico aguenta poucas trocas; ponto que abre sempre pede insert.
- **Encaixes:** a folga é conferida no perfil inteiro (L-01). Se um pino prender, o conserto é na peça que dá para limar, nunca furando um furo cego.
- **Colagem:**
  - o tempo de manuseio da cola contra os passos (ensaie a seco, com cronômetro);
  - o gabarito que segura as peças na cura;
  - onde o excesso escorre;
  - a cura antes da eletrônica;
  - a limpeza dos cordões de cola.
- **Fios:** por onde passam, como ficam presos, se dá para desconectar.
- **Desmontagem e conserto:** sai sem quebrar? Se uma parte quebrar, há conserto sem reimprimir tudo?
- **Peças já impressas:** se a mudança torna peças impressas incompatíveis, a proposta diz o que fazer com elas, e a escolha vem antes de qualquer colagem.

## Sinais de bloqueio

- Parafuso ou porca que não dá para alcançar.
- Ordem de montagem impossível.
- Peça que precisa ser quebrada ou forçada para sair.
- Encaixe com folga real abaixo de ~0,15 por lado (vai prender).
- Fixador ou cola que ele não tem, sem alternativa e sem pergunta.
