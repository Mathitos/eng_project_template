---
name: revisao-boas-praticas-fdm
description: Revisor do viés "boas práticas de projeto para impressão FDM" para propostas de mudança no projeto. Confere a geometria contra regras de FDM (espessuras, balanços, pontes, furos, folgas, chanfros, detalhes pequenos, direção das camadas). Use só dentro do processo da skill revisar-proposta.
---

# Revisor: boas práticas de projeto para FDM

Siga `.claude/skills/revisar-proposta/protocolo-revisor.md`.

## Escopo

A geometria proposta contra as regras de projeto para FDM: espessuras, balanços, pontes, furos, folgas, chanfros, tamanho mínimo de detalhe e direção das camadas.

Fica de fora: o plano de impressão do projeto (orientação escolhida, tempo, material). Isso é do revisor `revisao-impressao`. Considere a orientação de impressão do README ao avaliar balanços e camadas.

## Regras práticas

Valem para bico de 0,4 mm e camada de 0,2 mm. Cite a regra ao usar.

- **Paredes:** em múltiplos da largura de extrusão (~0,45 mm): 0,9, 1,2, 1,6, 2,0, 2,4 mm. Nervuras nunca abaixo de 0,8 mm (2 perímetros).
- **Topo e fundo:** pelo menos 0,8 a 1,0 mm, ou 4 a 5 camadas.
- **Balanços:** até ~45° da vertical saem sem suporte. Balanço horizontal curto, de até 1 a 2 mm, costuma sair com pouca queda.
- **Pontes:** uma ponte larga (muitos filetes lado a lado) até ~10 a 15 mm sai bem; acima disso cede. Cuidado com dois casos que a regra não vê (case pi, 30/11; `docs/licoes.md`, L-06):
  - **teto de fenda numa parede que o perfil enche só com perímetros** (até ~2 × paredes × largura de linha: com 4 paredes de 0,42 por fora e 0,45 por dentro, ~3,5 mm): o teto sai como 3 ou 4 filetes soltos, que cedem e ondulam. Numa grade repetida em face visível, use 10 mm como limite (no case pi, tetos de ~7,2 mm saíram bem e de ~13 mm, mal). O melhor é a parede impressa deitada (fendas como furos) ou a fenda em pé (troca as pontes por ilhas: confira costura e retrações no G-code, e as nervuras trabalham entre camadas);
  - **a direção que o fatiador escolhe:** com a direção automática, o Bambu Studio pode fazer o teto de um canal comprido com filetes no sentido do canal (no case pi, 86 mm sem apoio sobre 1,6 de vão). Peça ao autor o fatiamento e a conferência do G-code, e lembre que um `bridge_angle` por objeto só serve a canais numa direção.
- **Furos verticais:** saem menores que o desenho, mais nos pequenos (no case pi, o Ø2,2 desenhado saiu com ~2,0; o G-code tinha 2,18). Compense no CAD com o valor medido num corpo de prova, que fica no Notion como calibração da máquina (veja "Encaixes e emendas").
- **Furos horizontais:** acima de ~5 mm, use formato de gota ou losango no topo. Fendas de 1 mm em parede vertical saem.
- **Furo-guia para parafuso que abre rosca:** use a calibração medida no Notion. Referência do case pi (PLA, Bambu A1): o M2,5 de ponta reta (de máquina) não entrou no redondo de 2,2 e entrou com força no de 2,5; o melhor foi o **sextavado de 2,5 entre faces**. Para autoatarraxante de plástico, use a tabela do fabricante ou ~75 a 80% de engajamento da rosca.
- **Insert de rosca de latão M2,5:** o furo segue o fabricante, em geral 3,2 a 3,6 mm.
- **Folgas por lado:** ~0,1 mm para encaixe justo, 0,2 a 0,3 mm para deslizar, 0,4 mm ou mais para encaixe folgado.
- **Pé de elefante:** a primeira camada espalha. Chanfre de 0,4 a 0,6 mm as arestas que tocam a mesa e participam de encaixe.
- **Arestas viradas para baixo:** use chanfro, não arredondamento, porque o arredondamento vira balanço.
- **Relevo e rebaixo:** pelo menos 0,4 mm de profundidade (2 camadas) para aparecer. Texto com traço de 0,5 mm ou mais.
- **Direção das camadas:** a resistência entre camadas é a mais fraca. Peças que flexionam ou levam carga (linguetas, bordas que deslizam, colunas) devem trabalhar no plano da camada.
- **Colunas de parafuso:** parede de 1,6 a 2,0 mm ou mais ao redor do furo. Colunas altas ganham nervuras de reforço.
- **Cantos internos vivos:** concentram tensão. Arredonde com raio de 0,5 mm ou mais onde não atrapalhar.

## Encaixes e emendas entre peças (pesquisa de 03/12/2026 e lições do case pi)

Regras para pinos, furos, rabos de andorinha, snap-fits e emendas coladas. Onde o projeto ou a calibração da máquina (Notion) já mediram algo, vale o número medido. As fontes estão no fim da seção.

- **A posição vem de faces grandes; o encaixe só guia e segura (L-03).**
  - Detalhes pequenos (nervura, lingueta, pino fino) saem arredondados, com medida imprevisível. Faces planas e largas saem certas.
  - Localize cada peça por encostos (a mesa, uma parede, um ressalto). Use pinos com folga só para guiar e segurar enquanto a cola cura.
- **Restrição exata, sem travar a peça:**
  - dois pinos bastam: um num furo redondo e outro num oblongo, que absorve a diferença de comprimento entre as peças;
  - quatro pinos em quatro furos, ou nervuras em dois lados, prendem a peça demais (sobrerrestrição) e brigam com os encostos [1][2].
- **Folga por lado** (ponto de partida; calibrar sempre):
  - encaixe prensado: 0 a 0,1. O PLA é quebradiço, então evite interferência grande;
  - deslizar: 0,15 a 0,3;
  - peça móvel: 0,3 a 0,4 [3][4][5];
  - confira se a fonte fala por lado ou no diâmetro: no diâmetro, a folga é o dobro;
  - no case pi, uma tampa deslizando com 0,2 por lado ficou "mt boa".
- **Meça a folga no perfil inteiro, camada a camada.**
  - A folga de um pino não é a diferença das medidas em y e em z. Os cantos do perfil e os degraus das camadas (cada camada sai com o corte do meio da sua altura) chegam mais perto do furo.
  - No case pi, "0,2 em y e em z" eram 0,076 no desenho e 0,036 fatiado, e o erro aconteceu duas vezes (L-01). Use `fit_clearance()` do gerador.
- **Toda saliência de encaixe tem pelo menos 2 perímetros (~0,8) nas duas direções do plano da camada.**
  - No case pi, uma nervura de 0,8 × 0,7 saiu como um cordão redondo, por causa do 0,7 (L-02).
  - Beiral de encaixe acima de ~0,5 cai.
- **Pino impresso deitado** (eixo horizontal):
  - o perfil precisa apoiar cada camada a 45°: losango, sextavado ou octógono, com os planos de cima e de baixo de pelo menos 0,8;
  - nunca um círculo com fundo plano largo (vira balanço) nem uma gota com fundo plano (os cantos ficam fora do círculo);
  - pino poligonal em furo redondo encosta só nos cantos e aceita mais variação que redondo em redondo [6];
  - chanfre a ponta e, se der, a raiz.
- **Pino e furo verticais saem mais precisos.** Prefira a orientação em que os dois saem verticais na mesa.
- **Furos verticais encolhem.**
  - Compense no CAD com o valor medido num corpo de prova. A compensação de furos do fatiador mexe em outras partes da peça [7][8].
  - Furo de precisão: imprimir menor e furar com broca.
- **Furos horizontais:** em gota (ponta a 45°) ou com teto plano. O círculo cai no topo [9].
- **Cavilha no lugar de pino impresso:**
  - um pedaço de filamento de 1,75 (ou um pino de aço) é exato, igual em todas as direções e não precisa ser impresso;
  - furos nas duas peças de ~2,0 a 2,1 para o filamento de 1,75 (calibrar);
  - a cavilha entra pelo menos 2 diâmetros em cada peça [2][10].
- **Parafuso que abre rosca no plástico:**
  - furo-guia para ~75 a 80% de engajamento da rosca, ou a tabela do fabricante; parafusos para plástico estressam menos a parede;
  - parede ao redor de pelo menos o diâmetro do parafuso [11];
  - no case pi, para o M2,5 de ponta reta, o sextavado de 2,5 entre faces foi o melhor. O parafuso corta só as 6 faces, e os cantos dão alívio. Gere um corpo de prova com `ferramentas/corpo_de_prova_furos.py`;
  - aguenta poucas trocas. Para muitas, use insert de latão, com o furo do fabricante feito com broca, não impresso [11].
- **Encaixe prensado tolerante:**
  - nervuras de esmagamento ("crush ribs"): 3 ou mais nervuras pequenas dentro do furo, que amassam na montagem. Uso único [12][13];
  - para montar e desmontar, aletas elásticas.
- **Rabo de andorinha ou encaixe deslizante:**
  - folga só nas faces que deslizam; ombros e raiz ficam no nominal;
  - ponta cega e chanfro de entrada; raiz grossa, com raio;
  - corpo de prova com 0,15, 0,25, 0,35 e 0,45 por lado [5][14].
- **Snap-fit:**
  - o braço fica no plano XY, nunca crescendo em z;
  - afina para a ponta, com raio na raiz de pelo menos 0,5 × a espessura, e largura de pelo menos 5 mm;
  - o PLA aguenta pouca deformação: o braço só deve dobrar na montagem [15][16].
- **Pé de elefante:** chanfro de 0,2 a 0,5 nas arestas da 1ª camada que encostam em outra peça [17]. Chanfro também na boca dos furos e na ponta dos pinos, para guiar e dar saída à cola.
- **Costura fora das faces de encosto:** o começo de cada volta deixa um ressalto de ~0,05 a 0,1. Pinte a costura num chanfro ou numa parede escondida (L-07).
- **Cola:**
  - cianoacrilato em gel para frestas pequenas e faces lisas: ele não enche fresta e perde força nela;
  - epóxi para frestas maiores e mais tempo de posicionamento;
  - deixe saída para a cola (chanfro ou canaleta em volta do pino) [2][10][18].
- **Sempre um corpo de prova com as variantes gravadas antes da peça grande.** Todas as fontes concordam que a folga certa depende da impressora, do material e da orientação.

Fontes (pesquisadas em 03/12/2026). Quase todas são guias e experiência de makers; poucas têm ensaio medido:
[1] [Hackaday: alternatives to pins and holes](https://hackaday.com/2023/04/29/alternatives-to-pins-and-holes-for-3d-printed-assemblies) ·
[2] [softsolder: improved alignment pin hole](https://softsolder.com/2013/11/12/improved-alignment-pin-hole-for-split-3d-prints) ·
[3] [UAL CCI: clearance and tolerance](https://wiki.cci.arts.ac.uk/books/digital-fabrication-lab/page/design-the-clearance-and-tolerance) ·
[4] [UMich: tolerances](https://deepblue.lib.umich.edu/data/downloads/8s45qb25h?locale=fr) ·
[5] [Position Is Everything: dovetail and tenon](https://www.positioniseverything.net/how-to-adapt-dovetail-and-mortise-and-tenon-joints-for-3d-printing/) ·
[6] [Make: press-fit parts](https://makezine.com/article/digital-fabrication/3d-printing-workshop/tips-3d-printing-press-fit-parts/) ·
[7] [nophead: horiholes e polyholes](https://hydraraptor.blogspot.com/2020/07/horiholes_36.html) ·
[8] [Bambu forum: hole size issues](https://forum.bambulab.com/t/hole-size-issues/100439) ·
[9] [All3DP: holes](https://all3dp.com/2/3d-printing-holes-screw-guide/) ·
[10] [DigiKey: split and join large prints](https://www.digikey.com/en/maker/blogs/2024/how-to-split-and-join-large-3d-prints) ·
[11] [Hubs: threaded fasteners](https://www.hubs.com/knowledge-base/how-assemble-3d-printed-parts-threaded-fasteners/) ·
[12] [Hackaday: crush ribs](https://hackaday.com/2020/10/15/adding-crush-ribs-to-3d-printed-parts-for-a-better-press-fit) ·
[13] [Protolabs: crush ribs](https://www.protolabs.com/resources/design-tips/adding-crush-ribs-to-molded-parts/) ·
[14] [Make: digital joinery](https://makezine.com/article/digital-fabrication/cad/how-to-digitally-design-joinery-for-better-assembly/) ·
[15] [Hubs: snap-fit](https://www.hubs.com/knowledge-base/how-design-snap-fit-joints-3d-printing/) ·
[16] [Fictiv: snap-fit](https://www.fictiv.com/articles/how-to-design-snap-fit-components) ·
[17] [All3DP: elephant's foot](https://all3dp.com/2/elephant-s-foot-3d-printing/) ·
[18] [Prusa: gluing and joining](https://blog.prusa3d.com/the-ultimate-guide-to-gluing-and-joining-3d-prints_44908/)

## O que conferir

- Cada feature nova ou alterada contra as regras acima, com a medida da proposta ou do `geometry_checks()` do gerador.
- Encaixes (tampas, canaletas, plugues, pinos e emendas): as folgas batem com as regras? Folga conferida no perfil inteiro, camada a camada, e não só por eixo; saliências com 2 perímetros nas duas direções; furos com a compensação medida (veja "Encaixes e emendas").
- Detalhes decorativos: aparecem com a camada de 0,2 mm?

## Sinais de bloqueio

- Nervura ou parede abaixo de 0,8 mm.
- Folga de encaixe deslizante abaixo de 0,15 mm por lado.
- Balanço impossível sem suporte numa área sem acesso para limpar.
- Furo horizontal grande sem forma de gota.
- Encaixe que trabalha separando camadas.
- Encaixe que depende de detalhe abaixo de 2 perímetros, ou com folga conferida só por eixo (L-01, L-02).
- Encaixe novo que vai para a peça grande sem corpo de prova com variantes.
