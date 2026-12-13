# Planejamento de instalações e amenidades: Casa em U, Goiânia (GO)

**Fase:** estudo preliminar. Este documento complementa `MEMORIAL-DESCRITIVO.md`.

**Objetivo:** listar tudo o que cada ambiente precisa de elétrica, hidráulica, água quente, climatização, rede, iluminação, automação e marcenaria antes do projeto executivo. Assim os pontos entram na obra na hora certa, e não depois, quebrando parede.

Este planejamento não substitui os projetos executivos:
- hidrossanitário, conforme NBR 5626 (água fria e quente) e NBR 8160 (esgoto);
- elétrico, conforme NBR 5410;
- climatização e SPDA, conforme NBR 5419;
- todos assinados por engenheiro.

**Alturas padrão usadas neste documento**

| Ponto | Altura |
|---|---|
| Tomada baixa (B) | 0,30 m do piso |
| Tomada média (M) | 1,10 m (em bancadas: 0,20 m acima do tampo) |
| Tomada alta (A) | 2,20 m |
| Ar-condicionado (split) | 2,20–2,40 m |
| Interruptores | 1,10 m |
| Tomada de piso (P) | Caixa de piso com tampa |

---

## 0. O que precisa ser decidido antes de tudo

1. **Pressão: a casa térrea não tem pressão natural.** Uma caixa d'água sobre a laje da garagem fica só 1 a 2 m acima dos chuveiros e dá uma ducha fraca. Para chuveiro com pressão, o caminho é um **sistema pressurizado**, descrito no item 1.1. A água fria e a quente precisam sair do mesmo sistema pressurizado. Se só a fria for pressurizada, o misturador desequilibra e a temperatura oscila.
2. **A distância da água quente é grande.** A casa tem 24 m de profundidade, mais os anexos. Sem recirculação, a água quente demora de 30 a 60 s para chegar ao banho master ou ao banho de hóspedes, e cerca de 10 litros vão para o ralo a cada uso. É preciso um **anel de recirculação** (item 1.2).
3. **Faltam espaços técnicos na planta.** Hoje não há lugar definido para:
   - cisterna;
   - bombas de pressurização;
   - boiler de água quente;
   - bomba de calor;
   - quadro elétrico;
   - rack de rede;
   - casa de máquinas da piscina;
   - condensadoras de ar-condicionado.

   Proposta no item 9.
4. **O esgoto do fundo da casa fica longe da rua.** O banho piscina e a churrasqueira estão a cerca de 35–40 m da rede da rua. Com caimento de 1%, a tubulação chega à frente a 0,8–1,0 m de profundidade. Antes do projeto, é preciso confirmar com a Saneago a profundidade da rede na rua. Se ela for rasa, será preciso uma **estação elevatória de esgoto** no fundo.
5. **As basculantes altas motorizadas precisam de sensor de chuva.** Ficam a 4–6 m de altura, e ninguém consegue fechá-las com a mão quando começa a chover.

---

## 1. Sistemas centrais

### 1.1 Água fria com pressão

- **Entrada da Saneago** com hidrômetro no alinhamento, ao lado da entrada de pedestres.
- **Cisterna enterrada** de 5.000 a 6.000 L, cerca de 2 dias de consumo. Local sugerido: sob o acesso de veículos ou no jardim oeste.
- **Sistema pressurizado:**
  - 2 bombas que se revezam, com inversor de frequência;
  - pressão constante de 25–35 mca (2,5–3,5 bar) em todos os pontos;
  - vaso de expansão;
  - painel com alarme.

  Com isso, os chuveiros ficam com pressão de prédio.
- **Falta de energia:** sem energia, o sistema pressurizado para.
  - Ligar as bombas no nobreak ou em gerador;
  - ou deixar um **bypass** com pressão direta da rua para alguns pontos essenciais: uma bacia, a cozinha e um chuveiro.
- **Tubulação:**
  - PEX ou PPR, com diâmetros maiores nos ramais dos chuveiros (25–32 mm);
  - um registro geral por banheiro e um registro por ambiente molhado.
- **Filtro central** na entrada (sedimentos e cloro). **Filtro de água potável** na cozinha.

### 1.2 Água quente (em todas as torneiras e chuveiros)

**Recomendação: aquecimento solar com bomba de calor de apoio, sem gás.**

| Item | Especificação |
|---|---|
| Consumo de projeto | 6 a 8 pessoas × 50–60 L/dia a 40 °C ≈ 400–500 L/dia |
| Boiler | 600 L, de **alta pressão** (compatível com o sistema pressurizado, pelo menos 40 mca), em aço inox, com isolamento |
| Coletores solares | ~8–10 m² de coletor de placa plana, ou tubos a vácuo, com circulação forçada (bomba e controlador). Em sistema pressurizado não se usa termossifão |
| Onde instalar os coletores | Laje da garagem, com suporte inclinado para o norte (melhor rendimento), ou água oeste da nave a 18° (rende ~10–15% menos) |
| Apoio | Bomba de calor de 3–5 kW (a mais eficiente) ou resistência elétrica no boiler (mais barata e cara de operar) |
| Recirculação | Anel de água quente passando perto de todos os banheiros e da cozinha. Bomba de recirculação acionada por botão em cada banheiro, por sensor de presença ou por horário. Retorno ao boiler |
| Isolamento | Todo o tubo de água quente com isolamento de espuma elastomérica |
| Proteção | Misturador **termostático** em todos os chuveiros, para que a temperatura não mude quando outra torneira abre |

**Pontos com água quente e fria (Q/F):**
- todos os lavatórios;
- todos os chuveiros;
- duchas higiênicas;
- cuba e ilha da cozinha;
- tanque;
- pia da churrasqueira;
- pia da oficina;
- banheira, se houver.

**Atenção:** uma "ducha de pressão" de 20+ L/min, com 3 a 4 chuveiros abertos ao mesmo tempo, esvazia um boiler de 600 L em cerca de 15 minutos. Se a família toma banho toda no mesmo horário, suba para 800 L ou use bomba de calor maior.

### 1.3 Gás

O projeto recomendado não usa gás: indução na cozinha, solar com bomba de calor para a água quente, churrasqueira a carvão.

Se quiser cooktop a gás ou aquecedor de passagem como reserva, a lei permite **central de GLP** com cilindros P45 em abrigo ventilado no recuo frontal, até 3 m (LC 364, art. 67). Exige projeto específico, ventilação e válvula de bloqueio.

### 1.4 Esgoto, águas pluviais e reuso

- **Esgoto:**
  - caixas de inspeção a cada mudança de direção e a cada 25 m;
  - **caixa de gordura** na saída da cozinha e da churrasqueira;
  - tubos de ventilação acima do telhado;
  - ralos sifonados.
- **Chuveiros:** **ralo linear** de 70–90 cm, com caimento único, em todos os boxes.
- **Águas pluviais:**
  - calha no beiral leste: recebe a nave, o quarto master e a biblioteca;
  - calha no beiral oeste da nave;
  - calha e rufo na empena sul;
  - descidas para caixas de areia e rede pluvial separada do esgoto.
- **Reuso de água de chuva (recomendado):**
  - Os telhados somam cerca de 550 m². Em Goiânia isso dá cerca de 700 m³ por ano.
  - Uma cisterna de chuva de 10–15 m³ abastece irrigação, torneiras de jardim, lavagem da garagem e reposição da piscina e do espelho d'água.
  - Se também abastecer as bacias, precisa de tubulação separada, identificada em roxo.

### 1.5 Elétrica

- **Entrada:** trifásica (Equatorial Goiás). Com a carga instalada estimada, é preciso confirmar a categoria de atendimento no padrão da concessionária:
  - cozinha por indução: 7–11 kW;
  - 9 a 11 aparelhos de ar-condicionado: ~20 kW somados;
  - carregador de carro elétrico: 7 kW;
  - piscina e bomba de calor: ~8 kW;
  - pressurização: ~2 kW.
- **Quadros:**
  - **Quadro geral** no espaço técnico (item 9).
  - **Quadro secundário** na ala de lazer, para piscina, churrasqueira, oficina e escritório.
  - Proteção:
    - DR em todos os circuitos de áreas molhadas e externas;
    - DPS no quadro geral;
    - barramento de equipotencialização;
    - aterramento (NBR 5410).
- **Piscina:** equipotencialização obrigatória das ferragens, escadas e luminárias. Iluminação em 12 V. Respeitar os volumes 0, 1 e 2 da NBR 5410.
- **Energia solar fotovoltaica:**
  - 10–12 kWp (~20–24 módulos);
  - nas águas leste e oeste da nave, na laje da garagem e nos telhados dos anexos;
  - deixar previsto o eletroduto do telhado até o quadro e espaço para o inversor.
- **SPDA:** fazer a análise de risco da NBR 5419. A nave tem 7 m e o pau-ferro vai crescer acima do telhado.
- **Circuitos dedicados**, um por equipamento:
  - cooktop;
  - forno e micro-ondas;
  - lava-louças;
  - lavadora e secadora;
  - cada ar-condicionado;
  - boiler e bomba de calor;
  - pressurizador;
  - bomba de recirculação;
  - bombas da piscina;
  - carregador de carro elétrico;
  - portão da garagem;
  - basculantes e persianas;
  - rack de rede.

### 1.6 Climatização

| Ambiente | Volume / observação | Sugestão |
|---|---|---|
| Quartos 2, 3 e 4 | ~15 m², pé-direito 3 m | Split inverter de 9.000–12.000 BTU |
| Quarto master | 22,5 m², pé-direito até 6 m | 18.000 BTU |
| Sala de TV | 36 m², pé-direito duplo | 24.000–30.000 BTU, ou cassete/duto na faixa alta |
| Estar + jantar | 78 m², pé-direito duplo (~470 m³) | Dois equipamentos de 30.000 BTU, ou duto, ou VRF. Insuflamento baixo; o ar frio fica embaixo, o que ajuda |
| Biblioteca | 40 m², pé-direito duplo, vidro leste | 30.000 BTU |
| Escritório | 20 m² | 12.000 BTU |
| Quarto hóspede | 17,5 m² | 12.000 BTU |
| Cozinha | Opcional | 18.000 BTU, ou só ventilação |

- **Ventiladores de teto** nos espaços de pé-direito duplo, com haste longa ou modelo de pás grandes. Eles empurram para baixo o ar quente acumulado no alto e reduzem bastante o uso do ar-condicionado. Prever caixa reforçada no forro.
- **Infraestrutura** de cada aparelho:
  - tubulação de cobre embutida;
  - dreno ligado ao esgoto pluvial com sifão;
  - ponto elétrico dedicado.
- **Condensadoras:** concentrar na laje da garagem (com acesso por escada marinheiro) ou no fundo do jardim oeste, **longe das janelas dos quartos**. Se ficarem na faixa oeste de 2,5 m, a 2 m dos quartos 3 e 4, o ruído atrapalha o sono.

### 1.7 Rede, segurança e automação

- **Rack central** de pelo menos 12U, ventilado, no espaço técnico. Cabeamento **Cat6** em estrela para todos os pontos.
- **Wi-Fi:** 6 a 7 pontos de acesso no teto:
  1. sala de TV;
  2. estar;
  3. biblioteca;
  4. ala oeste;
  5. suíte master;
  6. escritório/lazer;
  7. externo, no deck.
- **Portaria:**
  - videoporteiro no portão de pedestres (falta portão social, ver memorial);
  - fechadura digital na porta da reentrância;
  - controle do portão da garagem por app.
- **CFTV:** câmeras na frente (rua e garagem), no caminho leste, no deck/piscina e no fundo. Gravador no rack.
- **Automação:**
  - cenas de iluminação;
  - persianas e basculantes motorizadas, com **sensor de chuva**;
  - irrigação por zonas;
  - piscina (bomba, aquecimento e luz);
  - bomba de recirculação;
  - consumo de energia.
- **Som ambiente:** infraestrutura (eletroduto e caixa) para caixas embutidas no forro da sala de TV, do estar, do deck e da churrasqueira.

---

## 2. Ambientes da frente

### Garagem (3 vagas)

| Sistema | Pontos |
|---|---|
| Elétrica | 4 tomadas M (bancada/ferramentas, aspirador); 1 tomada de piso junto ao fundo |
| Carro elétrico | 1 carregador wallbox de 7 kW em circuito dedicado, com infraestrutura para um 2º no futuro |
| Portão | Motor do basculante, com botoeira interna, fotocélula e controle remoto |
| Hidráulica | 1 torneira F (lavagem), com ralo e caimento para a frente; água de reuso se houver |
| Iluminação | Plafons ou perfis de LED no teto, com sensor de presença; arandela externa sobre o portão |
| Outros | Câmera de CFTV; ponto de rede |
| Marcenaria | Armário de parede no fundo para ferramentas, piscina e jardim (cerca de 60 cm de profundidade não atrapalham as vagas) |

### Entrada de pedestres e caminho leste

- Videoporteiro e fechadura elétrica (a definir com o portão social).
- Balizadores ou arandelas a cada 3 m no caminho, com sensor.
- Iluminação dos pisantes.
- 1 torneira de jardim.
- Irrigação por gotejamento no jardim de inverno leste.
- Câmera.

### Jardim frontal e espelho d'água

- Espelho d'água:
  - bomba de recirculação submersa ou em caixa enterrada;
  - filtro;
  - **reposição automática de água** por boia;
  - ladrão;
  - iluminação subaquática em 12 V.
- Irrigação automatizada por aspersão e gotejamento.
- 1 torneira de jardim.
- Tomada externa IP65.
- Iluminação: embutidos nas árvores e luz rasante na fachada de pedra.

---

## 3. Faixa da frente

### Corredor dos quartos

- Iluminação: embutidos ou balizadores na parede a 0,30 m, para uso noturno com sensor; tubo de luz para o dia.
- 1 tomada B, para aspirador.
- Interruptores three-way nas duas pontas.

### Quarto 2

| Sistema | Pontos |
|---|---|
| Tomadas | Cabeceira: 2 M duplas com USB-C, uma de cada lado. Escrivaninha: 2 M + 1 rede. Rack/TV: 2 B + 1 rede + 1 antena. 1 B geral |
| Ar-condicionado | 1 split de 9.000–12.000 BTU com ponto dedicado |
| Iluminação | Plafon ou embutidos; leitura na cabeceira; interruptor na porta e na cabeceira |
| Acústica | **Parede da TV da sala com isolamento acústico**: drywall duplo com lã de rocha, ou alvenaria maciça. Nada da TV fixado direto nessa parede |
| Marcenaria | Armário de parede a parede (o banho 2 tem armário, mas o quarto precisa de guarda-roupa). Escrivaninha sob a janela |

### Banho + armário 2 (sem janela)

| Sistema | Pontos |
|---|---|
| Hidráulica | Lavatório Q/F; bacia com caixa acoplada ou embutida; ducha higiênica Q/F; chuveiro Q/F com misturador termostático; ralo linear no box |
| Elétrica | 1 tomada M junto ao espelho (secador); 1 tomada para toalheiro térmico; espelho com iluminação/desembaçador |
| Exaustão | **Exaustor obrigatório** com saída para o telhado, ligado ao interruptor com temporizador |
| Luz | Tubo de luz (já no modelo) + embutidos |
| Marcenaria | Gabinete suspenso; armário no trecho seco |

---

## 4. Suíte master

### Banho master

| Sistema | Pontos |
|---|---|
| Hidráulica | **2 cubas** Q/F; bacia; ducha higiênica Q/F; **chuveiro de teto (rain)** + **ducha de mão**, ambos Q/F, com misturador termostático e vazão alta; ralo linear; opcional: banheira ou ofurô Q/F com ladrão |
| Água quente | Ponto mais distante do boiler: botão de recirculação aqui é essencial |
| Elétrica | 2 tomadas M nas cubas; toalheiro térmico; espelho iluminado com desembaçador; aquecimento de piso (opcional) |
| Exaustão | Exaustor, mesmo com a janela alta |
| Marcenaria | Bancada dupla com gabinete; nicho no box |

### Closet master

- Iluminação de LED nos módulos, acionada pela abertura das portas.
- 2 tomadas M (passadeira a vapor e carregadores).
- Desumidificador, ou ponto para ele, porque o closet fica junto ao banho.
- Marcenaria completa, com um módulo de cofre e espelho de corpo inteiro.

### Quarto master

| Sistema | Pontos |
|---|---|
| Tomadas | Cabeceira: 2 M duplas com USB-C, uma de cada lado, mais 1 para abajur. Poltrona de leitura: 1 B. TV, se houver: 2 tomadas + rede + antena. 1 B geral |
| Ar-condicionado | Split de 18.000 BTU, com ponto dedicado na parede alta oeste |
| Ventilador de teto | Haste longa, por causa do pé-direito de até 6 m |
| Persiana | **Blackout motorizada no pano de vidro** (privacidade em relação ao caminho de entrada) |
| Iluminação | Embutidos ou perfis no forro inclinado; leitura na cabeceira; balizador noturno até o banho; interruptores three-way na porta e na cabeceira |
| Automação | Cena "dormir": apaga a casa e fecha as persianas |

---

## 5. Ala oeste dos quartos

### Quartos 3 e 4

Mesmo padrão do quarto 2:
- tomadas de cabeceira com USB-C;
- escrivaninha com rede;
- TV;
- split de 9.000–12.000 BTU;
- armário de parede a parede.

As condensadoras **não** devem ficar na faixa oeste, sob as janelas.

### Banhos 3 e 4

- **Hidráulica:** lavatório Q/F, bacia, ducha higiênica Q/F, chuveiro Q/F com misturador termostático, ralo linear.
- **Elétrica:** tomada M no espelho; toalheiro térmico.
- **Ventilação:** exaustor (as janelas de 0,60 × 0,60 são pequenas).

---

## 6. Área social

### Sala de TV

| Sistema | Pontos |
|---|---|
| Parede da TV | Caixa 4×4 atrás da TV, a cerca de 1,30 m: 2 tomadas + rede + antena + **eletroduto de 1½" até o rack** (HDMI e futuras conexões). No rack: 4 tomadas B + 2 rede. **Painel de madeira** até ~3 m (recomendado) |
| Sofá | **2 tomadas de piso** junto ao sofá em L, que fica solto no meio da sala: abajur e carregadores |
| Som | Infraestrutura para 5.1 ou 7.1: caixas embutidas no forro inclinado e nas laterais, subwoofer junto ao rack, cabos até o receiver |
| Ar-condicionado | 24.000–30.000 BTU; ventilador de teto |
| Basculantes altas | Motor + **sensor de chuva** + botão de parede; **persiana rolô motorizada** na faixa leitosa (contraste com a TV) |
| Iluminação | Arandelas de luz rebatida nas paredes laterais (manutenção fácil, ao contrário de luz a 6 m); perfil no forro; dimerização e cena "cinema" |
| Rede | Ponto de acesso Wi-Fi no forro |

### Estar + jantar

| Sistema | Pontos |
|---|---|
| Tomadas | 4 B nas paredes; **2–3 tomadas de piso** no estar central (sofá e poltronas soltos); 1 M no aparador do jantar |
| Jantar | Ponto de pendente centralizado sobre a mesa, com altura ajustável (forro a ~6 m: cabo longo de ~4,5 m) |
| Ar-condicionado | Dois equipamentos de 30.000 BTU, ou duto/VRF; 1–2 ventiladores de teto |
| Vidros | Porta de correr para a piscina com fechadura; faixa basculante norte motorizada + sensor de chuva; persianas ou cortinas motorizadas (trilho no forro) |
| Iluminação | Arandelas de luz rebatida para o forro de madeira; perfis; balizadores; cenas |
| Som | Caixas embutidas no forro, zona independente |
| Lavabo | Ver item 7 |

### Reentrância verde (entrada social)

- **Hidráulica:**
  - **irrigação por gotejamento** do canteiro do pau-ferro e das plantas;
  - 1 torneira de jardim;
  - **ralos** e caimento no piso sob a abertura da cobertura (a chuva entra);
  - grelha junto à porta de vidro.
- **Iluminação:**
  - luz rasante no tronco, de baixo para cima;
  - balizadores no piso;
  - arandela externa junto à porta.
- **Elétrica:** 1 tomada externa IP65.
- **Acesso:**
  - fechadura digital ou biometria na porta de vidro de correr;
  - campainha/videoporteiro (se o portão da rua ficar aberto);
  - câmera.

### Biblioteca

| Sistema | Pontos |
|---|---|
| Tomadas | **3 tomadas de piso** junto às poltronas (abajures e carregadores); 2 B nas paredes; 1 M com rede na mesa de trabalho (sugerida) |
| Ar-condicionado | 30.000 BTU; ventilador de teto |
| Estante | Iluminação de LED nas prateleiras; **escada de biblioteca em trilho** (estante de 4,30 m) |
| Brise e vidro | Motor para o brise pivotante (recomendado); persiana rolô no pano de vidro para leitura de manhã |
| Iluminação | Luminária de leitura em cada poltrona; luz geral rebatida no forro |
| Rede | Ponto de acesso Wi-Fi |

---

## 7. Serviço e cozinha

### Lavabo

- **Hidráulica:** cuba Q/F (a água quente pode ser dispensada aqui para encurtar o ramal), bacia, ducha higiênica.
- **Elétrica:** espelho iluminado; exaustor.

### Despensa

- 2 tomadas M para eletrodomésticos guardados.
- 1 tomada para **adega climatizada** ou freezer vertical.
- Iluminação com sensor.
- Prateleiras de piso a teto.

### Área de serviço

| Sistema | Pontos |
|---|---|
| Hidráulica | Tanque Q/F; **máquina de lavar**: F + esgoto com sifão; ralo |
| Elétrica | Lavadora e **secadora**, com circuitos dedicados (secadora de exaustão precisa de saída de ar para fora: prever furo e duto para o jardim oeste); 2 M na bancada (ferro); 1 tomada para aspirador robô (base) |
| Outros | Varal retrátil de teto; armário de produtos de limpeza; porta para o jardim oeste (varal externo) |

### Cozinha integrada

| Sistema | Pontos |
|---|---|
| Cuba principal | Q/F; **filtro de água** (purificador, ponto F + tomada); **triturador** na cuba (opcional, tomada sob a pia); misturador gourmet |
| Ilha | Cuba auxiliar Q/F (opcional); **2 torres de tomadas retráteis** (Estudo 11l), cada uma com 4 tomadas 20 A + USB-C, furo Ø100 mm, no lado de trabalho (oeste), a 25 cm da borda e a ~28 cm de cada ponta. Requisitos: modelo com tampa vedada e dreno; eletroduto pelo contrapiso até a ilha (deixar antes do contrapiso); circuito próprio TUE 20 A com DR; manter longe da cuba auxiliar, se houver (≥ 60 cm); ponto de pendente para as 3 luminárias Tereza |
| Cocção | **Cooktop de indução** com circuito dedicado (32–40 A); **forno + micro-ondas em torre quente**, com circuitos dedicados; **coifa de parede** com duto até o telhado (a nave tem 6 m: o duto é longo, prever motor adequado) |
| Refrigeração | Geladeira side-by-side: tomada + **ponto de água F** (gelo e água); adega sob a bancada (opcional) |
| Lava-louças | F + esgoto + tomada dedicada, ao lado da cuba |
| Bancada | Tomadas M a cada ~1,20 m (cafeteira, airfryer, liquidificador): no total, **6–8 tomadas** na bancada |
| Ar-condicionado | Opcional, 18.000 BTU |
| Iluminação | Perfil de LED sob os armários; luz geral; pendentes da ilha |
| Esgoto | Caixa de gordura |

---

## 8. Lazer e anexos

### Churrasqueira / gourmet

| Sistema | Pontos |
|---|---|
| Hidráulica | Pia Q/F; ponto F para cervejeira ou máquina de gelo (opcional); ralo; caixa de gordura |
| Churrasqueira | A carvão, com **coifa e exaustor** (duto até o telhado); tomada para o motor do espeto giratório |
| Elétrica | Frigobar/cervejeira e freezer horizontal, com circuitos próprios; 4 M na bancada; forno de pizza elétrico (opcional, circuito dedicado) |
| Som/TV | Ponto de TV externa com rede; caixas de som |
| Iluminação | Embutidos e pendentes sobre o balcão |

### Deck e piscina

| Sistema | Pontos |
|---|---|
| Piscina e raia | **Casa de máquinas**: filtro, 2 bombas (filtragem e hidromassagem/cascata), clorador salino, **aquecimento por bomba de calor** (a raia de 22 m tem cerca de 60–70 m³ de água; a bomba de calor é mais eficiente que solar para esse volume, ou combinar com solar) |
| Iluminação da piscina | LED em 12 V, com transformador fora do volume da NBR 5410; equipotencialização |
| Deck | **Chuveiro externo** Q/F; 2 tomadas externas IP65; balizadores; luz na marquise; caixa de som externa |
| Irrigação | Zonas no jardim do fundo |
| Segurança | Capa térmica ou cerca removível na piscina infantil, se houver crianças |

### Banho piscina

Chuveiro Q/F, lavatório Q/F, bacia, ducha higiênica, ralo linear. Piso antiderrapante (pés molhados vindos do deck). Exaustor.

### Oficina

| Sistema | Pontos |
|---|---|
| Elétrica | **Bancada com 6 tomadas M** (127 e 220 V); 1 tomada 220 V dedicada para máquinas (serra, compressor) |
| Hidráulica | Tanque de lavagem Q/F com **caixa separadora** (tinta e óleo), para não ir ao esgoto comum |
| Outros | Exaustor; ar comprimido (opcional); iluminação forte tipo industrial; painel de ferramentas |

### Escritório (2º piso)

| Sistema | Pontos |
|---|---|
| Tomadas | Mesa: 4 M + 2 rede (ou tomada de piso, se a mesa ficar no centro); 2 B gerais; 1 tomada para impressora + rede |
| Ar-condicionado | 12.000 BTU |
| Rede | Cat6 vinda do rack (passa pela ala de lazer) + ponto de acesso Wi-Fi |
| Outros | Nobreak; persiana nas janelas leste/oeste; iluminação de trabalho (500 lux) |
| Escada externa | Balizadores nos degraus; corrimão; piso antiderrapante |

### Ala de hóspedes

- **Quarto hóspede:** padrão dos quartos 2–4, com split de 12.000 BTU.
- **Banho hóspede:** lavatório Q/F, bacia, ducha higiênica Q/F, chuveiro Q/F termostático, ralo linear, exaustor, toalheiro térmico.

---

## 9. Espaço técnico (desenhado no Estudo 11k)

Os sistemas centrais precisam de **um espaço técnico de 6–8 m²**, com porta para fora e ventilação. Abrigaria:
- bombas de pressurização;
- boiler de 600 L;
- bomba de calor;
- quadro geral;
- inversor fotovoltaico;
- rack de rede;
- gerador/nobreak.

| Opção | Prós | Contras |
|---|---|---|
| **A. Ocupar a despensa (5 m²) e parte do serviço** | Central na casa: os ramais de água quente ficam curtos para a cozinha e médios para os banheiros | Perde a despensa; o ruído das bombas fica junto à cozinha |
| **B. Volume novo no jardim oeste, junto ao serviço** | Não perde área interna; acesso externo para manutenção | Ocupa 2 dos 2,5 m da faixa oeste; precisa de cobertura |
| **C. Sob o escritório, junto à oficina e à piscina** | Também serve de casa de máquinas da piscina | Longe da frente: ramais de água quente de 30 m para a suíte master |

**Recomendação:** dois espaços.
- **Técnico principal (opção B)**, junto ao serviço: pressurização, boiler, quadro geral e rack.
- **Casa de máquinas da piscina (opção C)**, junto à oficina: filtro, bombas, bomba de calor da piscina e quadro secundário.

A **cisterna** fica enterrada no jardim oeste ou sob o acesso de veículos. As **condensadoras** e os **coletores solares** ficam na laje da garagem, com escada marinheiro.

### 9.1 Como ficou desenhado (Estudo 11k)

| Espaço | Posição (x, y em m) | Dimensões | Conteúdo |
|---|---|---|---|
| Espaço técnico | x 0,90–2,50; y 20,40–24,25 (jardim oeste, encostado na despensa/serviço) | 1,60 × 3,85 = 5,74 m² (interno ~5,2 m²), h 2,50, laje | Boiler 600 L, pressurização (2 bombas + inversor), recirculação + filtro, rack, quadro geral + inversor FV. Bomba de calor sobre a laje. Porta para fora (lado da rua), venezianas na face oeste. |
| Cisterna enterrada | x 0,20–2,40; y 16,80–19,80 | 2,2 × 3,0, ~6 m³ | Ao lado do espaço técnico, sob o jardim oeste. Tampa de inspeção. |
| Casa de máquinas da piscina | x 5,00–7,50; y 43–46 (entre a escada do escritório e a raia) | 2,50 × 3,00 = 6,85 m², h 2,30, revestida de madeira | Filtro, bombas, clorador, quadro secundário do lazer. Bomba de calor da piscina sobre a laje. Porta para fora na face norte. |

**Problemas que ficaram:**
- A passagem do jardim oeste cai para **0,90 m** junto ao espaço técnico.
- O espaço técnico tem **5,74 m²**, abaixo da meta de 6–8 m². Gerador não cabe.
- A **porta do técnico e a porta do serviço** abrem na mesma área.
- A **despensa perdeu a janela**. Precisa de grelha ou exaustor.
- A **bomba de calor sobre a laje do técnico fica sob o beiral**. Pode recircular ar quente. Precisa de ~1 m livre acima ou deve ir para a laje da garagem.
- A **alimentação vem do hidrômetro** na frente: ~15 m de tubo até a cisterna.

---

## 10. Resumo de quantidades (estimativa para orçamento)

| Item | Quantidade aproximada |
|---|---|
| Pontos de água fria | ~55 |
| Pontos de água quente | ~30 |
| Chuveiros com misturador termostático | 7 (master, banhos 2, 3, 4, hóspede, piscina, externo) |
| Duchas higiênicas | 8 |
| Tomadas de uso geral | ~120 |
| Tomadas de piso | ~10 |
| Circuitos dedicados (ar-condicionado, cozinha, lavanderia, bombas, carro elétrico, portão etc.) | ~35 |
| Aparelhos de ar-condicionado | 11–12 |
| Ventiladores de teto | 4–5 |
| Pontos de rede Cat6 | ~35 |
| Pontos de acesso Wi-Fi | 6–7 |
| Câmeras de CFTV | 6–8 |
| Torneiras de jardim | 6 |
| Exaustores | 8 |
| Motorizações (portão, basculantes, persianas, brise) | ~10, com sensor de chuva |

---

## 11. Próximos passos

1. Decidir o **espaço técnico** (item 9) e a **casa de máquinas da piscina** e desenhar na planta.
2. Confirmar com a Saneago a **profundidade da rede de esgoto** na rua e a pressão disponível. Com a Equatorial, o **padrão de entrada trifásico**.
3. Escolher entre **indução e gás** e entre **solar com bomba de calor e gás** para a água quente. Este documento assume indução e solar com bomba de calor.
4. Definir o **layout de marcenaria** da cozinha, dos banhos e dos closets. Os pontos de água e tomada dependem disso.
5. Passar este planejamento aos engenheiros (hidráulica, elétrica e climatização) para os projetos executivos.
6. (Opcional) Lançar os pontos no modelo 3D, com as camadas de elétrica e hidráulica, para conferir as interferências com a marcenaria.
