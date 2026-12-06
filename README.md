# Template de projeto 3D (peças impressas com gerador paramétrico e revisão por agentes)

Um ponto de partida para projetos de peças impressas em 3D feitos com o Claude Code: um gerador paramétrico em Python (contas em Python puro, desenho no CAD pelo MCP), registro de pedidos e decisões, revisão da proposta por agentes de vieses diferentes, lições aprendidas e corpos de prova antes da peça grande.

Ele saiu do projeto "case pi" (um case retrô para Raspberry Pi 5, em PLA, na Bambu Lab A1, gerado no Autodesk Fusion), de 25/11 a 03/12/2026, com o que deu certo e o que deu errado lá (`docs/licoes.md`).

## Como começar um projeto novo

1. Copie esta pasta para `Desktop\dev\<projeto>` (ou crie um repositório a partir deste template no GitHub).
2. No `CLAUDE.md`, troque o que está entre `{{ }}` e apague as seções que não servem.
3. Em `.claude/skills/`:
   - apague os vieses de revisão que não servem (por exemplo, `revisao-termica` numa peça sem eletrônica);
   - preencha o "Contexto do projeto" de cada um que ficar.
4. Renomeie `gerador.py` e troque o exemplo (um pino num furo) pelos parâmetros do projeto. Mantenha o padrão: parâmetros no topo, `layout()` e `geometry_checks()` em Python puro, presets para versões antigas.
5. Confira que `python -m unittest discover -s tests` passa.
6. Confira no Notion ("Dados dos agentes") o inventário de peças e as máquinas/configs. Se a peça usa algo que não está lá, pergunte ao Matheus e registre.

## O que tem

| Caminho | O quê |
|---|---|
| `CLAUDE.md` | as regras do projeto para o Claude: fluxo de trabalho, revisão, antes de implementar, regressões, resposta final |
| `docs/estado.md` | a lista única dos pedidos, com as palavras do Matheus e o que está feito |
| `docs/decisoes.md` | o registro de decisões `D-0xx`, com o modelo de entrada |
| `docs/licoes.md` | as lições aprendidas (14 vindas do case pi), lidas antes de cada proposta |
| `docs/modelo-retrospectiva.md` | o roteiro da retrospectiva ao fim de uma sessão longa |
| `revisoes/` | uma pasta por proposta (veja o README de lá) |
| `.claude/skills/revisar-proposta/` | o processo de revisão, o protocolo dos revisores e o modelo de proposta |
| `.claude/skills/revisao-*/` | 11 vieses: impressão, boas práticas FDM (com a pesquisa de encaixes de 03/12/2026), térmica, usabilidade e ruído, montagem, resistência, compatibilidade, elétrica e segurança, estética, gerador no CAD e boas práticas no CAD |
| `gerador.py` | o esqueleto do gerador, com as conferências genéricas: folga no perfil fatiado (`fit_clearance`), largura das camadas (`layer_widths`), camada inteira (`off_layer`) |
| `tests/test_geometria.py` | os testes do esqueleto: o projeto atual passa, e as regressões voltam valores ruins e conferem que a guarda pega |
| `ferramentas/fusion_lock.py` | o lock do Fusion, compartilhado entre projetos (um script de cada vez) |
| `ferramentas/fmcp.py` | cliente do MCP do Fusion (`ping`, `script`, `list`, `call`) |
| `ferramentas/medir_furo_gcode.py` | mede no G-code o Ø com que o fatiador deixa um furo vertical |
| `ferramentas/corpo_de_prova_furos.py` | gera colunas com furos redondos ou sextavados, com o valor gravado, para escolher o furo com a peça real |

## O que fica fora do repositório

- **Inventário de peças, máquinas e configs (e a calibração medida):** no Notion, em "Dados dos agentes", onde o Matheus centraliza isso para todos os agentes.
- **Memória do Claude:** só preferências e rotas de trabalho, nunca dados que o Notion ou o repositório já guardam.

## Dependências

- Python 3.11 ou mais novo.
- `trimesh` e `manifold3d`, só para o `corpo_de_prova_furos.py`.
- Autodesk Fusion com o MCP local, se o CAD for o Fusion.
- Bambu Studio, se a impressora for Bambu: a CLI `--export-3mf` e `--slice` precisa da pasta de saída já criada (L-10).
