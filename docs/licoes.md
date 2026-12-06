# Lições aprendidas

Erros que já custaram caro, cada um com a origem e o que impede que volte. **O autor lê esta lista antes de cada proposta e antes de implementar, e os revisores conferem a proposta contra ela** (`.claude/skills/revisar-proposta/protocolo-revisor.md`).
- Uma lição nova entra no mesmo dia do erro, com a guarda que a protege.
- Uma lição não se apaga: se deixar de valer, marque como obsoleta e diga por quê.
- As lições L-01 a L-14 vieram do projeto "case pi" (case de Raspberry Pi 5 em PLA, Bambu Lab A1, Fusion, 25/11 a 03/12/2026) e valem para qualquer peça impressa. Acrescente as do projeto a partir de L-15.

Inventário de peças e máquinas/configs (com a calibração medida das impressoras) **não ficam aqui**: ficam no Notion, em "Dados dos agentes".

| # | Lição | Origem | Guarda sugerida |
|---|---|---|---|
| L-01 | **Folga se mede no perfil inteiro, camada a camada, nunca só por eixo.** Os cantos de um perfil e os degraus das camadas (cada camada sai com o corte do meio da sua altura) chegam mais perto do furo que as medidas em y e em z. | case pi: um pino com "0,2 em y e em z" tinha 0,036 de folga fatiada. O mesmo erro aconteceu duas vezes. | `fit_clearance()` no `gerador.py`; teste de regressão com o perfil errado. |
| L-02 | **Toda saliência de encaixe tem pelo menos 2 perímetros (~0,8 com bico 0,4) nas duas direções do plano da camada; beiral de encaixe acima de ~0,5 cai.** | case pi: uma nervura de 0,8 × 0,7 saiu como um cordão redondo. A conferência mediu só a direção de 0,8. | `layer_widths()` e a conferência "at least 2 perimeters wide". |
| L-03 | **A posição vem de faces grandes e planas; o encaixe pequeno só guia e segura, com folga.** Restrição exata: um furo redondo e um oblongo, nunca pinos em excesso. | case pi: pinos com folga nos cantos de dentro, com a mesa, o muro e os ressaltos como encostos. | Skill FDM, "Encaixes e emendas". |
| L-04 | **Furo vertical encolhe; compense com o valor medido em corpo de prova, não com a regra genérica.** | case pi: o Ø2,2 desenhado saiu com ~2,0 (o G-code tinha 2,18), e o parafuso não entrou. | `ferramentas/corpo_de_prova_furos.py` e `medir_furo_gcode.py`; a calibração vai para o Notion. |
| L-05 | **Pergunte qual peça real ele tem antes de desenhar uma fixação.** | case pi: o projeto supunha parafuso autoatarraxante, e o dele era de máquina, de ponta reta. | Inventário no Notion; a proposta lista as peças reais usadas. |
| L-06 | **Fatie antes de aprovar uma mudança em face à vista, canal, fenda ou encaixe.** A regra de ponte não prevê o fatiador: tetos de fenda saem como filetes soltos, e ele escolhe sozinho a direção da ponte. | case pi: tetos de fenda de ~13 mm com filetes soltos; pontes de 86 mm no sentido do canal. | Um conferidor de G-code do projeto (no case pi, `pontes_gcode.py`); a direção da ponte fixada por objeto. |
| L-07 | **Costura (começo da volta) fora das faces de encosto.** O ressalto da costura (~0,05 a 0,1) afasta a peça do encosto. | case pi. | Costura pintada no 3MF, num chanfro ou numa parede escondida; conferida no G-code. |
| L-08 | **Teste antes de teorizar.** Quando a dúvida é se imprime ou se encaixa, o primeiro passo é um corpo de prova de 5 a 15 min, com as variantes gravadas, impresso como a peça final. | case pi: duas dúvidas resolvidas em minutos com a impressão ("achei melhor testar doq ficar teorizando muito"). | `CLAUDE.md`, "Fluxo de trabalho". |
| L-09 | **Antes de implementar, confira o ambiente:** o CAD aberto, o lock livre e a CLI do fatiador rodando. | case pi: horas de código antes de descobrir o Fusion fechado. | `python ferramentas/fmcp.py ping`. |
| L-10 | **A CLI do Bambu Studio só exporta e fatia se a pasta do `--outputdir` já existir;** sem ela, sai com código −13 (ou 127 pelo Git Bash), sem mensagem. | case pi. | Criar a pasta antes de chamar a CLI. |
| L-11 | **Edição por script confere que achou o texto exatamente uma vez;** nunca substituição silenciosa. | case pi: duas edições não aplicaram e ninguém viu. | `assert s.count(old) == 1` em todo script de edição. |
| L-12 | **A decisão (D-0xx) entra no registro antes do código.** | case pi: o código citava decisões sem entrada no registro. | `CLAUDE.md`, "Antes de implementar". |
| L-13 | **Ferramenta de workflow (vários agentes orquestrados) só com pedido explícito do Matheus.** | case pi. | Instruções do sistema. |
| L-14 | **Uma impressão real responde mais que uma regra:** registre o resultado com as palavras de quem testou e transforme em número medido. | case pi: o deslize com 0,2 ("mt boa") e o furo sextavado de 2,5 ("foi o melhor"). | Calibração no Notion; `docs/estado.md`. |
