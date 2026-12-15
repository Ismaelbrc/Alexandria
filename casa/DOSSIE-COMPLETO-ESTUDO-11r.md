# Casa em U, Goiânia (GO): dossiê completo do projeto

**Estado:** Estudo 11r, 15/12/2026. Fase de estudo preliminar, que vem antes do anteprojeto.

**O que este documento faz:**
- reúne o estado atual da casa, ambiente por ambiente;
- registra as decisões tomadas e por que foram tomadas;
- lista todos os desafios técnicos, riscos, incoerências conhecidas e dúvidas abertas;
- define a sequência de próximos passos.

Ele substitui, como referência de leitura, o `MEMORIAL-DESCRITIVO.md`, que ficou parcialmente desatualizado depois da troca de alas do Estudo 11q.

**O que este documento não é:**
- projeto legal para a prefeitura;
- projeto executivo;
- parecer jurídico ou estrutural.

Todas as medidas são de estudo. Nada foi confirmado por levantamento topográfico, sondagem de solo, consulta à prefeitura nem cálculo de engenheiro.

---

## Sumário

0. Como ler este documento
1. Ficha do projeto
2. Programa, premissas e preferências do dono
3. Terreno, implantação e legislação
4. Partido arquitetônico e organização
5. Fluxos e circulações
6. Quadro de áreas e índices
7. Descrição ambiente por ambiente
8. Coberturas, alturas e águas pluviais
9. Esquadrias e vidros
10. Fundação, estrutura e piso
11. Materiais e acabamentos
12. Conforto: sol, luz, calor, ventilação e acústica
13. Instalações (água, esgoto, energia, clima, rede, automação, piscina)
14. Paisagismo e áreas externas
15. Mobiliário, marcenaria e referências
16. Desafios e riscos (lista completa, por gravidade)
17. Dúvidas abertas e decisões pendentes do dono
18. Incoerências conhecidas entre modelo, editor e documentos
19. Próximos passos e equipe necessária
20. Histórico de estudos (linha do tempo)
21. Arquivos e ferramentas

---

## 0. Como ler este documento

- **Posições** no formato (x, y), em metros:
  - **x** é a distância até a divisa oeste, de 0 a 20;
  - **y** é a distância até o alinhamento da rua, de 0 a 64.
- **Orientação:**
  - a rua fica ao **sul** (embaixo na planta);
  - o fundo do lote e a piscina ficam ao **norte**;
  - a esquerda é **oeste** (sol da tarde) e a direita é **leste** (sol da manhã).
- **Alturas** a partir do piso acabado do térreo. Se o radier elevado for adotado (seção 10), todas sobem ~0,45 m em relação ao terreno natural.
- **Áreas:**
  - "área útil" é medida dentro das paredes, no modelo 3D;
  - "área de retângulo" é a do editor de planta, medida pelos eixos;
  - as duas diferem em 5 a 10%.
- **Gravidade dos problemas (seção 16):**
  - **A** impede o projeto ou custa caro se descoberto tarde;
  - **B** compromete uso ou conforto;
  - **C** é ajuste de detalhe.

---

## 1. Ficha do projeto

| Item | Valor |
|---|---|
| Tipo | Residência unifamiliar térrea em U, com anexo de 2 pavimentos (oficina + escritório) |
| Local | Goiânia (GO). Terreno **ainda não comprado**; estudo feito num lote hipotético |
| Lote de estudo | 20,00 × 64,00 m = 1.280 m², retangular, rua ao sul |
| Área útil da casa (sem garagem) | ≈ 447 m² |
| Área útil com garagem | ≈ 486 m² |
| Área coberta aproximada (projeção, com paredes, reentrância e coberturas de vidro) | ≈ 560–600 m² (estimativa; ver 6.2) |
| Quartos | 5: master, quartos 2, 3 e 4, e hóspede. Cada um com banho próprio ou banho + armário |
| Banheiros | 8: master, 2, 3, 4, hóspede, piscina, lavabo; o escritório não tem banho |
| Vagas | 3, em garagem fechada fora do recuo |
| Lazer | Piscina infantil 6 × 4 m + raia 2,5 × 22 m, deck com marquise, churrasqueira, oficina, escritório |
| Altura máxima | Cumeeira da nave a ~6,98 m. Início da estrutura do telhado a 6,00 m (limite de 7,50 m nas divisas) |
| Fundação proposta | Radier de concreto armado elevado ~45 cm (pendente de sondagem) |
| Piso | Concreto polido (o próprio radier) em toda a área interna |
| Cobertura | Telha cerâmica a 18°, com forro de madeira inclinado nos ambientes altos |
| Ferramentas | Modelo 3D "Casa em U – estudo 09" (3D New Era AI); editor de planta (artifact, documento `plans/main`, versão 30); repositório `casa/` |

---

## 2. Programa, premissas e preferências do dono

### 2.1 Programa pedido (origem: esboços `esboco-01` e `esboco-02`)

- Casa térrea em U, "ampla", com 4 quartos e área entre 250 e 300 m² no pedido original. **O projeto atual tem ~447 m² úteis, 50 a 80% acima do pedido.** Ver dúvida D1.
- Piscina no meio do U, com área infantil e raia.
- À esquerda do U: oficina e, no 2º andar, escritório com vista para o verde.
- À direita do U: quarto de hóspede e banheiros.
- Dois corredores laterais:
  - o da esquerda, de serviço, levando à churrasqueira e à área de serviço no fundo;
  - o da direita, um jardim de inverno, fundo das suítes.
- Uma reentrância verde no meio da casa.
- Hall "com 4 slots". **O pedido nunca foi entendido nem esclarecido.** O hall acabou eliminado no Estudo 11. Ver dúvida D2.

### 2.2 Premissas adotadas

- Recuo frontal de 5 m sem edificação, conforme a lei de Goiânia (seção 3.3).
- Nada de gás: cozinha por indução, água quente por solar com bomba de calor, churrasqueira a carvão.
- Chuveiro com pressão de prédio em todos os banhos, o que exige sistema pressurizado.
- Água quente em todas as torneiras e chuveiros, com recirculação.

### 2.3 Preferências de linguagem registradas

- Fachada frontal "fechada para a vista, aberta para a luz": pedra clara 120 × 40 e madeira só em elementos (ripados, venezianas, portões).
- Pé-direito duplo na área social; telhado aparente de duas águas.
- Referências de mobiliário de Maurício Arruda (seção 15): poltrona Guaruçá, luminárias Tereza, espreguiçadeira Quintal.
- Referência fotográfica mais recente: forro de madeira avermelhada contínuo que atravessa o vidro e vira beiral, piso de concreto com juntas aparentes, caixilho preto fino. **Decisão do tom do forro pendente** (D5).

### 2.4 Como o dono quer ser atendido

Questionar as ideias antes de concordar, sem elogio vazio, e responder em português.

---

## 3. Terreno, implantação e legislação

### 3.1 Terreno de estudo

| Item | Valor | Observação |
|---|---|---|
| Dimensões | 20 × 64 m | A largura de 20 m foi necessária para ter quartos dos dois lados da nave. Lotes comuns em Goiânia têm 12–15 m de frente |
| Orientação | Rua ao sul, fundo ao norte | **É a melhor orientação possível para esta casa:** piscina e deck ao norte (sol o ano inteiro), fachada da rua ao sul (sem sol direto). Num lote com rua ao norte, o projeto inverte quase inteiro |
| Topografia | Desconhecida, assumida plana | Um desnível de 1–2 m muda a fundação, o radier elevado, o esgoto e a piscina |
| Solo | Desconhecido | Goiânia tem trechos de **argila porosa colapsível** (seção 10) |
| Rede de esgoto | Profundidade desconhecida | O fundo da casa fica a ~40 m da rua (seção 13.4) |
| Vizinhos | Desconhecidos | A casa encosta nas duas divisas laterais em vários trechos (seção 3.3) |

### 3.2 Implantação (de sul para norte)

| Faixa (y) | O que ocupa |
|---|---|
| 0–5 | **Recuo frontal:** jardim oeste (x 0–10) com duas árvores e espelho d'água; acesso de veículos descoberto em piso drenante (x 10–18,05); faixa de pedestres de 1,80 m (x 18,05–19,85) |
| 5–10 | **Garagem fechada** (x 10–18,05) e jardim frontal com espelho d'água (x 0–10). A faixa de pedestres continua junto à divisa leste |
| 10–15 | **Faixa da frente da casa**, baixa: banho 4 e quarto 4 (oeste), corredor, quarto 2, banho 2, banho master. Jardim de inverno leste com caminho de pedestres |
| 15–21 | Quarto 3 e banho 3 (oeste), **sala de TV** (centro), closet e quarto master (leste) |
| 20,4–24,25 | **Espaço técnico** encostado na ala oeste, sobre a faixa de jardim |
| 21–26 | Lavabo, depósitos (oeste), **estar** (centro), **reentrância verde** (leste, y 20,5–25) |
| 25–28 | Despensa e serviço (leste) |
| 26–34 | **Biblioteca** (oeste), **estar + jantar** (centro), **cozinha** (leste, y 28–34) |
| 34–37 | Ala hóspede (oeste), **deck com marquise** (centro), **churrasqueira** (leste) |
| 37–41 | Quarto hóspede (oeste), piscina infantil (centro), banho piscina + depósito (leste) |
| 39–43 | Oficina, com o escritório em cima (oeste) |
| 41–63 | **Raia de 22 m** (x 8,75–11,25), casa de máquinas da piscina (x 5–7,5, y 43–46), escada do escritório, jardim do fundo |
| 63–64 | 1 m livre até a divisa do fundo |

### 3.3 Legislação lida (Goiânia)

Textos oficiais lidos em 13/12/2026: LC 349/2022 (Plano Diretor), LC 364/2023 (Código de Obras) e IN SEPLANH 001/2024.

| Regra | Fonte | Situação no projeto |
|---|---|---|
| Recuo frontal de 5,00 m sem edificação | LC 349, art. 183 e Anexo XXI | **Atendida.** Só jardim e acesso descoberto |
| Vagas no recuo só se descobertas | LC 364, art. 110, § 2º | **Atendida.** A garagem fica fora do recuo |
| Marquise em balanço no recuo: até 3 m, altura livre ≥ 3 m, não conta como área construída | LC 364, art. 95; IN 001, art. 11 | Não usada hoje (a marquise frontal saiu no Estudo 10) |
| Beiral até 1,50 m sobre recuos | LC 364, art. 69, IV | **Atendida.** Os beirais não chegam ao recuo frontal |
| Recuo lateral e de fundo dispensado até 7,50 m de altura | LC 349, Anexo XXI; IN 001, art. 18 | **Atendida.** Os trechos na divisa ficam abaixo de 7,50 m |
| Aberturas a pelo menos 1,50 m das divisas | LC 364, art. 93 | **Atendida**, com uma pendência: os basculantes do banho e do depósito da churrasqueira (fachada norte do bloco leste) estão bem longe da divisa do fundo. Não pode haver nenhuma abertura nas faces x = 0 e x = 20 |
| Altura medida até o início da estrutura do telhado | LC 364, art. 66 | Nave a 6,00 m |
| Central de gás no recuo até 3 m | LC 364, art. 67 | Não usada (casa sem gás) |

**Ainda não verificado (risco de reprovação):**
- **Unidade territorial do lote** (AAB, AA, ADD, AOS…), que define todos os índices.
- **Taxa de ocupação máxima.** O projeto ocupa cerca de 45% do lote (seção 6.2).
- **Taxa de permeabilidade mínima.** O lote tem muito piso duro: deck, piscina, caminhos, acesso de veículos (que é drenante e talvez conte).
- **Anexo VII** (saliências) e **Anexo XVI** (aberturas) do Código de Obras, que têm desenhos.
- **Água de chuva sobre o vizinho** (Código Civil, art. 1.300). Os telhados do bloco hóspede e da churrasqueira encostam nas divisas.
- **Exigência de vaga de visitante** ou de área de carga e descarga, improvável para unifamiliar.
- Licença da piscina e dispositivos de segurança, se houver norma municipal.

---

## 4. Partido arquitetônico e organização

### 4.1 O partido

Casa térrea em **U aberto para o norte**, abraçando a piscina e o deck. A espinha é a **"nave"**, um volume central alto de 6 × 19 m (x 7–13, y 15–34) com:
- pé-direito de 6 m no beiral e ~6,9 m na cumeeira;
- telhado de duas águas com cumeeira norte-sul;
- forro de madeira clara inclinado.

Na nave ficam a sala de TV e o estar + jantar, num espaço contínuo.

Duas **alas de 4,5 m** ladeiam a nave:
- **Oeste (x 2,5–7):**
  - quartos 3 e 4 com seus banhos, sob telhado baixo;
  - lavabo e depósitos;
  - biblioteca com pé-direito duplo.
- **Leste (x 13–17,5):**
  - suíte master (banho, closet, quarto alto);
  - reentrância verde;
  - despensa, serviço e cozinha com pé-direito duplo.

As **faixas laterais de 2,5 m** são escolha de projeto, não exigência legal:
- a oeste, jardim de serviço, com o espaço técnico e a cisterna;
- a leste, jardim de inverno, com o caminho de entrada de pedestres.

No **fundo**, dois blocos baixos fecham o U:
- a oeste, hóspede e, mais ao fundo, oficina com escritório em cima;
- a leste, churrasqueira, banho da piscina e depósito.

### 4.2 Lógica atual (depois do Estudo 11q)

- **Cozinha, despensa, serviço e churrasqueira estão juntos a leste.** Toda a "cozinha" da casa fica num só lado: a cozinha abre para a churrasqueira, que abre para o deck.
- **Biblioteca e hóspede estão a oeste**, o lado mais reservado. A biblioteca tem luz norte, e o hóspede fica perto da oficina e do escritório.
- **Espaço técnico a oeste**, perto dos banhos 3 e 4, e longe da cozinha (~15 m).

### 4.3 Frente para a rua

- Fachada baixa e fechada: garagem com portão ripado, empena baixa em pedra, janela do quarto 2 atrás de veneziana fixa de madeira e espelho d'água.
- **Não há porta social na fachada.** A entrada é pela lateral leste, por um caminho de jardim até a reentrância.

---

## 5. Fluxos e circulações

### 5.1 Chegada social (visita)

Rua → faixa de pedestres de 1,80 m (descoberta, junto à divisa leste) → portão ripado em y 10 → caminho de 0,90 m em pedrisco com pisantes, no jardim de inverno leste (coberto de vidro em parte) → reentrância verde → porta de vidro de correr de 4,30 m → estar.

Percurso de ~25 m.

**Problemas:**
- não há portão no alinhamento da rua (D7);
- o caminho passa em frente ao pano de vidro do quarto master e do closet, o que pede proteção visual;
- com chuva, os trechos descobertos molham.

### 5.2 Chegada do morador (carro)

Garagem → porta lateral de 0,90 m na parede leste → faixa de pedestres → mesmo caminho da visita.

**Não existe ligação coberta direta da garagem para dentro da casa.** A antiga porta garagem → hall sumiu com o hall no Estudo 11.

### 5.3 Rota de serviço (compras, lixo, gás de cozinha que não existe, entregas)

Rota atual possível:
garagem → faixa leste → caminho do jardim → reentrância → **jardim de inverno do fundo (x 17,5–20, y 25–34)** → porta do serviço (y ~26) → serviço → cozinha.

Cerca de 30 m, sem atravessar a sala, mas **passando pela entrada social e pela reentrância**.

A reentrância e o jardim do fundo **não têm parede entre si no modelo**. A rota existe, mas é um caminho de jardim, sem piso definido. Ver desafio R6.

Rota alternativa: garagem → caminho → reentrância → estar → cozinha. Atravessa a área social.

### 5.4 Circulação íntima

- **Quartos 3 e 4:** pela sala de TV. O quarto 3 tem porta direto na sala de TV; o quarto 4, pelo corredor de 1,20 m que sai da sala de TV.
- **Quarto 2:** pelo mesmo corredor.
- **Suíte master:** porta de 0,90 m direto na sala de TV.
- **Consequência:** **a sala de TV é o nó de circulação de todos os quartos.** Quem vai dormir cruza entre o sofá e a TV (R4).

### 5.5 Lazer

- **Estar → deck:** porta de correr de 5 m.
- **Cozinha → churrasqueira:** porta-janela de 1,60 m. **Cozinha → deck:** janela passa-prato.
- **Churrasqueira → deck:** vão aberto de 3,30 m.
- **Hóspede:** entrada própria pelo deck.
- **Oficina → piscina:** porta de correr de 2 m.
- **Escritório:** escada externa de aço, em L, a partir do quintal.
- **Banho da piscina:** porta direta para o deck.

### 5.6 Manutenção

- **Espaço técnico:** porta para o jardim oeste. O acesso pela faixa oeste ficou com **0,90 m** junto a ele. Para trocar o boiler de 600 L (Ø ~0,76 m), a passagem é justa.
- **Casa de máquinas da piscina:** porta para fora, perto da raia.
- **Telhados e laje da garagem:** acesso por escada marinheiro, que ainda não foi desenhada (R20).

---

## 6. Quadro de áreas e índices

### 6.1 Áreas úteis (modelo 3D, Estudo 11r)

| Bloco | Ambiente | Área útil (m²) | Pé-direito |
|---|---|---:|---|
| Frente | Garagem fechada (3 vagas) | 39,00 | 3,00 (laje) |
| Frente | Corredor dos quartos | 6,00 | 3,00, forro |
| Frente | Quarto 2 | 14,00 | 3,00, forro |
| Frente | Banho + armário 2 | 10,00 | 3,00, forro |
| Ala oeste | Banho + armário 4 | 9,00 | ~2,80–3,00 |
| Ala oeste | Quarto 4 | 15,75 | ~2,80–3,00 |
| Ala oeste | Quarto 3 | 15,75 | ~2,80–3,00 |
| Ala oeste | Banho + armário 3 | 9,00 | ~2,80–3,00 |
| Ala oeste | Lavabo | 6,25 | 3,00 |
| Ala oeste | Depósito 2 (antiga despensa) | 5,00 | 3,00 |
| Ala oeste | Depósito / rouparia (antigo serviço) | 11,25 | 3,00 |
| Ala oeste | **Biblioteca social** | 36,00 | duplo, 5,94 → 6,67 (forro inclinado em 2 águas) |
| Nave | **Sala de TV** | 36,00 | duplo, 6,00 → ~6,90 |
| Nave | **Estar + jantar** | 78,00 | duplo, 6,00 → ~6,90 |
| Ala leste | Banho master | 11,25 | 3,00 |
| Ala leste | Closet master | 13,50 | 3,00 |
| Ala leste | **Quarto master** | 22,50 | 6,00 → 4,54 (inclinado) |
| Ala leste | Despensa | 6,00 | 3,00 |
| Ala leste | Área de serviço | 7,50 | 3,00 |
| Ala leste | **Cozinha integrada** | 27,00 | 6,00 → 4,54 (inclinado) |
| Fundo oeste | Quarto hóspede | 15,00 | 3,00 |
| Fundo oeste | Banho hóspede | 5,00 | 3,00 |
| Fundo oeste | Hall hóspede + armário | 5,00 | 3,00 |
| Fundo oeste | Oficina (térreo) | 20,00 | 3,00 |
| Fundo oeste | Escritório (2º pavimento, piso a +3,20) | 20,00 | 2,80 |
| Fundo leste | Churrasqueira (aberta para o deck) | 17,50 | ~3,00 → ~5,20 (telhado) |
| Fundo leste | Banho piscina | 6,25 | 3,00 |
| Fundo leste | Depósito churrasqueira | 6,25 | 3,00 |
| Técnico | Espaço técnico | 5,74 | 2,50 |
| Técnico | Casa de máquinas da piscina | 6,85 | 2,30 |
| | **Total sem garagem** | **≈ 447,34** | |
| | **Total com garagem** | **≈ 486,34** | |

**Fora do total:**
- reentrância verde: 31,5 m², jardim coberto de vidro com abertura;
- deck: 30 m², sob marquise;
- jardins de inverno;
- cisterna enterrada: 6,6 m² de projeção.

### 6.2 Índices (estimativa; conferir com a lei da zona)

| Índice | Estimativa | Observação |
|---|---|---|
| Projeção edificada | ~560–600 m² | Casa principal, garagem, blocos do fundo, técnico, casa de máquinas, cobertura da reentrância, marquise do deck e coberturas de vidro do caminho |
| **Taxa de ocupação** | **~44–47%** | Muitas zonas residenciais de Goiânia admitem 50% ou mais, mas é preciso confirmar |
| Área permeável | Jardins frontal, oeste, leste e do fundo, canteiros | **Não foi calculada.** Piscina, deck, caminhos, garagem e acesso de veículos não contam, ou contam parcialmente |
| Área construída para IPTU e aprovação | Maior que a área útil (paredes) | ≈ 520–540 m², estimativa |

---

## 7. Descrição ambiente por ambiente

### 7.1 Recuo frontal e acessos (y 0–10)

**Jardim frontal oeste (x 0–10, y 0–10)**
- Duas árvores (espécie a definir; o modelo usa árvore genérica).
- **Espelho d'água** de 2,50 × 2,50 m com borda de pedra (2,80 × 2,80), em frente à janela do quarto 2.
- Floreiras junto à fachada dos quartos oeste.
- Ripado de madeira de 3,00 m de altura fechando a frente do jardim oeste (x 0–2,5).
- Sem uso definido além de contemplação. É uma área grande (~95 m² no recuo + ~50 m² em y 5–10) que ninguém usa.

**Acesso de veículos (x 10–18,05, y 0–5)**
- Piso drenante, descoberto (exigência legal).
- **Não há portão no alinhamento da rua.** Hoje o portão é o da própria garagem, em y 5.

**Faixa de pedestres (x 18,05–19,85, y 0–10)**
- 1,80 m de largura, descoberta, entre a garagem e o muro leste.
- Portão ripado de madeira em y 10, com 3,00 m de altura.

**Garagem fechada (x 10–18,05, y 5–10)**
- Vão interno de ~7,90 × 4,90 m para 3 carros.
- Paredes de 3,20 m revestidas de pedra clara 120 × 40.
- Laje plana impermeabilizada, sem beiral; nada avança sobre o recuo.
- Portão basculante ripado de madeira, 7,40 × 2,50 m.
- Porta lateral de 0,90 m para a faixa de pedestres.
- Piso de concreto polido.
- **Problemas:**
  - 7,90 m é apertado para 3 carros com portas abertas (2,63 m por carro; o confortável é 2,80–3,00);
  - portão único de 7,40 m é pesado e lento;
  - a laje está prevista para condensadoras e coletores solares, e precisa de escada de acesso e cálculo de carga.

### 7.2 Faixa da frente (y 10–15), telhado baixo

**Corredor dos quartos (x 7–8,2)**
- 1,20 m de largura.
- Liga a sala de TV (passagem de 1,10 × 2,50) ao quarto 4 e ao quarto 2.
- Tubo de luz Ø 35 cm.
- Forro a 3,00 m.

**Quarto 2 (x 8,2–11, 2,80 × 5,00 m)**
- Janela de 1,40 × 2,20 m (peitoril 0,20) voltada para o espelho d'água, atrás de veneziana fixa de madeira com 31 lâminas horizontais.
- Porta de 0,80 m para o corredor.
- **A parede norte deste quarto recebe a TV da sala do outro lado.** Precisa de isolamento acústico: drywall duplo com lã de rocha, ou alvenaria maciça.
- **Largura de 2,80 m** é estreita para cama de casal com circulação dos dois lados. Serve para solteiro ou casal com cama encostada.

**Banho + armário 2 (x 11–13, 2,00 × 5,00 m)**
- Fica atrás da garagem e não tem janela.
- Luz por tubo de luz Ø 35 cm; exaustão mecânica obrigatória.
- Porta de 0,70 m para o quarto 2.

### 7.3 Ala oeste dos quartos (x 2,5–7, y 10–21)

| Ambiente | y | Janela (parede oeste) | Acesso |
|---|---|---|---|
| Banho + armário 4 | 10–12 | 0,60 × 0,60, peitoril 1,50 | Pelo quarto 4 (porta 0,70) |
| Quarto 4 | 12–15,5 | 2,00 × 1,40, peitoril 0,80 | Corredor dos quartos |
| Quarto 3 | 15,5–19 | 2,00 × 1,40, peitoril 0,80 | Direto da sala de TV |
| Banho + armário 3 | 19–21 | 0,60 × 0,60, peitoril 1,50 | Pelo quarto 3 (porta 0,70) |

- Todas as janelas ficam a 2,50 m da divisa oeste, acima do mínimo legal de 1,50 m.
- **Janelas voltadas para oeste recebem sol da tarde**, o pior em Goiânia. Precisam de brise, veneziana ou árvore na faixa oeste. Hoje não há nada.
- A faixa oeste também abriga a cisterna e o espaço técnico, e é por onde passam tubulações. Condensadoras **não** devem ficar ali, sob as janelas dos quartos.

### 7.4 Sala de TV (nave, x 7–13, y 15–21)

- 36 m², pé-direito duplo, forro de madeira clara inclinado em duas águas.
- **TV de 75" com rack de 2,20 m na parede sul** (a parede do quarto 2). Sofá em L de frente para a TV, de costas para o estar.
- **Acima da TV:** duas basculantes de 2,80 × 1,70 m (de 4,20 a 5,90 m), em vidro laminado com PVB leitoso (jateado), motorizadas. Viradas para o sul: luz difusa sem sol direto e saída do ar quente.
- **Portas que abrem nela:**
  - quarto 3 (oeste);
  - quarto master (leste);
  - passagem de 1,10 m para o corredor (quartos 2 e 4).
- Aberta para o estar, sem parede.
- **Problemas:**
  - é corredor de todos os quartos (R4);
  - a faixa leitosa brilha atrás da TV durante o dia e piora o contraste, o que pede rolô motorizado;
  - as paredes laterais brancas de 6 m não têm escala humana, o que pede painel de madeira até ~3 m;
  - acústica dura (concreto, vidro, parede lisa).

### 7.5 Estar + jantar (nave, x 7–13, y 21–34)

- 78 m² (6 × 13 m), pé-direito duplo, forro de madeira clara inclinado.
- **Norte (para deck e piscina):**
  - porta de correr de vidro de 5,00 × 2,60 m;
  - acima dela, vidro alto de 5,60 × 2,60 m (de 3,10 a 5,70 m) com faixa superior basculante.
  - Protegidos por beiral de 1,20 m e pela marquise do deck.
- **Leste:**
  - porta de vidro de correr de 4,30 × 2,80 m para a reentrância. **É a entrada social da casa;**
  - vão livre de 5,00 m na altura total para a cozinha, com viga de aço perfil I a 3,00 m.
- **Oeste:**
  - **aberto para a biblioteca** em toda a extensão (y 26–34), sem parede;
  - porta do lavabo.
- **Mobiliário de referência:**
  - estar com sofá de 3 lugares, duas poltronas Guaruçá e mesa de centro;
  - jantar para 6 lugares com pendente sobre a mesa (cabo de ~4,5 m).
- **Problemas:**
  - com biblioteca a oeste e cozinha a leste abertas, o "estar" vira um salão de ~140 m² sem nenhum canto fechado. Som de TV, panela e conversa se misturam;
  - o pendente do jantar com cabo de 4,5 m balança com vento cruzado;
  - ar-condicionado de um volume de ~800 m³ (estar + biblioteca + cozinha) é caro.

### 7.6 Biblioteca social (ala oeste, x 2,5–7, y 26–34), nova posição

- 36 m², pé-direito duplo sob telhado de duas águas: beiral a 6,00 m, cumeeira a ~6,73 m. Forro de madeira clara inclinado (5,94 → 6,67 m).
- **8 estantes de madeira** de 0,90 × 0,35 × 4,30 m na parede oeste, totalizando 7,20 m de estante. A estante de 4,30 m pede escada de biblioteca em trilho.
- **Janelas oeste removidas** (protege os livros do sol da tarde).
- **Luz natural:**
  - vidro alto norte de 4,00 × 2,60 m (de 3,10 a 5,70 m);
  - e a luz do estar.
- **Mobiliário:** três poltronas.
- **Aberta para o estar** em toda a frente leste. Não é um ambiente de concentração; a concentração fica no escritório.
- **Ao sul:** parede para o depósito/rouparia.
- **Problemas:**
  - **O vidro alto norte fica parcialmente encoberto pelo telhado da ala de hóspede**, que agora está colado nela. Esse telhado sobe até ~4,9 m e o vidro começa a 3,10 m. Boa parte da luz norte pode ser perdida. **Não foi verificado com render.** Ver R13.
  - Sem janela baixa, a biblioteca não tem vista nenhuma. A vista é o estar.
  - Há um elemento marrom não identificado no alto (visto nos renders da antiga cozinha), provavelmente o beiral ou a cumeeira de um telhado vizinho atravessando o volume (R26).

### 7.7 Lavabo e depósitos (ala oeste, y 21–26)

- **Lavabo** (x 4,5–7, y 21–23,5): abre para o estar e tem janela 0,60 × 0,60 para o oeste.
- **Depósito 2** (x 2,5–4,5, y 21–23,5): era a despensa. Sem janela (a janela saiu para o espaço técnico). Precisa de grelha de ventilação.
- **Depósito / rouparia** (x 2,5–7, y 23,5–26): era a área de serviço.
  - Porta de 0,80 m para o jardim oeste (junto à porta do espaço técnico).
  - Porta interna para o depósito 2.
  - **Não tem ligação com a biblioteca nem com o estar.** Fica isolado, acessível só pelo jardim. Ver D11: que uso dar a esses 16 m².

### 7.8 Espaço técnico e cisterna (jardim oeste)

- **Espaço técnico** (x 0,90–2,50, y 20,40–24,25): 1,60 × 3,85 m, 5,74 m² (interno ~5,2 m²), altura 2,50 m, laje.
  - Dentro:
    - boiler de 600 L de alta pressão, em inox;
    - pressurização (2 bombas com inversor + vaso de expansão);
    - bomba de recirculação + filtro central;
    - rack de rede 12U + nobreak;
    - quadro geral + inversor fotovoltaico.
  - Sobre a laje: bomba de calor da água quente.
  - Porta de 0,80 m para fora (lado da rua); veneziana de ventilação na face oeste.
- **Cisterna enterrada** de ~6 m³ (x 0,20–2,40, y 16,80–19,80), com tampa de inspeção.
- **Problemas:**
  - passagem de 0,90 m entre o técnico e o muro;
  - área abaixo da meta (6–8 m²), sem lugar para gerador;
  - portas do técnico e da rouparia lado a lado;
  - bomba de calor sob o beiral (recircula ar frio e perde rendimento);
  - ~15 m de tubo do hidrômetro até a cisterna;
  - a cozinha agora está a ~15 m do boiler (ver 13.2).

### 7.9 Suíte master (ala leste, x 13–17,5, y 10–20,5)

**Banho master (y 10–12,5, 11,25 m²)**
- 2 cubas; bacia; ducha higiênica; chuveiro de teto + ducha de mão com misturador termostático.
- Janela alta de 1,00 × 0,60 (peitoril 1,60) para o jardim leste.
- Porta de 0,70 para o closet.
- **É o ponto mais distante do boiler** (~20 m em linha), por isso o botão de recirculação aqui é essencial.

**Closet master (y 12,5–15,5, 13,5 m²)**
- Janela de 2,00 × 1,60 (peitoril 0,70) para o jardim leste.
- Porta de 0,80 para o quarto.
- Closet de passagem entre o quarto e o banho.

**Quarto master (y 15,5–20,5, 22,5 m²)**
- Pé-direito inclinado de 6,00 m (oeste) a 4,54 m (leste), com forro de madeira clara.
- **Pano de vidro de 4,90 × 2,80 m** para o jardim de inverno leste.
- Porta de 0,90 m **direto da sala de TV**.
- Cabeceira na parede da reentrância (norte).
- **Problemas:**
  - **o caminho de entrada de pedestres passa a ~2 m do pano de vidro**: quem chega vê o quarto. Exige blackout motorizado, ripado ou vegetação densa;
  - a porta na sala de TV traz o barulho da TV;
  - a cabeceira encosta na reentrância, que é entrada social, o que pede isolamento;
  - sol da manhã direto no vidro leste.

### 7.10 Reentrância verde: entrada social (x 13–20, y 20,5–25)

- Jardim interno de 7,00 × 4,50 m entre o quarto master (sul) e a despensa/serviço (norte), aberto para o estar pela porta de vidro de correr.
- **Cobertura de vidro laminado de controle solar** (fator solar ≤ 0,30) a ~3,08 m, sobre 4 vigas de aço a cada 1,20 m.
- **Abertura permanente de 2,40 × 3,70 m** no meio da cobertura, por onde passa a árvore. Serve de saída do ar quente e deixa a chuva molhar o canteiro.
- **Pau-ferro** (*Libidibia ferrea*) em canteiro de 2,40 × 2,40 m com borda de pedra e **barreira de raiz**.
  - Troca as folhas rapidamente no fim do inverno.
  - Copa prevista de ~6 m nos primeiros anos, passando por cima dos telhados.
- Muro na divisa leste de 3,10 m.
- **Ligação com o jardim de inverno do fundo** (x 17,5–20, y 25–34) sem parede. É a rota de serviço até a porta do serviço.
- **Problemas:**
  - pau-ferro adulto chega a 15–20 m, com raiz agressiva: exige barreira de raiz, poda de contenção, limpeza de calha e do vidro;
  - a chuva entra pela abertura, então o piso precisa de caimento e ralos, e a porta de vidro precisa de soleira com grelha;
  - folhas e frutos (vagem dura) sobre o vidro e nas calhas;
  - é entrada social e passagem de serviço ao mesmo tempo.

### 7.11 Despensa e área de serviço (ala leste, y 25–28)

- **Despensa** (x 13–15, 2,00 × 3,00 m, 6 m²):
  - porta de 0,70 m da cozinha;
  - sem janela (precisa de ventilação mecânica ou grelha);
  - prateleiras do piso ao teto; tomada para adega ou freezer.
- **Área de serviço** (x 15–17,5, 2,50 × 3,00 m, 7,5 m²):
  - porta de 0,80 m da cozinha;
  - **porta de 0,80 m para o jardim de inverno do fundo**, onde ficaria o varal;
  - tanque; lavadora e secadora com circuitos dedicados; armário de limpeza.
- A parede entre a cozinha e esses ambientes acompanha o telhado (6,00 → 4,54 m), e os dois têm forro plano a 3,00 m.
- **Problemas:**
  - **7,5 m² é pequeno** para lavar, secar, passar e guardar. O serviço antigo tinha 11,25 m²;
  - **varal no jardim de inverno**, que é o verde de contemplação da casa e a rota de entrada;
  - secadora de exaustão precisa de duto para fora;
  - a despensa sem janela, junto do serviço, acumula umidade.

### 7.12 Cozinha integrada (ala leste, x 13–17,5, y 28–34), nova posição

- 27 m² (4,50 × 6,00 m), pé-direito inclinado de 6,00 m (lado do estar) a 4,54 m (lado leste), sob o telhado de uma água que continua o plano da nave. Forro de madeira clara.
- **Parede leste: bancada contínua de 5,82 m:**
  - tampo de pedra escura; frentes verde-acinzentadas com puxador cava;
  - **cuba de 80 cm** sob a janela;
  - **cooktop de indução de 60 cm** no canto norte, com coifa de parede (duto para o jardim leste), fora do vão da janela;
  - 4 gaveteiros (3 entre a cuba e o cooktop, 1 depois do cooktop) e portas no restante.
- **Janela leste** de 4,30 m × 3,30 m (peitoril 1,10, até 4,40 m), com o **brise vertical de madeira** externo (lâminas de 35 × 6 cm a cada 30 cm, com requadro de aço no topo).
- **Ilha** de 2,20 × 0,90 m, com assentos voltados para o estar:
  - **2 torres de tomadas retráteis** (4 tomadas 20 A + USB-C, furo Ø 100 mm) no lado de trabalho;
  - 3 pendentes Tereza a 1,70 m.
- **Parede sul (coluna):** painel de madeira, **geladeira side-by-side de 91 cm**, painel, e **torre quente de 60 cm** com forno e micro-ondas. Armário basculante sobre a geladeira e travessa a 2,20 m.
- **Parede norte:**
  - porta-janela de 1,60 × 2,20 m para a churrasqueira;
  - janela de 1,50 × 1,40 m (peitoril 0,80) para o deck, que funciona como passa-prato.
- **Oeste:** vão livre de 5 m para o estar.
- **Problemas:**
  1. **Sem armários superiores**, porque a parede leste é janela. Toda a guarda fica embaixo da bancada, na torre e na despensa.
  2. **Forno a ~5 m do cooktop**, com a ilha no meio.
  3. **Geladeira a ~1,05 m da ilha**, a medida mínima.
  4. **Folga de ~2,5 cm de cada lado da geladeira.** A side-by-side costuma pedir 5 cm ou mais.
  5. **Pendentes na linha de visão** do estar para a cozinha.
  6. **Cooktop no canto** com só ~45 cm de bancada até a parede norte. Pouco apoio de panela de um lado.
  7. **Sol da manhã na janela leste:** o brise é fixo e perpendicular, e protege pouco às 7–9 h. Recomenda-se pivotante.
  8. **Cozinha encolheu de 36 para 27 m²** na troca.
  9. **Água quente a ~15 m do boiler.** A recirculação resolve, mas o anel fica longo.

### 7.13 Deck e marquise (x 5–15, y 34–37)

- Deck de madeira.
- Marquise de aço com brise de madeira a 3,00 m (x 5–15, y 34–36,5), sobre viga e 3 pilares de aço.
- Duas espreguiçadeiras Quintal (Tidelli).
- O deck liga a porta de 5 m do estar, a churrasqueira (leste), a ala de hóspede (oeste) e a piscina infantil.

### 7.14 Churrasqueira (fundo leste, x 15–20, y 34–37,5)

- 17,5 m², **aberta para o deck** por um vão de 3,30 × 2,80 m na face oeste.
- **Porta-janela para a cozinha** (1,60 m) na face sul.
- Churrasqueira a carvão (1,20 m) e bancada de apoio com cuba (1,50 m) na parede leste, que é a divisa.
- Porta de 0,80 m para o depósito.
- Piso de porcelanato antiderrapante.
- **Problemas:**
  - **área caiu de 25 para 17,5 m².** Cabe a churrasqueira, uma bancada e uma mesa pequena; a mesa grande vai para o deck;
  - **a chaminé fica na divisa leste**: fumaça para o vizinho, e a chaminé precisa subir acima do telhado vizinho;
  - **o vento dominante pode empurrar a fumaça para o deck e para dentro do estar.** Em Goiânia ele costuma vir do quadrante leste, mas isso precisa ser confirmado (R15);
  - a parede na divisa não pode ter abertura.

### 7.15 Banho piscina e depósito (fundo leste, y 37,5–40)

- **Banho piscina** (x 15–17,5, 6,25 m²):
  - porta de 0,70 m direto para o deck;
  - chuveiro, lavatório, bacia;
  - basculante de 0,60 m na face norte;
  - piso antiderrapante.
- **Depósito da churrasqueira** (x 17,5–20, 6,25 m²): lenha, carvão, freezer. Porta pela churrasqueira; basculante norte.

### 7.16 Ala de hóspede (fundo oeste, x 0–5, y 34–39), nova posição

- **Hall + armário** (x 2,5–5, y 34–36, 5 m²): entrada própria pelo deck (porta de 0,90 m).
- **Banho hóspede** (x 0–2,5, y 34–36, 5 m²):
  - porta de 0,70 m pelo hall;
  - basculante de 0,60 m na face sul, voltado para a faixa oeste;
  - chuveiro, lavatório, bacia.
- **Quarto hóspede** (x 0–5, y 36–39, 15 m²):
  - porta de 0,80 m pelo hall;
  - **janela de 2,00 × 1,40 m para o deck e a piscina**, com veneziana;
  - cama de casal com a cabeceira na parede da divisa oeste.
- **Problemas:**
  - **a única janela do quarto dá para o deck.** Privacidade baixa com gente na piscina; quem está no quarto ouve tudo;
  - **parede da divisa oeste sem abertura possível** (lei);
  - **o quarto encosta na oficina** (barulho de máquina);
  - banho de 5 m² é pequeno (2,50 × 2,00);
  - telhado colado ao vidro alto da biblioteca (R13).

### 7.17 Oficina e escritório (fundo oeste, x 0–5, y 39–43)

- **Oficina (térreo, 20 m²):**
  - porta de correr de 2,00 m para a piscina;
  - bancada; tanque com caixa separadora; exaustor; 220 V para máquinas.
  - A antiga porta para a churrasqueira foi removida.
- **Escritório (2º pavimento, piso a +3,20, 20 m², pé-direito 2,80):**
  - janelas de 3,00 × 1,80 (piscina) e 2,20 × 1,80 (fundo).
  - **Escada externa de aço em L**, descoberta (coberta só pelo beiral): lance 1 de 12 degraus (piso 28, espelho 17,8), patamar, lance 2 de 6 degraus junto à parede, patamar superior.
- **Problemas:**
  - escada descoberta e externa: com chuva, chega-se molhado; no inverno não há problema;
  - o escritório não tem banheiro (o mais perto é o banho piscina);
  - cabo de rede e energia vêm do espaço técnico, a ~20 m.

### 7.18 Piscina (x 7–13 e 8,75–11,25, y 37–63)

- **Piscina infantil:** 6,00 × 4,00 m (y 37–41), junto ao deck.
- **Raia:** 2,50 × 22,00 m (y 41–63), com 1 m livre até a divisa do fundo.
- **Casa de máquinas** (x 5–7,5, y 43–46):
  - 6,85 m², altura 2,30 m, revestida de madeira;
  - filtro, bombas, clorador, quadro do lazer;
  - bomba de calor da piscina sobre a laje;
  - porta para fora na face norte.
- **Problemas:**
  - **volume grande (~60–70 m³)** para aquecer;
  - raia de 2,5 m é estreita para duas pessoas nadando lado a lado;
  - a 1 m da divisa do fundo, a escavação exige cuidado com o muro do vizinho;
  - **segurança infantil**: a piscina infantil fica colada à porta do estar e à churrasqueira, e precisa de cerca removível ou capa.

### 7.19 Jardins laterais

- **Jardim de inverno leste (x 17,5–20, y 10–20,5):**
  - verde de 1,45 m + caminho de pedestres de 0,90 m em pedrisco com 17 pisantes de 80 × 40;
  - cobertura de vidro só sobre o caminho (balanço a partir do muro, ~3,00 m de altura), com os 3 m da frente abertos.
- **Jardim de inverno do fundo (x 17,5–20, y 25–34):**
  - faixa verde de 2,50 m em frente à janela da cozinha;
  - porta do serviço, varal;
  - ligado à reentrância.
- **Jardim oeste / serviço (x 0–2,5, y 10–34):**
  - cisterna, espaço técnico;
  - portas da rouparia e do técnico;
  - acesso de manutenção.
  - Não tem sombreamento das janelas oeste.

---

## 8. Coberturas, alturas e águas pluviais

### 8.1 Telhados

**Base comum:** telha cerâmica cor terracota a **18° (≈ 32%)**, que é a inclinação mínima da maioria das telhas de barro. Confirmar com o fabricante e prever manta subcobertura (R18).

| Telhado | Tipo | Beiral (altura) | Lado alto / cumeeira | Projeção do beiral | Observações |
|---|---|---|---|---|---|
| Nave (sala de TV + estar) | 2 águas, cumeeira N-S | 6,00 | ~6,98 | 1,20 | Empena norte sobre o vidro da piscina; empena sul sobre a faixa basculante da TV |
| Quarto master | 1 água para o leste | 4,54 | 6,00 | 0,60 | Mesmo plano da água leste da nave |
| Cozinha / despensa / serviço | 1 água para o leste | 4,54 | 6,00 | 0,60 | Idem; antes cobria a biblioteca |
| Biblioteca oeste | 2 águas, cumeeira N-S | 6,00 | ~6,73 | ~0,60 | Antes cobria a cozinha. Empena norte com o vidro alto |
| Frente baixa (corredor, quarto 2, banho 2) | 2 águas, cumeeira N-S | 3,00 | ~3,98 | 0,60 | Empena baixa em pedra na fachada |
| Closet + banho master | 2 águas | 3,00 | — | 0,60 | |
| Quartos oeste | 2 águas | ~2,80 | ~3,73 | 0,60 | Recebe a água oeste da nave |
| Ala hóspede (oeste) | 1 água | ~2,94 | ~4,87 | — | Antes era a churrasqueira. **Encosta no vidro alto norte da biblioteca** |
| Churrasqueira (leste) | 1 água | ~2,94 | ~5,20 | — | Antes era a ala hóspede. Chaminé a definir |
| Escritório / oficina | 1 água | — | — | — | Para dentro do lote |
| Garagem | Laje plana impermeabilizada | 3,20 | — | 0 | Laje técnica (condensadoras, coletores) |
| Reentrância | Vidro de controle solar FS ≤ 0,30 | 3,08 | — | — | Abertura de 2,40 × 3,70 m para a árvore |
| Caminho do jardim leste | Vidro laminado | ~3,00 | — | — | Faixa de 1,20 m sobre o caminho |
| Espaço técnico | Laje | 2,50 | — | — | Bomba de calor em cima |
| Casa de máquinas | Laje | 2,30 | — | — | Bomba de calor da piscina em cima |

### 8.2 Águas pluviais

- **Leste:** a água leste da nave, o quarto master e a cozinha formam um plano contínuo com o mesmo caimento. **Tudo deságua no jardim leste** (caminho de entrada, jardim do fundo, reentrância). É preciso:
  - **calha no beiral leste** em toda a extensão, com descidas para drenagem enterrada ou canal de pedrisco;
  - calha que comporte folhas do pau-ferro, com tela.
- **Oeste:** a água oeste da nave cai sobre os telhados dos quartos 3 e 4, o que pede calha no beiral da nave. A biblioteca joga água no jardim oeste.
- **Sul:** onde a empena sul da nave encontra o telhado baixo da frente, rufo e calha.
- **Encontros com volumes altos:**
  - telhado da ala hóspede contra a empena norte da biblioteca;
  - telhado da churrasqueira contra a parede norte da cozinha.
  
  Os dois pedem rufo e calha de encosta, que são pontos clássicos de infiltração.
- **Divisas:** os telhados dos blocos do fundo encostam nas divisas. **A água não pode cair no vizinho** (Código Civil). As águas devem correr para dentro do lote, com calha.
- **Reuso:** ~550 m² de telhado em Goiânia (~1.500 mm/ano) dão ~700 m³/ano. Cisterna de chuva de 10–15 m³ para irrigação, lavagem e reposição da piscina e do espelho d'água. **Ainda sem local definido** (R21).

---

## 9. Esquadrias e vidros

### 9.1 Quadro de esquadrias (estado do Estudo 11r)

| Local | Tipo | L × A (m) | Peitoril / base |
|---|---|---|---|
| Estar → deck | Porta de correr de vidro | 5,00 × 2,60 | 0 |
| Estar, norte, alto | Fixo + faixa superior basculante motorizada | 5,60 × 2,60 | 3,10 |
| Estar ↔ reentrância (entrada social) | Porta de correr de vidro | 4,30 × 2,80 | 0 |
| Estar ↔ cozinha | Vão livre com viga de aço | 5,00 × altura total | — |
| Estar ↔ biblioteca | Sem parede | 8,00 × altura total | — |
| Sala de TV, acima da TV | 2 basculantes motorizadas, laminado com PVB leitoso | 2,80 × 1,70 cada | 4,20 |
| Sala de TV → corredor | Passagem | 1,10 × 2,50 | — |
| Biblioteca, norte, alto | Fixo | 4,00 × 2,60 | 3,10 |
| Cozinha → jardim leste | Janela (vidro low-e laminado) + brise de madeira externo | 4,30 × 3,30 | 1,10 |
| Cozinha → deck (passa-prato) | Janela | 1,50 × 1,40 | 0,80 |
| Cozinha → churrasqueira | Porta-janela | 1,60 × 2,20 | 0 |
| Cozinha → despensa / serviço | Portas de abrir | 0,70 e 0,80 × 2,10 | — |
| Serviço → jardim leste | Porta | 0,80 × 2,10 | 0 |
| Quarto master → jardim leste | Pano de vidro | 4,90 × 2,80 | 0 |
| Closet master | Janela | 2,00 × 1,60 | 0,70 |
| Banho master | Janela alta | 1,00 × 0,60 | 1,60 |
| Quarto 2 | Janela atrás de veneziana fixa de madeira | 1,40 × 2,20 | 0,20 |
| Quartos 3 e 4 | Janela | 2,00 × 1,40 | 0,80 |
| Banhos 3, 4 e lavabo | Janela pequena | 0,60 × 0,60 | 1,50 |
| Rouparia → jardim oeste | Porta | 0,80 × 2,10 | 0 |
| Espaço técnico | Porta para fora + veneziana | 0,80 × 2,10; 1,00 × 0,50 | 0; 1,90 |
| Hall hóspede → deck | Porta | 0,90 × 2,10 | 0 |
| Quarto hóspede → deck | Janela com veneziana | 2,00 × 1,40 | 0,80 |
| Banho hóspede | Basculante | 0,60 × ~0,50 | 1,60 |
| Churrasqueira ↔ deck | Vão aberto | 3,30 × 2,80 | — |
| Banho piscina → deck | Porta | 0,70 × 2,10 | 0 |
| Banho piscina e depósito | Basculantes | 0,60 × ~0,50 | 1,60 |
| Oficina → piscina | Porta de correr | 2,00 × 2,40 | 0 |
| Escritório | Janelas | 3,00 × 1,80 e 2,20 × 1,80 | — |
| Garagem | Portão basculante ripado de madeira | 7,40 × 2,50 | 0 |
| Garagem → faixa leste | Porta | 0,90 × 2,10 | 0 |
| Portão do caminho leste (y 10) | Ripado de madeira com requadro de aço | ~1,80 × 3,00 | 0 |
| Portas internas | De abrir | 0,70 (banhos), 0,80 (quartos, closet), 0,90 (master) × 2,10 | — |

### 9.2 Vidros

| Uso | Especificação | Fator solar |
|---|---|---|
| Coberturas de vidro (reentrância, caminho) | Laminado de controle solar | ≤ 0,30 |
| Leste (cozinha, quarto master) | Low-e de controle solar laminado; avaliar insulado | ≤ 0,35, transmissão luminosa ≥ 50% |
| Norte (estar, biblioteca alto) | Laminado incolor ou levemente seletivo (protegido por beiral e marquise) | — |
| Sul (faixa da TV) | Laminado com PVB leitoso | — |
| Todo vidro acima de 1,10 m do piso, em cobertura ou do piso ao teto | Laminado ou temperado-laminado (NBR 7199) | — |

**Referência de caixilho** (foto mais recente): perfil preto fino, trilho **embutido no piso**. No radier, isso exige rebaixo moldado na concretagem para cada porta de correr (R9).

---

## 10. Fundação, estrutura e piso

### 10.1 Fundação: radier elevado (proposta)

- **Radier** de concreto armado apoiado em aterro compactado, **elevado ~45 cm** acima do terreno natural (cota a confirmar com topografia).
- Barreira de vapor (lona) sob a laje; tratamento anticupim.
- Borda do radier aparente (saia), ou revestida com a mesma pedra da fachada.
- **Pré-requisito absoluto: sondagem SPT.** Goiânia tem áreas de **argila porosa colapsível**: o solo perde resistência quando molhado (vazamento, chuva infiltrada, piscina). Sobre esse solo:
  - pode ser preciso **substituir o solo** ou compactar com controle;
  - ou adotar **estacas** (hélice contínua, broca) com laje sobre vigas, abandonando o radier.
- **Consequências da elevação de 45 cm:**
  - degrau ou rampa em **todas** as portas para fora: deck, reentrância, jardins, serviço, rouparia, técnico, hóspede, oficina;
  - garagem com rampa ou desnível;
  - **piscina e deck precisam ser cotados no novo nível.** O deck pode subir junto (bom), mas a borda da piscina também;
  - ajuda o caimento do esgoto até a rua;
  - **ainda não está modelada em altura no 3D.**

### 10.2 Estrutura (a definir pelo engenheiro)

- Paredes portantes ou estrutura de concreto (pilares e vigas) com vedação em bloco. **Não definido.**
- **Viga de aço perfil I** sobre o vão de 5,00 m entre o estar e a cozinha.
- **Estar ↔ biblioteca sem parede em 8 m.** A empena alta da nave e a parede da biblioteca precisam de apoio. **Não há viga nem pilar desenhados ali** (R12).
- Vigas de aço das coberturas de vidro (reentrância a cada 1,20 m; caminho do jardim em balanço a partir do muro).
- Marquise do deck: aço, com 3 pilares.
- Escada do escritório em aço.
- Laje da garagem com sobrecarga para condensadoras e coletores solares.
- **Empenas de 6–7 m** (nave, biblioteca, cozinha) pedem contraventamento e cálculo de vento.
- Laje do escritório sobre a oficina.

### 10.3 Piso: concreto polido

- **O próprio radier, polido**, em toda a área interna: casa, ala hóspede, oficina, garagem e espaços técnicos. Tom cinza-claro quente.
- A churrasqueira mantém porcelanato antiderrapante.
- A referência fotográfica mostra concreto **desempenado ou lixado fosco**, não polido brilhante. **Recomendação:** acabamento fosco, que escorrega menos, risca menos e custa menos (D6).
- **Exigências:**
  - **juntas serradas** a cada 3–4 m, alinhadas com paredes e soleiras, desenhadas antes da concretagem. O estar (6 × 13 m) e a biblioteca precisam de juntas no meio;
  - **toda instalação no piso é definitiva**: esgoto, ralos, rebaixos de box, eletrodutos das torres da ilha e das tomadas de piso, drenos de ar, trilhos embutidos das portas de correr. Gabarito, conferência fotográfica e checklist antes de concretar;
  - **proteção durante a obra inteira**: manta mais compensado; repolimento final;
  - **banhos:** polimento grosso ou tratamento antiderrapante (R10/R11) no box; caimento moldado;
  - **sem rodapé** (referência): exige parede muito bem acabada no encontro com o piso.

---

## 11. Materiais e acabamentos

| Elemento | Especificação atual | Status |
|---|---|---|
| Fachada frontal, garagem, empenas | Pedra clara em placas de 120 × 40 cm (tipo travertino) | Definido |
| Elementos de madeira | Portão da garagem, portão do caminho, veneziana do quarto 2, brise da cozinha, ripado do jardim oeste | Definido; espécie de madeira não definida |
| Paredes internas | Pintura off-white (#f2efe6) | Definido |
| Forros altos (nave, biblioteca, cozinha, quarto master) | Madeira clara (#e2d3b8) em réguas | **Em revisão** (D5): referência com madeira avermelhada; comparativo feito |
| Forros baixos | Forro plano a 3,00 m | Material não definido |
| Piso interno | Concreto polido ou fosco (radier) | Definido; acabamento a decidir (D6) |
| Piso da churrasqueira | Porcelanato 90 × 90 areia, antiderrapante | Definido |
| Deck | Madeira | Espécie não definida |
| Bancada da cozinha | Pedra escura | Pedra não definida |
| Marcenaria da cozinha | Frentes verde-acinzentadas; aéreos e coluna em madeira clara | Estudo |
| Caixilhos | Preto, perfil fino (referência) | Alumínio ou aço não definido |
| Telha | Cerâmica terracota, 18° | Definido; modelo a confirmar |
| Estrutura aparente | Aço (vigas I, marquise, escada) | Cor não definida (preto?) |

**Conflito de linguagem registrado:** a linguagem de Maurício Arruda (madeira, cor, artesanato, pouco aço e vidro) choca com "aço e vidro ao máximo". O projeto está hoje no meio: pedra, madeira e telha aparente, com aço e vidro em pontos.

---

## 12. Conforto: sol, luz, calor, ventilação e acústica

### 12.1 Clima de Goiânia (resumo)

- Tropical, com **inverno seco** (maio a setembro, umidade abaixo de 20%, noites frias, dias quentes) e **verão chuvoso** (outubro a abril, chuvas fortes de fim de tarde).
- Sol alto o ano todo. No inverno o sol passa ao norte, baixo. No verão, passa quase a pino, um pouco ao sul.
- **Fachada oeste:** a mais quente.
- **Fachada norte:** sol o ano inteiro, controlável com beiral.
- **Fachada sul:** quase sem sol.
- **Fachada leste:** sol da manhã, ameno.

### 12.2 Fachada por fachada

| Fachada | Aberturas | Proteção | Avaliação |
|---|---|---|---|
| Norte (estar, biblioteca alto, cozinha passa-prato, hóspede) | Porta de 5 m e vidro alto do estar; vidro alto da biblioteca; janela do hóspede | Beiral de 1,20 m e marquise do deck no estar | Estar bem resolvido. Biblioteca: vidro alto encoberto pelo telhado do hóspede. Hóspede: janela sem beiral definido |
| Leste (cozinha, quarto master, closet, banho master) | Janela de 4,30 × 3,30 da cozinha; pano de 4,90 × 2,80 do quarto master | Brise fixo na cozinha; nada no quarto master além do jardim | **Quarto master recebe sol da manhã direto.** Brise fixo protege pouco às 7–9 h |
| Oeste (quartos 3 e 4, lavabo) | Janelas de 2,00 × 1,40 | **Nada** | **Pior situação térmica da casa.** Precisa de brise, veneziana ou árvore |
| Sul (fachada da rua, faixa da TV) | Janela do quarto 2 com veneziana; basculantes leitosas | Naturalmente protegidas | Bom |

### 12.3 Estratégias adotadas

1. **Ventilação cruzada alta na nave:** o ar entra pela faixa basculante norte e sai pelas basculantes sul. Exige **sensor de chuva** (as basculantes ficam a 4–6 m).
2. **Abertura permanente na reentrância:** o ar quente sai pela abertura da árvore, e o pau-ferro sombreia o vidro.
3. **Forro claro e manta** sob as telhas, contra o calor radiante.
4. **Tubos de luz** no banho 2 e no corredor.
5. **Ventiladores de teto** de haste longa nos espaços altos.
6. **Vegetação:** pau-ferro, jardins de inverno, espelho d'água.

### 12.4 Acústica

- **Volumes altos com concreto, vidro e parede lisa** (estar, sala de TV, biblioteca, cozinha) fazem eco. Pedem:
  - tapetes grandes;
  - estantes cheias (a biblioteca ajuda);
  - painéis absorventes;
  - forro de ripas com fresta e lã por cima, em vez de forro liso.
- **Parede da TV / quarto 2:** isolamento obrigatório.
- **Quarto master com porta na sala de TV:** porta sólida com vedação.
- **Quarto hóspede encostado na oficina:** parede com isolamento.
- **Bombas:** técnico (oeste, perto do banho 3) e casa de máquinas (perto da raia). Suportes antivibração.
- **Condensadoras:** longe das janelas dos quartos.

---

## 13. Instalações

Os dados completos de pontos estão em `PLANEJAMENTO-INSTALACOES-E-AMENIDADES.md`. Aqui ficam as decisões e o que **mudou com a troca de alas**.

### 13.1 Água fria com pressão

- Hidrômetro no alinhamento (lado leste, junto à faixa de pedestres) → **~15 m de tubo até a cisterna** no jardim oeste.
- Cisterna enterrada de 6 m³ (~2 dias).
- **Pressurização:** 2 bombas revezando, com inversor, 25–35 mca constantes; vaso de expansão; alarme.
- **Falta de energia:** bombas no nobreak ou gerador; ou **bypass** com pressão da rua para uma bacia, a cozinha e um chuveiro. **Decisão pendente** (D14).
- Tubulação PEX ou PPR; ramais dos chuveiros de 25–32 mm; registro por ambiente molhado.
- Filtro central na entrada; purificador na cozinha.

### 13.2 Água quente

- **Solar + bomba de calor + boiler de 600 L de alta pressão**, no espaço técnico (oeste).
- Coletores (~8–10 m²) na laje da garagem, inclinados para o norte, ou na água oeste da nave.
- **Recirculação:** anel passando por todos os banhos e pela cozinha.
- **Distâncias aproximadas do boiler (oeste, y ~22):**

  | Ponto | Distância |
  |---|---|
  | Banhos 3 e 4 | 3–12 m |
  | Lavabo | ~5 m |
  | Banho 2 | ~15 m |
  | **Cozinha (agora leste)** | **~15 m** |
  | Serviço | ~15 m |
  | Banho master | ~20 m |
  | Banho hóspede | ~14 m |
  | **Churrasqueira (agora leste)** | **~22 m** |
  | **Banho piscina** | **~22 m** |

- **Com a troca de alas, o anel cresceu.** Antes a cozinha ficava a ~5 m do boiler. Agora o anel precisa atravessar a nave (sob o radier ou pelo forro) até o leste. **Opção:** um segundo boiler pequeno (100–200 L), com bomba de calor própria, no depósito da churrasqueira, para o bloco leste do fundo.
- Misturador **termostático** em todos os chuveiros.
- **Capacidade:** 3–4 duchas de pressão simultâneas esvaziam 600 L em ~15 min. Se a família toma banho no mesmo horário, subir para 800 L.

### 13.3 Gás

Nenhum. Indução, bomba de calor, carvão. Se mudar de ideia, central de GLP no recuo frontal até 3 m (LC 364, art. 67).

### 13.4 Esgoto

- **Pontos mais distantes da rua:**
  - banho piscina: ~38 m;
  - churrasqueira: ~36 m;
  - oficina: ~41 m.
- Com caimento de 1%, o tubo chega à frente a 0,8–1,0 m de profundidade. **Confirmar com a Saneago a profundidade da rede na rua.** Se for rasa, será preciso **estação elevatória** no fundo.
- O radier elevado de 45 cm ajuda.
- Caixa de gordura na saída da cozinha (agora leste) e na churrasqueira (leste). Podem ser a mesma caixa, porque estão vizinhas, **o que é uma vantagem da troca**.
- Caixa separadora na oficina (tinta e óleo).
- Caixas de inspeção a cada mudança de direção e a cada 25 m.
- **Atenção:** a rede de esgoto passa sob o radier. Toda caixa de inspeção precisa ficar fora da laje ou ter tampa no piso acabado.

### 13.5 Elétrica

- Entrada **trifásica** (Equatorial Goiás). Carga estimada:
  - indução: 7–11 kW;
  - 11–12 aparelhos de ar-condicionado: ~20 kW;
  - carregador de carro elétrico: 7 kW;
  - piscina e bomba de calor: ~8 kW;
  - pressurização e bombas: ~2 kW;
  - forno.
- Quadro geral no técnico (oeste); quadro secundário do lazer na casa de máquinas. **A cozinha leste precisa de quadro próprio ou circuitos longos** (~20 m).
- DR em áreas molhadas e externas; DPS; equipotencialização (piscina obrigatória); aterramento.
- **Fotovoltaico** de 10–12 kWp nas águas leste e oeste da nave, na laje da garagem e nos anexos. A água leste da nave agora cobre também a cozinha, mais área útil para placas.
- **SPDA:** análise de risco (nave a 7 m, pau-ferro acima dos telhados).
- **Torres de tomadas na ilha:** eletroduto pelo radier, deixado antes da concretagem.

### 13.6 Climatização

| Ambiente | Sugestão |
|---|---|
| Quartos 2, 3 e 4 | Split inverter de 9.000–12.000 BTU |
| Quarto master (até 6 m de pé-direito) | 18.000 BTU + ventilador de teto |
| Sala de TV | 24.000–30.000 BTU |
| Estar + jantar + biblioteca (volume contínuo ~650–800 m³) | Duto, VRF ou 3 equipamentos. **Climatizar um volume aberto de ~140 m² com 6 m de pé-direito é caro.** Ver D9 |
| Cozinha | Opcional; integrada ao estar |
| Escritório | 12.000 BTU |
| Quarto hóspede | 12.000 BTU |

- Condensadoras na laje da garagem, longe dos quartos.
- Infraestrutura de cobre, dreno e ponto elétrico de cada aparelho deixada antes do radier e do forro.

### 13.7 Rede, segurança e automação

- Rack 12U no técnico; Cat6 em estrela.
- 6–7 pontos de acesso Wi-Fi: sala de TV, estar, biblioteca, ala oeste, suíte master, escritório/lazer, deck.
- **Portaria:**
  - videoporteiro no portão de pedestres (que não existe na rua: D7);
  - fechadura digital na porta da reentrância;
  - portão da garagem por app.
- CFTV: frente, caminho leste, deck, fundo, jardim oeste.
- **Automação:**
  - cenas de luz;
  - basculantes e persianas com **sensor de chuva**;
  - irrigação por zonas;
  - piscina;
  - recirculação;
  - consumo de energia.
- Som ambiente: sala de TV, estar, deck, churrasqueira.

### 13.8 Piscina

- Filtro, 2 bombas, clorador salino e bomba de calor na casa de máquinas.
- **Aquecer 60–70 m³ por bomba de calor** custa caro em energia. Capa térmica reduz bastante a perda noturna.
- Iluminação em 12 V; volumes da NBR 5410; equipotencialização.

---

## 14. Paisagismo e áreas externas

- **Jardim frontal:** duas árvores, espelho d'água, floreiras, forração. Espécies não definidas. É uma área grande e sem uso (D12).
- **Jardim de inverno leste:** plantas de porte médio, caminho de pedrisco e pisantes, cobertura de vidro sobre o caminho.
- **Reentrância:** pau-ferro, canteiro com barreira de raiz.
- **Jardim do fundo leste:** faixa verde em frente à cozinha, varal, rota de serviço. **Conflito de uso** (R7).
- **Jardim oeste:** serviço, técnico, cisterna. **Precisa de sombra para as janelas oeste:** árvores de porte médio ou trepadeira em pergolado.
- **Fundo do lote:** jardim em torno da raia; casa de máquinas; escada do escritório.
- **Irrigação:** gotejamento e aspersão por zonas, com água de reuso se houver cisterna de chuva.
- **Iluminação externa:**
  - luz rasante na pedra da fachada e no tronco do pau-ferro;
  - balizadores nos caminhos;
  - luz subaquática na piscina e no espelho d'água.

---

## 15. Mobiliário, marcenaria e referências

### 15.1 Peças de Maurício Arruda consideradas

| Peça | Fabricante | Onde |
|---|---|---|
| Poltrona Guaruçá | Lider Interiores | Estar (2 peças) |
| Luminárias Tereza (pendentes de sacola de feira) | Própria (Coletiva) | Ilha da cozinha (3) |
| Espreguiçadeira Quintal | Tidelli | Deck (2) |
| Banco Manguezal | Lider Interiores | Reentrância ou deck (sugestão) |
| Coletiva (cadeira, banco, biombo) | Própria | Escritório ou oficina (sugestão) |
| José (racks de caixote) | Própria | Sala de TV ou oficina (sugestão) |

**Atenção:** Arruda trabalha mais com interiores e reforma. Nenhuma casa nova com arquitetura completa dele foi encontrada. A referência é de linguagem e de peças, não de arquitetura.

### 15.2 Marcenaria prevista

- **Cozinha:**
  - bancada leste (base com gaveteiros);
  - coluna da geladeira + torre quente;
  - ilha com torres de tomadas.
- **Biblioteca:** 8 módulos de estante de 4,30 m de altura + escada em trilho.
- **Quartos:** armários de parede a parede (os banhos com "armário" não substituem o guarda-roupa).
- **Closet master:** completo, com cofre e espelho.
- **Banhos:** gabinetes suspensos; bancada dupla na master.
- **Sala de TV:** rack de 2,20 m; painel de madeira até ~3 m (recomendado).
- **Garagem:** armário de fundo para ferramentas, piscina e jardim.
- **Despensa:** prateleiras do piso ao teto.
- **Rouparia (oeste):** armários; uso a definir.

---

## 16. Desafios e riscos: lista completa

Gravidade: **A** impede o projeto ou custa caro se descoberto tarde; **B** compromete uso ou conforto; **C** é ajuste de detalhe.

### 16.1 Terreno, legislação e viabilidade

| # | Gravidade | Desafio | Consequência | Caminho |
|---|---|---|---|---|
| R1 | **A** | **O terreno não existe.** Todo o projeto assume um lote de 20 × 64 m, plano, com rua ao sul | Num lote real com outra largura, outra orientação ou desnível, boa parte do projeto se refaz | Usar este estudo como programa e critérios na compra do lote: largura ≥ 20 m, rua ao sul ou leste, plano |
| R2 | **A** | **Índices urbanísticos não verificados** (zona, taxa de ocupação, permeabilidade) | Reprovação ou corte de área | Consulta prévia à prefeitura com o lote definido |
| R3 | **A** | **Área 50–80% maior que o pedido** (447 m² úteis contra 250–300 m²) | Custo de obra proporcional. Em 2026, ~R$ 5–8 mil/m² para esse padrão, ou seja, R$ 2,7–4,3 milhões só na casa, sem piscina e terreno (estimativa grosseira, a validar) | Decidir se o programa cabe no orçamento (D1) |

### 16.2 Funcionamento da planta

| # | Gravidade | Desafio | Consequência | Caminho |
|---|---|---|---|---|
| R4 | **B** | **Sala de TV é corredor** dos quartos 2, 3, 4 e master | Quem vai dormir cruza entre sofá e TV; barulho da TV nos quartos | Corredor de 1,20 m junto à ala oeste; porta da master pela reentrância |
| R5 | **B** | **Sem entrada coberta da garagem para a casa** | Chuva no trajeto; compras molhadas | Cobertura de vidro contínua no caminho leste; ou porta da garagem para o corredor dos quartos |
| R6 | **B** | **Rota de serviço passa pela entrada social** (reentrância) | Lixo e compras pela mesma porta das visitas | Aceitar; ou porta de serviço na garagem com caminho próprio |
| R7 | **B** | **Varal no jardim de inverno**, que é o verde de contemplação e a rota de entrada | Roupa à vista da cozinha e de quem chega | Secadora + varal retrátil interno; ou varal atrás de ripado no canto norte do jardim do fundo |
| R8 | **B** | **Estar + biblioteca + cozinha abertos** (~140 m² sem canto fechado) | Som misturado; climatização cara; biblioteca sem silêncio | Porta de correr ou painel deslizante entre o estar e a biblioteca |
| R9 | **B** | **Trilhos embutidos e infraestrutura no radier** | Erro de posição só se corrige quebrando o piso acabado | Projeto de piso com cotas de cada rebaixo; checklist de concretagem |
| R10 | **B** | **Cozinha menor (27 m²) e sem armários superiores** | Pouca guarda | Despensa bem equipada; torre quente; gaveteiros; avaliar janela leste menor para ganhar aéreos |
| R11 | **C** | **Forno longe do cooktop** (~5 m) | Trajeto longo cozinhando | Trocar a torre quente para junto do cooktop (exige mexer na janela) |

### 16.3 Estrutura e construção

| # | Gravidade | Desafio | Consequência | Caminho |
|---|---|---|---|---|
| R12 | **A** | **Estar ↔ biblioteca sem parede em 8 m**, sem viga nem pilar desenhados | A empena e o telhado precisam de apoio | Viga de aço ou concreto ao longo de x = 7, ou pilares; definir com o engenheiro |
| R13 | **B** | **Vidro alto norte da biblioteca encoberto pelo telhado da ala hóspede** | A biblioteca perde a principal entrada de luz natural | Verificar em render; baixar a inclinação do telhado do hóspede, inverter a água dele para o norte, ou subir o vidro |
| R14 | **A** | **Solo de Goiânia pode ser colapsível** | Radier pode recalcar; fissuras no piso polido | Sondagem SPT antes de tudo; fundação definida pelo engenheiro |
| R15 | **B** | **Fumaça da churrasqueira** (chaminé na divisa leste; vento pode trazer fumaça para o deck e o estar) | Fumaça na casa e reclamação do vizinho | Confirmar vento dominante; chaminé alta com chapéu; coifa com exaustor |
| R16 | **B** | **Empenas de 6–7 m** (nave, biblioteca, cozinha) | Carga de vento; fissuras; custo de estrutura | Cálculo estrutural; contraventamento |
| R17 | **B** | **Encontros de telhados com paredes altas** (hóspede/biblioteca, churrasqueira/cozinha, frente/nave) | Infiltração | Rufos, calhas de encosta e detalhe executivo |
| R18 | **B** | **Telha cerâmica a 18°**, no limite mínimo | Infiltração com chuva de vento | Confirmar com o fabricante; manta subcobertura obrigatória |
| R19 | **B** | **Pau-ferro dentro de casa** (15–20 m adulto) | Raiz, folhas nas calhas e no vidro, risco de galho | Barreira de raiz, poda anual, tela nas calhas; avaliar espécie menor |
| R20 | **C** | **Laje da garagem sem acesso desenhado** | Manutenção de condensadoras e placas | Escada marinheiro com guarda-corpo |

### 16.4 Instalações

| # | Gravidade | Desafio | Consequência | Caminho |
|---|---|---|---|---|
| R21 | **A** | **Profundidade da rede de esgoto desconhecida** (fundo a ~40 m) | Pode exigir estação elevatória | Consulta à Saneago |
| R22 | **B** | **Água quente longe da cozinha e do bloco leste** depois da troca | Anel de recirculação longo; perda térmica | Anel bem isolado; ou 2º boiler pequeno no bloco leste do fundo |
| R23 | **B** | **Espaço técnico apertado** (5,74 m²; passagem de 0,90 m) | Manutenção difícil; troca do boiler | Aumentar para 6–8 m² ou usar a rouparia (agora livre) como técnico |
| R24 | **B** | **Bomba de calor sob o beiral** | Recircula ar frio e perde rendimento | Mover para a laje da garagem |
| R25 | **B** | **Basculantes a 4–6 m de altura** | Chuva entra se ficarem abertas | Motor + sensor de chuva + fechamento automático |
| R26 | **C** | **Elemento marrom não identificado** no alto da biblioteca oeste (visto nos renders da antiga cozinha) | Pode ser erro do modelo (beiral atravessando) | Investigar no 3D |

### 16.5 Conforto e privacidade

| # | Gravidade | Desafio | Consequência | Caminho |
|---|---|---|---|---|
| R27 | **B** | **Quarto master exposto ao caminho de entrada** | Falta de privacidade | Blackout motorizado; ripado; vegetação densa |
| R28 | **B** | **Janelas oeste sem proteção** (quartos 3 e 4) | Quartos quentes à tarde | Brise ou veneziana; árvores na faixa oeste |
| R29 | **B** | **Quarto hóspede com janela só para o deck** | Sem privacidade, ruído | Veneziana; aceitar como uso ocasional |
| R30 | **B** | **Acústica dos volumes altos** | Eco | Tapetes, painéis, forro ripado com lã |
| R31 | **C** | **Contraste da faixa leitosa com a TV** | Imagem lavada de dia | Rolô motorizado |
| R32 | **C** | **Brise fixo perpendicular** (cozinha) | Protege pouco do sol baixo da manhã | Brise pivotante motorizado |
| R33 | **C** | **Pendentes com cabo longo** (jantar ~4,5 m; ilha) | Balançam; bloqueiam a vista | Pendente linear ou trilho de spots |

### 16.6 Garagem e acessos

| # | Gravidade | Desafio | Consequência | Caminho |
|---|---|---|---|---|
| R34 | **B** | **Garagem estreita** (7,90 m para 3 carros) | Portas batem; manobra difícil | Alargar para ~8,50 m; ou 2 portões (5,50 + 2,70) |
| R35 | **B** | **Sem portão no alinhamento da rua** | Segurança; videoporteiro sem lugar | Portão social na faixa de pedestres + portão no acesso de veículos |
| R36 | **C** | **Escada do escritório descoberta** | Uso com chuva | Cobertura leve; aceitar |

---

## 17. Dúvidas abertas e decisões pendentes do dono

| # | Pergunta | Por que importa | Recomendação atual |
|---|---|---|---|
| D1 | **O orçamento comporta ~450–490 m² úteis?** O pedido original era de 250–300 m² | Define se o projeto precisa encolher | Ter uma estimativa de custo antes de detalhar mais |
| D2 | **O que era o "hall com 4 slots"?** | Pode ser um pedido de programa que se perdeu | Esclarecer |
| D3 | **Quantas pessoas moram na casa e com que idades?** Há crianças? | Define a segurança da piscina, a acústica dos quartos e o volume de água quente | — |
| D4 | **Já existe um terreno em vista?** | Tudo depende dele (R1) | Usar este estudo como critério de compra |
| D5 | **Forro: claro, escuro ou combinação?** | Luz interna; linguagem | Escuro na biblioteca e nos beirais; claro na nave e na cozinha |
| D6 | **Concreto polido brilhante ou fosco desempenado** (como na referência)? | Escorregamento, manutenção, custo | Fosco |
| D7 | **Portão no alinhamento da rua?** Quer muro e portão na frente, ou frente aberta? | Segurança | Portão social + portão de veículos |
| D8 | **Elevar a casa 45 cm?** (degraus em todas as saídas) | Integração com o jardim, esgoto | Depende da sondagem e da topografia |
| D9 | **Climatizar o salão aberto** (estar + biblioteca + cozinha) ou aceitar ventilação natural com ventiladores? | Custo de instalação e operação | Ventiladores + ar só na sala de TV e nos quartos; ou fechar a biblioteca |
| D10 | **Biblioteca fechada ou aberta para o estar?** | Silêncio, climatização | Painel de correr |
| D11 | **Uso da antiga ala de serviço oeste** (rouparia + depósito 2, ~16 m²)? | Hoje é um espaço sem acesso interno | Virar espaço técnico ampliado (resolve R23), adega, ou home theater fechado ligado à biblioteca |
| D12 | **Uso do jardim frontal** (~145 m² sem uso)? | Área grande, ociosa e mantida | Aceitar como respiro da fachada; ou pomar ou horta |
| D13 | **Indução ou gás** na cozinha? Solar + bomba de calor ou gás na água quente? | Instalações | Indução + solar com bomba de calor |
| D14 | **Gerador ou bypass** para falta de energia na pressurização? | Água na casa sem energia | Bypass para pontos essenciais + nobreak |
| D15 | **Piscina aquecida o ano todo?** | Custo de energia de 60–70 m³ | Bomba de calor + capa térmica; aquecer só no inverno |
| D16 | **Escritório precisa de banheiro?** | Hoje o mais perto é o banho piscina | — |
| D17 | **Espécie do pau-ferro está confirmada?** | Porte de 15–20 m | Avaliar espécie menor, como ipê-de-jardim ou resedá |
| D18 | **Carro elétrico?** | Carregador de 7 kW e trifásico | Deixar infraestrutura |
| D19 | **Placas fotovoltaicas e coletores no telhado aparente** são aceitáveis esteticamente? | Telha cerâmica aparente com placas por cima | Concentrar na laje da garagem e na água oeste da nave |
| D20 | **Corredor dos quartos com porta da master pela reentrância** (resolve R4)? | Circulação íntima | Recomendado |

---

## 18. Incoerências conhecidas entre modelo, editor e documentos

1. **Áreas:**
   - O editor usa retângulos pelos eixos. Exemplos: garagem 40,25 m², espaço técnico 6,16 m², casa de máquinas 7,50 m².
   - O 3D mede a área útil: 39 m², 5,74 m² e 6,85 m².
   - **Vale o 3D.**
2. **`MEMORIAL-DESCRITIVO.md`:**
   - a seção 3 descreve as posições anteriores à troca de alas;
   - as seções 4 e 5 citam "pano de vidro da biblioteca" e "telhado da cozinha" com os nomes antigos.
   
   **Vale este dossiê.**
3. **`PLANEJAMENTO-INSTALACOES-E-AMENIDADES.md`:**
   - descreve cozinha, serviço e churrasqueira a oeste, e biblioteca e hóspede a leste;
   - as distâncias de água quente e a posição das caixas de gordura mudaram (seção 13 deste dossiê).
   
   Os pontos por ambiente continuam válidos; as posições não.
4. **Elevação do radier:** decidida no texto, **não modelada** no 3D.
5. **Forro escuro:** só existe nos renders comparativos. O modelo está com forro claro.
6. **Ilha da cozinha:** no modelo, as torres de tomada aparecem levantadas (abertas).
7. **Alguns nomes no modelo 3D** podem conservar a função antiga. Foram corrigidos os principais (telhados, vidros, vão do estar, janela passa-prato).
8. **Árvores e plantas** do modelo são genéricas. O catálogo não tem a espécie real.
9. **Telhados dos blocos do fundo** (hóspede e churrasqueira) foram mantidos dos estudos anteriores. A direção das águas em relação às divisas precisa ser conferida.

---

## 19. Próximos passos e equipe necessária

### 19.1 Sequência recomendada

1. **Orçamento:** estimativa de custo por m² e decisão sobre a área (D1). Se precisar cortar, cortar antes de detalhar.
2. **Terreno:** definir ou comprar o lote com critérios: ≥ 20 m de frente, rua ao sul ou leste, plano, rede de esgoto com profundidade adequada (R1).
3. **Consulta prévia à prefeitura:** zona, taxa de ocupação, permeabilidade, Anexos VII e XVI (R2).
4. **Levantamento topográfico e sondagem SPT** (R14). Decide fundação e radier elevado (D8).
5. **Consulta à Saneago** (profundidade do esgoto, pressão) e à **Equatorial** (padrão trifásico) (R21).
6. **Resolver as pendências de planta:**
   - circulação íntima (R4/D20);
   - entrada coberta (R5);
   - varal (R7);
   - biblioteca aberta ou fechada (R8/D10);
   - uso da antiga ala de serviço (D11);
   - espaço técnico (R23);
   - vidro da biblioteca (R13);
   - viga estar/biblioteca (R12).
7. **Decisões de linguagem:** forro (D5), piso (D6), caixilho, madeiras, pedra.
8. **Anteprojeto de arquitetura** com cortes, fachadas, cotas e implantação, feito por arquiteto local com registro no CAU.
9. **Projetos complementares:**
   - estrutura e fundação;
   - hidrossanitário (NBR 5626, 8160);
   - elétrico (NBR 5410);
   - SPDA (NBR 5419);
   - climatização;
   - piscina;
   - paisagismo;
   - luminotécnico;
   - automação;
   - **projeto de piso** (juntas e embutidos no radier).
10. **Projeto legal** e aprovação na prefeitura.
11. **Compatibilização** de todos os projetos antes da concretagem do radier. É o ponto de não retorno.

### 19.2 Equipe

| Profissional | Para quê |
|---|---|
| Arquiteto local (CAU) | Anteprojeto, projeto legal, responsabilidade técnica, leitura da lei da zona |
| Engenheiro estrutural | Fundação, radier ou estacas, vigas de aço, empenas, laje da garagem |
| Engenheiro de instalações | Hidráulica pressurizada, água quente, esgoto, elétrica, SPDA |
| Projetista de climatização | Volumes altos, dutos e VRF |
| Empresa de piscina | Raia, aquecimento, casa de máquinas |
| Paisagista | Espécies, pau-ferro, sombra na fachada oeste, irrigação |
| Luminotécnico | Luz em pés-direitos de 6 m, cenas |
| Marceneiro | Cozinha, biblioteca, closets |
| Empresa de piso de concreto | Juntas, polimento, proteção na obra |
| Topógrafo e empresa de sondagem | Antes de tudo |

---

## 20. Histórico de estudos (linha do tempo)

| Estudo | O que mudou |
|---|---|
| 01–08 | Esboços, zoneamento, U, metragens; testes de largura (16 × 60 e 20 × 64); editor de planta |
| 09 | Base adotada (planta C). Sala de 6 × 13 m; cozinha gourmet; trocas lavabo/despensa e banho piscina/banho hóspede. Primeiro modelo 3D |
| 09b | Suíte master com entrada pela reentrância (depois revertido) |
| 09c | Pé-direito duplo integrado; telha cerâmica a 18°; materiais |
| 09h–09k | Fachada frontal fechada; muxarabi; pedra clara 120 × 40; marquise em balanço (depois removida) |
| 09l–09o | Corredor de entrada pelo jardim leste; corredor de 90 cm; beiral de 1,20 m; reentrância coberta de vidro |
| 09p–09s | Biblioteca integrada; vidros; biblioteca social; viga de aço |
| 10 | **Casa recuada 5 m**; garagem fora do recuo; raia de 25 → 22 m; escada do escritório |
| 10b–10d | Biblioteca com pé-direito duplo; escada em L; entrada só pelo leste; jardim frontal com espelho d'água |
| 10e | Garagem fechada, sem marquise |
| 11 | **Troca:** biblioteca no lugar da master, master no lugar da biblioteca e do quarto 2, quarto 2 no lugar do hall. Hall eliminado |
| 11b–11j | Entrada de 1,80 m; TV na parede do quarto 2; biblioteca com vidro e brise; pau-ferro na reentrância; telhados refeitos (nave só a partir da sala; uma água para o leste); clerestório leitoso basculante; tubos de luz; forro claro |
| 11k | Espaço técnico, cisterna e casa de máquinas da piscina |
| 11l | Torres de tomadas na ilha |
| 11m–11o | Cozinha (antiga, oeste): bancada contínua, forro inclinado, gaveteiros, coluna da geladeira, porta do serviço de 90 cm |
| 11p | Radier elevado e concreto polido |
| Referência | Foto com forro de madeira avermelhada; render comparativo do forro escuro (não aplicado) |
| **11q** | **Troca de alas:** cozinha, serviço e despensa para o leste; biblioteca para o oeste; churrasqueira para o leste; hóspede para o oeste |
| **11r** | Coluna da geladeira e torre quente na cozinha leste; planta em PDF |

---

## 21. Arquivos e ferramentas

| Item | Onde |
|---|---|
| Este dossiê | `casa/DOSSIE-COMPLETO-ESTUDO-11r.md` (e `.pdf`) |
| Memorial anterior (parcialmente desatualizado) | `casa/MEMORIAL-DESCRITIVO.md` |
| Planejamento de instalações | `casa/PLANEJAMENTO-INSTALACOES-E-AMENIDADES.md` |
| Histórico detalhado | `casa/RESUMO.md` |
| Legislação | `casa/legislacao-goiania-recuo-garagem.md` |
| Referências de mobiliário | `casa/referencias-mauricio-arruda.md` |
| Planta atual | `casa/estudo-11r-planta.pdf` e `.png` |
| Dados do editor | `casa/estudo-09.json`; editor de planta (versão 30) |
| Modelo 3D | 3D New Era AI, projeto "Casa em U – estudo 09"; câmeras salvas 0–20 |
| Renders | `casa/estudo-*.png` |
