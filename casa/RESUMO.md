# Casa em U: resumo do projeto

Estado em 13/12/2026. Serve para retomar o trabalho em uma conversa nova.

## Onde estão as coisas

- **Editor de planta (planta oficial):** https://claude.ai/artifact/6gSejzAwKBMKjx3wLCL6Fz
  - A planta fica salva no banco do artifact, no documento `plans/main`. Ela é lida com `db_get`.
  - O código está em `casa/editor/index.html`.
- **Estudos anteriores (imagens):** `casa/estudo-01` a `estudo-08`.
- **Esboços originais:** `casa/esboco-01-original.jpg` e `casa/esboco-02-formato-U.jpg`.

## Decisões tomadas

- **Terreno:** Goiânia, ainda não comprado. Estudo atual com 20 × 64 m. A rua fica na frente (embaixo na planta). A esquerda é o oeste (sol da tarde) e o fundo é o norte.
- **Recuo frontal:** 5 m, como premissa. A regra para garagem coberta no recuo ainda não foi confirmada na prefeitura (LC 349/2022 e Código de Obras LC 364/2023).
- **Casa:** térrea, em U, "ampla". A área coberta atual é de ~435 m² (antes eram 390 m²; o dono aceitou 375 a 390 m² até o estudo 07).
- **Frente:** hall de 4,80 × 5,00 m e biblioteca à direita, de frente para o jardim de inverno.
- **Centro:** sala de TV, depois a sala de estar e jantar de 6 × 13 m, aberta para a piscina.
- **Quartos:** dois à esquerda (3 e 4) e dois à direita (2 e master). A master fica no fundo à direita: quarto de 4 × 4,5 m, mais banho e closet.
- **Cozinha:** no fundo à esquerda, ao lado da churrasqueira. Área de serviço, despensa e lavabo ficam à esquerda.
- **Reentrância verde:** no meio do lado direito, ligada ao jardim de inverno.
- **Alas do U:**
  - Esquerda: churrasqueira e oficina, com o escritório de 18 a 20 m² no 2º pavimento.
  - Direita: quarto de hóspede, banho de hóspede e banho da piscina.
- **Piscina:** área infantil junto ao deck, depois a raia de 25 m. Jardim no fundo do terreno.
- **Garagem:** 3 carros, no recuo, à direita.

## Pontos em aberto

- O terreno de 20 m de largura é viável? Ele foi necessário para ter quartos dos dois lados.
- Quartos 3 e 4 no lado oeste: precisam de jardim, árvore ou pergolado e brise.
- A master fica vizinha da sala e do deck, o que traz barulho.
- "Hall com 4 slots": o pedido não foi entendido e falta esclarecer com o dono.
- Próximo passo: paredes, portas e janelas, 3D e render. A ferramenta preferida é o 3D New Era AI, pelo conector `https://mcp.3dneweraai.com/mcp`. A alternativa é o openPlan3D, importando um JSON.


## Estudo 09 (sobre o estudo 08) — atual

- **Sala:** o teste em 3D mostrou que a sala de 6 × 13 m parecia um corredor. A cozinha foi dividida em duas:
  - cozinha de apoio fechada, de 4,5 × 3 m, junto da área de serviço;
  - cozinha gourmet de 4,5 × 5 m, sem parede para a sala.
  
  Assim, o fundo da sala ficou com 10,5 m de largura, de frente para a piscina, com a churrasqueira logo atrás da gourmet.
- **Lavabo e despensa trocados de lugar:** o lavabo estava preso atrás da despensa, sem acesso. Agora ele abre para a sala.
- **Banho da piscina e banho de hóspede trocados de lugar:** o banho da piscina agora abre direto para o deck.
- **Dados:** `casa/estudo-09.json`, também no editor (db v13). O gerador de paredes é `casa/estudo09_para_3d.py`.
- **3D New Era AI:** projeto "Casa em U – estudo 09" com casa inteira (paredes 3 m, lajes, portas, janelas, piscina, escritório no 2º piso). Coordenadas: X = x·100, Y = (64 − y)·100, em cm. A rua fica embaixo e o norte em cima.
- **Ainda em aberto no 3D:**
  - escada da oficina para o escritório;
  - telhado e platibanda reais;
  - lavabo sem janela (precisa de exaustão);
  - não pode haver janela na divisa (a janela do banho de hóspede no limite direito foi retirada).

## Estudo 09b — suíte master (pedido do dono)

- **Entrada da suíte:** agora é pela reentrância verde, numa porta na face da frente da suíte. A porta que abria para a sala de jantar foi eliminada.
- **Closet de passagem** (2 × 5 m) do lado da sala, com o **banho master** (2,5 × 5 m) ao lado, com janela para o jardim de inverno. O **quarto** continua no fundo (4,5 × 4 m).
- **Ponto aberto:** para chegar à suíte é preciso passar pela reentrância, que é descoberta. Falta definir uma passarela coberta ou pergolado com vidro para os dias de chuva, ou fazer a reentrância parcialmente coberta.
- **Ponto aberto:** a cabeceira da cama fica na parede comum com a sala, o que pede isolamento acústico (drywall duplo com lã ou alvenaria).

## Estudo 09c — pé-direito duplo, materiais e telhado (pedido do dono)

- **Planta base confirmada pelo dono:** C (estudo 09).
- **Integração:** hall, sala de TV, estar e jantar e cozinha (agora uma só, de 4,5 × 8 m) formam um único espaço integrado, com pé-direito de 6 m. A cozinha de apoio fechada saiu.
- **Telhado:** cerâmico, com 18° de inclinação (cerca de 32%).
  - Duas águas na nave central (eave a 6 m), na cozinha e nas faixas de quartos.
  - Uma água só nas alas (churrasqueira, escritório, hóspede), caindo para dentro do lote, para não jogar água no vizinho.
- **Materiais:** madeira nas paredes externas e na nave, paredes internas claras, piso de madeira no social. Há também uma marquise de aço com brise de madeira sobre o deck e vidros altos na frente do hall, no fundo da sala e na cozinha.
- **Alertas:**
  - Madeira em tudo escureceu o interior.
  - Telha cerâmica aparente junto com madeira deixa a casa com cara de casa de fazenda, e o aço e o vidro quase não aparecem.
  - O vidro alto do fundo fica virado para o norte, que em Goiânia pega sol o dia inteiro.

## Preferências do dono

Questionar as ideias dele antes de concordar. Nada de elogio vazio. Responder em português.

## Estudo 09h – fachada frontal sem janelas
- Janela alta do banho 2 saiu da fachada frontal e foi para a parede leste (jardim de inverno).
- Janela do quarto 2 ajustada para ficar só no quarto (parede leste, jardim).
- Vidro alto do hall na fachada removido. Na frente resta só a porta de entrada.
- Imagens: estudo-09h-planta-frente.png, estudo-09h-fachada-cega.png.

## Estudo 09i – fachada fechada para a vista, aberta para a luz
- Vidro alto do hall de volta (4,40 × 2,30 m, a partir de 3,40 m), com muxarabi de ripas de madeira por fora (5 cm, eixo a cada 10 cm).
- Frontão da nave revestido em madeira vertical.
- Frente dos jardins (oeste e leste) fechada com ripado de 3 m e requadro de aço.
- Cobertura com pilares no recuo removida. Entrou uma marquise em balanço de 3 m, aço com forro de madeira, altura livre de 3 m (LC 364/2023, art. 95).
- Vagas descobertas no recuo (art. 110 §2). Editor: garagem cov 0, passeio coberto só nos 3 m da marquise.
- Imagem: estudo-09i-fachada-ripado-marquise.png.

## Estudo 09j – marquise até a divisa leste
- Marquise estendida de 10,50 m para 13,00 m de fachada (x 7 a 20 m), sempre com 3 m de balanço.
- Na frente do jardim leste não há parede para ancorar a marquise. Entraram um pilar e uma viga de aço no alinhamento da fachada, fora do recuo.
- Imagem: estudo-09j-marquise-ate-divisa-leste.png.

## Estudo 09k – fachada pela referência (pedra clara + madeira)
- Referência: referencia-fachada-pedra-madeira.jpg.
- Fachada frontal inteira em placas claras 120×40 (no lugar de um travertino). Madeira só nos elementos: muxarabi, porta, veneziana e mãos-francesas.
- Porta pivotante de madeira, 1,50 × 2,90 m.
- Veneziana fixa de madeira com lâminas horizontais ao lado da porta.
- Marquise com testeira de madeira escura e três mãos-francesas de madeira; continua em balanço, sem pilar no recuo.
- Pisantes claros no gramado, da rua até a porta. O passeio contínuo saiu.
- A palmeira não entrou: o catálogo não tem palmeira, e a árvore genérica parecia um poste.
- Imagem: estudo-09k-fachada-referencia-travertino.png.

## Estudo 09l – corredor de entrada pelo jardim de inverno leste
- Referência: referencia-corredor-vidro.jpg.
- O jardim de inverno leste (2,5 m de largura) virou corredor de entrada até a reentrância. O piso é de pedrisco com pisantes, e o portão é ripado.
- Os 3 m da frente ficam descobertos, para a chuva molhar o jardim. Os 7,5 m seguintes têm cobertura de vidro sobre vigas de aço, a 3 m de altura.
- Muro na divisa leste com canteiro e plantas.
- A biblioteca ganhou um pano de vidro de 4,40 × 2,80 m para o corredor. Saíram duas janelas que se sobrepunham.
- Nova câmera 4: "Corredor do jardim → reentrância".
- Imagem: estudo-09l-corredor-vidro-jardim.png.

## Estudo 09m – cumeeira do hall paralela à rua; corredor de 90 cm
- O telhado da nave foi dividido em dois:
  - sala e cozinha mantêm a cumeeira N-S;
  - o hall ganhou um telhado transversal com cumeeira paralela à rua, de 6 m de vão e 18°.
- A fachada mostra o beiral horizontal a 6 m; saiu o frontão triangular (w161 e w162). As empenas do hall agora ficam nas laterais, acima das alas.
- Jardim de inverno leste:
  - todo verde, com plantas, de 1,45 m de largura;
  - corredor de pedestre de 90 cm junto ao muro da divisa, com pedrisco e pisantes;
  - cobertura de vidro só sobre o corredor, em balanço a partir do muro; os 3 m da frente ficam abertos e o jardim recebe chuva.
- Nova câmera 5: "Corredor 90 cm → reentrância".

## Estudo 09n – beiral de 1,20 m na nave
- Os telhados do hall e da sala/cozinha foram refeitos com beiral de 1,20 m (antes 60 cm). Os telhados das alas continuam com 60 cm.
- Na frente, o beiral avança 1,20 m sobre o recuo; o art. 69 do Código de Obras permite até 1,50 m.
- Imagem: estudo-09n-beiral-120.png.
- Câmeras novas: 6 "Chegada na reentrância → sala" e 7 "Reentrância (canto NE) → biblioteca e sala".
- Imagens: estudo-09n-chegada-reentrancia.png e estudo-09n-reentrancia-biblioteca-sala.png.

## Estudo 09o – reentrância integrada, coberta de vidro
- Os vidros entre a sala e a reentrância e entre a biblioteca e a reentrância foram trocados por vãos livres, sem porta: 4,00 e 4,20 m de largura, 2,80 m de altura.
- Reentrância coberta de vidro sobre vigas de aço a cerca de 3 m de altura, entre os beirais da suíte master e do bloco da biblioteca.
- Muro na divisa leste também no trecho da reentrância.
- Editor v20: reentrância cov 1.
- Imagem: estudo-09o-reentrancia-integrada-vidro.png.
- Em análise: recuar a casa 5 m. O lote tem 20 m de largura e a casa já ocupa tudo, de x 0 a 20.

## Estudo 09p – biblioteca totalmente integrada
- A biblioteca perdeu a parede para a reentrância: entrou uma viga de aço a 2,80 m e ficou só a empena acima dela.
- Vão livre de 4,90 × 3,00 m entre a sala de TV e a biblioteca. A parede alta da nave continua acima do vão.
- A TV e o rack foram para a parede oeste da sala de TV, entre o hall e a porta do quarto 3. O sofá foi girado para essa parede.
- Câmera 8: "Sala de TV → biblioteca e reentrância".
- Imagem: estudo-09p-biblioteca-integrada.png.

## Estudo 09q – fechamentos de vidro
- Entre a sala e a reentrância, que agora é a entrada, entrou uma porta de vidro de correr de 4,30 × 2,80 m.
- Entre a biblioteca e a reentrância, um pano de vidro de correr de 4,40 × 2,80 m.
- Entre a biblioteca e o jardim leste, um pano de vidro do piso ao teto de 4,90 m, praticamente a parede inteira.
- Entre a biblioteca e a sala de TV não há nada: o vão livre de 4,90 m continua.
- Imagem: estudo-09q-vidros-sala-biblioteca.png.

## Estudo 09r – biblioteca social
- A parede cheia entre a biblioteca e a reentrância voltou, com 2,80 m de altura. Nela entrou uma estante de madeira de 4,50 × 2,70 m.
- Continuam o vidro do piso ao teto para o jardim leste e o vão livre de 4,90 m para a sala de TV.
- Três poltronas em roda, viradas para o jardim. A concentração fica no escritório.
- Câmera 9: "Biblioteca social (estante e jardim)".
- Imagem: estudo-09r-biblioteca-social.png.

## Estudo 09s – viga de aço sobre o vão da biblioteca
- O pano de parede de 3 m acima do vão entre a sala de TV e a biblioteca, que parecia uma viga de concreto, foi trocado por:
  - uma viga de aço perfil I de 30 cm a 3,00 m de altura;
  - vidro alto de 4,90 × 2,65 m acima dela, até o topo da parede da nave.
- Imagem: estudo-09s-viga-aco-vidro-alto.png.

## Estudo 10 – casa recuada 5 m, garagem coberta e escada do escritório
- A casa inteira foi deslocada 5 m para o fundo. A frente da casa fica agora a 10 m da rua.
- Recuo de 5 m: jardim aberto, com pisantes até a porta do hall e acesso de veículos em piso drenante. A marquise em balanço, as mãos-francesas e o pilar foram removidos.
- Garagem coberta para 3 vagas, fora do recuo: 8,5 × 5 m, de x 11,5 a 20 m e y 5 a 10 m.
  - Estrutura: laje de aço com forro de madeira a 2,80 m, viga e 3 pilares de aço.
  - Saída: a garagem desemboca no corredor de 90 cm, agora coberto de vidro em toda a extensão, até a reentrância. O caminho do carro à casa é todo coberto.
- Raia reduzida de 25 para 22 m (y 41 a 63), com 1 m livre até a divisa do fundo.
- Escada externa de aço na face norte da oficina: 18 degraus, espelho de 17,8 cm, piso de 23,3 cm e patamar. O escritório ganhou porta nova na parede norte; a janela norte foi reduzida para 2,50 m.
- Editor v21 sincronizado.
- Imagens: estudo-10-planta-recuo.png, estudo-10-rua-garagem-coberta.png e estudo-10-escada-escritorio.png.

## Estudo 10b – biblioteca com pé-direito duplo e escada em L
- Biblioteca com 6 m de pé-direito, telhado próprio de duas águas e cumeeira N-S; o telhado do quarto 2 e do banho 2 ficou separado.
  - Paredes da biblioteca elevadas a 6 m.
  - A abertura para a sala de TV ocupa a altura toda; só a viga de aço de 30 cm cruza a 3 m. O vidro alto acima da viga foi removido.
  - Estante de 4,50 × 5,60 m na parede da reentrância (pede escada de biblioteca em trilho).
- Escada do escritório em L, com pisada de 28 cm e espelho de 17,8 cm:
  - lance 1 de 12 degraus, saindo do quintal em direção à oficina;
  - patamar no canto;
  - lance 2 de 6 degraus junto à parede norte;
  - patamar superior.
- Porta do escritório reposicionada; a janela norte foi para x 2,65 a 4,85 m.
- Câmeras 11 (escada) e 12 (biblioteca).
- Imagens: estudo-10b-escada-L-escritorio.png e estudo-10b-biblioteca-pe-direito-duplo.png.

## Estudo 10c – entrada só pelo leste, jardim frontal oeste
- A marquise da frente já tinha saído no estudo 10; a garagem coberta cumpre essa função.
- A porta do hall foi removida. O hall não tem mais porta para a rua.
- Entrada principal de pedestres: faixa de 90 cm junto à divisa leste, da calçada até o portão do corredor de vidro, ao lado da garagem.
- A garagem foi alargada para o oeste: 8,95 m, de x 10 a 18,95 m. A laje cobre também a faixa de pedestres. Os pilares de aço ficam em x 10, 14,4 e 19,9 m.
- Jardim frontal oeste:
  - espelho d'água de 2,5 × 2,5 m em frente ao hall, sob o muxarabi;
  - duas árvores (o catálogo só tem árvore genérica em cone);
  - três floreiras ao longo da fachada dos quartos;
  - forrações.
- Editor v22.
- Imagens: estudo-10c-rua-jardim-frontal.png e estudo-10c-planta-frente.png.

## Estudo 10d – limpeza da biblioteca
- Removida a porta antiga que sobrou no vão livre entre a sala de TV e a biblioteca.
- O "forro" era o beiral do telhado do quarto 2, que avançava 60 cm para dentro da biblioteca a cerca de 2,80 m. O telhado foi refeito para o beiral terminar na parede da biblioteca.
- Imagem: estudo-10d-biblioteca-sem-forro-porta.png.

## Estudo 10e — garagem fechada, sem marquise

- Removidos: laje em balanço da garagem (avançava 60 cm no recuo e cobria o corredor de pedestres), viga frontal e 3 pilares de aço.
- Garagem fechada: paredes de 3,20 m revestidas no mesmo travertino da fachada (x 10,0–18,95 m, y 5–10 m), laje plana impermeabilizada sem beiral (alinhada à face das paredes, nada sobre o recuo).
- Portão basculante ripado de madeira de 8,20 m na frente (3 vagas).
- Porta interna garagem → hall (90 cm): acesso do carro à casa coberto.
- A entrada de pedestres a leste (90 cm) agora fica descoberta do portão até o início da cobertura de vidro do corredor.
- Editor: v23 (r1 e r5 renomeados).
- Render: estudo-10e-garagem-fechada.png

## Estudo 11 (só planta, editor v24) — troca biblioteca / suíte master / quarto 2

Pedido: biblioteca no lugar da suíte master; suíte master no lugar de biblioteca + quarto 2; quarto 2 no lugar do hall.

- Suíte master (x 13–17,5, y 10–20,5): banho (frente) → closet → quarto (5 m, porta p/ sala de TV).
- Biblioteca (x 13–17,5, y 25–34): 4,5 × 9 m, aberta p/ estar e reentrância.
- Hall eliminado: corredor 1,20 m (acesso ao Quarto 4, que abria no hall) + Quarto 2 (2,8 × 5) + banho/armário 2 (atrás da garagem).
- Pendências: porta garagem → casa (caía no hall), quarto master na parede da TV, privacidade da master no caminho de entrada, 3D ainda não alterado.

### Estudo 11 — modelado no 3D (troca de ambientes)
- Suíte master na frente leste (banho → closet → quarto, porta p/ sala de TV); biblioteca 40 m² no fundo leste, aberta p/ estar por vão de 6 m com viga de aço; antigo hall vira corredor 1,20 + Quarto 2 + banho 2. Porta garagem → casa passa a ser lateral, p/ o caminho de pedestres.

### Estudo 11b a 11j — ajustes
- 11b: entrada de pedestres 1,80 m; garagem 8,05 m; portão 7,40 m.
- 11c: TV na parede do quarto 2, sofá em L de frente.
- 11d: biblioteca com pano de vidro p/ jardim de inverno; porta p/ reentrância vira parede com estante.
- 11e: brise vertical de madeira (29 lâminas 35 × 6 cm a cada 30 cm).
- 11f: reentrância com abertura permanente 2,4 × 3,7 m e pau-ferro atravessando a cobertura; vidro de controle solar FS 0,30.
- 11g: nave com cumeeira N-S contínua (estar + sala de TV); frente (quarto 2, corredor, banho 2) com telhado baixo a 3 m; muxarabi e vidro alto do antigo hall removidos.
- 11h: telhados da master e biblioteca em uma água p/ o jardim leste, no mesmo plano da água leste da nave (parede leste 4,54 m; vidro 4,40; estante 4,30).
- 11i: faixa alta sobre a TV (2 × 2,80 × 1,70 a 4,20 m) em laminado leitoso, basculante motorizada; faixa superior do vidro norte do estar basculante.
- 11j: tubos de luz no banho 2 e no corredor; forro de madeira clara inclinado na nave, biblioteca e quarto master.
- Editor: v28. Memorial descritivo completo em MEMORIAL-DESCRITIVO.md.

## Estudo 11k — espaço técnico e casa de máquinas (3D + editor v29)

- **Espaço técnico** no jardim oeste, x 0,90–2,50 / y 20,40–24,25 (5,74 m², h 2,50, laje). Contém boiler 600 L, pressurização, recirculação, rack, quadro geral e inversor. A bomba de calor fica na laje. Porta para fora, ventilação oeste. Janela da despensa removida.
- **Cisterna enterrada 6 m³** ao lado, x 0,20–2,40 / y 16,8–19,8.
- **Casa de máquinas da piscina** x 5–7,5 / y 43–46 (6,85 m², h 2,30, madeira). Contém filtro, bombas, clorador e quadro do lazer. A bomba de calor da piscina fica na laje.
- **Problemas:** passagem oeste 0,90 m; técnico abaixo de 6 m²; conflito de portas com o serviço; despensa sem janela; bomba de calor sob o beiral.
- Planta: `estudo-11k-espaco-tecnico.png`.

## Estudo 11l — torres de tomadas na ilha

- Duas torres retráteis (4 tomadas + USB-C, furo Ø100 mm) no tampo da ilha f130, lado de trabalho, nas pontas norte e sul (f679, f680).
- Precisam de eletroduto pelo contrapiso e circuito próprio de 20 A com DR.

## Estudo 11m — bancada contínua, armários superiores e forro da cozinha

- **Forro:** a cozinha tinha teto plano a 3,00 m num ambiente de pé-direito duplo. Esse teto escondia o vidro alto f208 (peitoril a 3,10 m). Foi removido e trocado por um forro de madeira clara inclinado sob o telhado (f681), de 5,94 m no beiral a 6,67 m na cumeeira.
- **Bancada da parede oeste (w147):** 7,15 m contínuos, tampo de pedra escura, frentes verde-acinzentadas com puxador cava. Fogão de 60 cm entre as janelas (y ≈ 34,6). Cuba de 80 cm sob a janela f107.
- **Geladeira:** movida para a ponta sul (junto à porta do serviço). Vão de 72 cm: side-by-side **não cabe**.
- **Armários superiores:** em madeira clara, basculantes, só nos trechos sem janela, mais um sobre a geladeira. Vão para a coifa de 60 cm, com duto pela parede oeste.
- **Pendentes da ilha:** todos a 1,70 m (antes um estava a 1,90 m). Agora pendem do forro a ~6 m: cabos de ~4,3 m.
- Render: `estudo-11m-cozinha-bancada.png`.

## Estudo 11n — janela sul estreitada e gaveteiros

- **Janela sul da cozinha (f106):** passou de 150 para 120 cm. O lado norte ficou no lugar e a janela agora vai de y 33,05 a 34,25.
- **Geladeira side-by-side de 92 cm** na ponta sul, com 5 cm de ventilação. Armário superior de 92 cm sobre ela.
- **Base reorganizada:** porta (64), gaveteiro (64), gaveteiro (80), **fogão 60**, gaveteiro (75), gaveteiro (65), **cuba 80**, portas (65 + 68 + 66,5). São 4 gaveteiros: 2 de cada lado do fogão, o segundo encostado na cuba.
- Tampo contínuo de 6,90 m.
- Render: `estudo-11n-cozinha-gaveteiros.png`.

## Estudo 11o — coluna da geladeira e porta do serviço 90 cm

- **Coluna da geladeira:** painel lateral norte em madeira clara, do piso até 2,20 m (f1176), e travessa superior (f1177). O armário sobre a geladeira passou a ter profundidade total, 72 cm (f1130). A geladeira de 91 cm fica entre o painel e a parede sul.
- A coluna avança ~15 cm além da frente da bancada (75 cm contra 60).
- **Porta cozinha → serviço (f86):** de 80 para 90 cm. Livre até a geladeira: ~96 cm.
- **Pendente:** folga lateral de ~1 cm entre a geladeira e o painel. Confirmar com o modelo escolhido a folga exigida para ventilação e abertura das portas a 90°.
- Render: `estudo-11o-coluna-geladeira.png`.

## Estudo 11p — radier elevado e concreto polido

- **Fundação:** radier de concreto armado sobre aterro compactado, ~45 cm acima do terreno (a confirmar). Barreira de vapor e tratamento anticupim.
- **Piso:** concreto polido em todos os ambientes internos, garagem incluída (22 ambientes alterados no 3D). A churrasqueira fica em porcelanato antiderrapante.
- A elevação **ainda não foi modelada em altura** no 3D: o modelo continua com piso a ±0.
- Detalhes, riscos e pré-requisitos estão no memorial (6.3, 6.3.1 e pendência 17).
- Planta: `estudo-11p-planta.png`.

## Estudo 11q — troca de alas: cozinha ↔ biblioteca, churrasqueira ↔ hóspede (3D + editor v30)

**Leste (x 13–17,5)**
- **Cozinha integrada** em y 28–34 (27 m²), pé-direito duplo sob o telhado de uma água:
  - bancada de 5,8 m na parede leste, sob a janela (peitoril 1,10 até 4,40, com o brise vertical mantido);
  - cuba sob a janela; cooktop e coifa no canto norte, fora do vidro;
  - ilha de 2,20 m com 2 torres de tomadas e os 3 pendentes;
  - geladeira de 91 cm na parede sul;
  - vão livre de 5 m para o estar;
  - janela para o deck (passa-prato);
  - porta de vidro de 1,60 m para a churrasqueira.
- **Despensa** (6 m²) e **serviço** (7,5 m²) em y 25–28. O serviço tem porta para o jardim leste fundo (varal). A parede entre a cozinha e o serviço acompanha o telhado.
- **Churrasqueira** em x 15–20 / y 34–37,5 (17,5 m²): vão de 3,30 m aberto para o deck, churrasqueira e bancada com cuba na parede leste, porta para a cozinha. No fundo ficam o banho piscina (porta para o deck) e o depósito (lenha/freezer).

**Oeste**
- **Biblioteca** em x 2,5–7 / y 26–34 (36 m²), aberta para o estar:
  - 8 estantes na parede oeste;
  - janelas oeste removidas;
  - luz pelo vidro alto norte e pelo estar.
- O antigo serviço e a antiga despensa viraram **depósito/rouparia** e **depósito 2**, com acesso pelo jardim oeste.
- **Quarto de hóspede** em x 0–5 / y 36–39 (15 m²), com janela para o deck. Banho (5 m²) e hall com armário (5 m²), com entrada pelo deck.
- A porta oficina ↔ churrasqueira foi removida. A oficina mantém a porta de correr para a piscina.
- O espaço técnico **ficou a oeste**, junto aos banhos dos quartos 3 e 4.

**Problemas**
- A cozinha encolheu de 36 para 27 m² e perdeu os armários superiores, porque a parede leste é toda janela.
- O hóspede tem área menor (15 m² em vez de 17,5).
- A churrasqueira caiu de 25 para 17,5 m².
- O vidro alto norte da biblioteca pode ficar sombreado pelo telhado do hóspede.
- Varal no jardim de inverno leste.

Renders: `estudo-11q-planta.png`, `estudo-11q-cozinha-leste.png`.

## Estudo 11r — coluna da geladeira e torre quente na cozinha leste

- Parede sul da cozinha (divisa com a despensa), entre a porta da despensa e a porta do serviço:
  - painel lateral oeste;
  - geladeira de 91 cm;
  - painel lateral leste;
  - **torre quente de 60 cm** com forno e micro-ondas embutidos, gavetões embaixo e armário em cima.
- Armário basculante sobre a geladeira com profundidade total e travessa superior a 2,20 m. Tudo em madeira clara (f1437–f1443).
- Folgas: ~2,5 cm de cada lado da geladeira. A porta da despensa (até x 13,85) fica livre do painel oeste (x 13,91).
- Render: `estudo-11r-coluna-geladeira-leste.png`.
