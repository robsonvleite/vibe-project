# Cards OF-01 a OF-04 · Oferta e Preço

Cada bloco é um card independente. Leia só o bloco do card pedido: do marcador `<!-- card ID -->` até o próximo marcador.

<!-- card OF-01 -->
meta: id=OF-01 | nome=Mercado Faminto | termo_original=Starving Crowd | missao=Oferta e Preço | origem=Alex Hormozi, $100M Offers (2021) | card_versao=1.0.0

# OF-01 · Mercado Faminto (Starving Crowd)

**Use quando:** escolher ou validar um nicho, comparar dois públicos, entender por que uma oferta boa não vende, ou antes de montar uma oferta do zero.
**Aciona com:** qual nicho, para quem vender, escolher mercado, nichar, público certo, oferta boa que não vende.

## A ideia em uma linha
Mercado vem antes de oferta, e oferta vem antes de habilidade de venda. Um público com dor forte, dinheiro, fácil de achar e em crescimento compra até de quem vende mal. Um mercado ruim derruba até a melhor oferta.

## Entradas
1. O público ou nicho candidato (um ou mais para comparar).
2. A dor principal que você resolve para ele.
3. Quanto esse público fatura ou ganha, e quanto já gasta com soluções parecidas.
4. Onde ele se reúne (associações, grupos, eventos, perfis, listas).
5. Se o segmento está crescendo, estável ou encolhendo.

## Execução
1. Dê nota de 0 a 3 para cada um dos 4 sinais (adaptação AIL):
   - **Dor forte:** a pessoa precisa, não só quer. 3 = dor diária que custa dinheiro ou status.
   - **Poder de compra:** tem dinheiro ou acesso a ele no preço que você precisa cobrar.
   - **Fácil de alcançar:** existe lugar onde esse público está junto e pode ser segmentado.
   - **Em crescimento:** o segmento ganha gente e dinheiro, não perde.
2. Aplique o veto: nota 0 em poder de compra ou mercado encolhendo reprova o nicho, por melhor que seja o resto.
3. Some as notas (máximo 12). Compare candidatos. Abaixo de 8, procure um subgrupo mais específico dentro do mesmo mercado.
4. Faça a escada de especificidade: escreva a mesma promessa em 3 níveis, do genérico ao hiperespecífico (tipo de cliente + situação + resultado). Mostre como o preço aceitável sobe a cada nível.
5. Defina o nicho em uma frase: "Eu resolvo [problema] para [quem, bem específico] de um jeito [diferente]."
6. Registre a regra do compromisso: escolheu, fica. Trocar de nicho a cada tentativa zera o aprendizado. Quem trava num mercado normal quase sempre precisa de oferta melhor, não de outro nicho.

## Saída
Tabela de notas por nicho com veto marcado, nicho recomendado, frase de posicionamento e a escada de especificidade com faixa de preço por nível.

## Checagem (check)
- O público tem dinheiro para pagar o preço que a oferta precisa?
- A dor é necessidade urgente, e não desejo vago?
- Dá para alcançar esse público com segmentação, lista ou comunidade?
- O segmento está estável ou crescendo?
- A promessa fala com um tipo específico de cliente, e não com "pequenas empresas"?

## Na agência
- "Tráfego para negócios locais" é commodity. "Agenda cheia para clínicas de estética de bairro em 30 dias" já cobra mais com o mesmo serviço.
- Teste rápido do poder de compra: o cliente consegue investir em mídia além da sua mensalidade? Se não, o resultado não vem e o churn chega.
- Nichos com associação, feira e grupo próprio (odontologia, revenda de carros, academias) baixam o custo de prospecção.
- Com método próprio, este card alimenta o Cliente dos Sonhos.

## Conecta com
OF-02 (nicho específico sustenta preço premium), OF-04 (as dores do nicho viram o mapa da oferta), OF-10 (o avatar entra no nome).

<!-- card OF-02 -->
meta: id=OF-02 | nome=Preço Premium | termo_original=Charge What It's Worth | missao=Oferta e Preço | origem=Alex Hormozi, $100M Offers (2021) | card_versao=1.0.0

# OF-02 · Preço Premium (Charge What It's Worth)

**Use quando:** definir preço, subir preço, sair da guerra de preço, responder pedido de desconto ou justificar um ticket alto.
**Aciona com:** quanto cobrar, precificar, subir preço, cobrar mais, desconto, concorrente mais barato, preço de mercado.

## A ideia em uma linha
Quem copia o preço médio do mercado vira commodity e compete por centavos. Suba o valor primeiro e cobre caro depois, de modo que o cliente ainda leve muito mais do que paga.

## Entradas
1. Preço atual e custo direto de entregar um cliente (horas, ferramentas, equipe).
2. **Valor devolvido por mês:** quanto o cliente ganha por causa do serviço (receita nova gerada + economia gerada). Se a pessoa não sabe, monte com ela: resultados por mês × ticket do cliente final.
3. Tempo médio que o cliente fica.
4. Preço dos concorrentes e como eles se apresentam.
5. Índice de valor da OF-03, se já foi feito.

## Execução
1. **Diagnostique a comoditização:** o cliente consegue comparar sua oferta item a item com outra? Se sim, a compra é decidida por preço. Saída: oferta única (OF-05) antes de mexer no número.
2. **Detecte o preço copiado:** se o preço nasceu de "olhar o mercado, tirar a média e ficar um pouco abaixo", registre o problema. Ser o segundo mais barato não traz vantagem nenhuma.
3. **Calcule a margem real:** lucro bruto = preço menos custo direto. Valor do cliente (LTV) = lucro bruto mensal × meses de permanência. `python3 scripts/calc.py oferta ltv PRECO MARGEM% MESES`
4. **Calcule o preço justo pela régua de valor devolvido** (adaptação AIL, a mesma régua do diagnóstico da vp-checkup): o cliente precisa ganhar **pelo menos 3x** o que paga.
   - Preço justo = valor devolvido por mês ÷ 3, arredondado para múltiplo de 50.
   - `python3 scripts/calc.py oferta preco VALOR_DEVOLVIDO_MES PRECO_ATUAL`
   - Sem o valor devolvido: mostre a fórmula com variáveis e peça os dois números que faltam (resultados por mês e ticket do cliente final). Nunca estime esse ganho sozinho.
5. **Leia o resultado em dois regimes:**
   - **Preço justo acima do atual:** preço desancorado do valor. Recomende subir até o preço justo, depois de o valor estar visível na proposta.
   - **Preço justo igual ou abaixo do atual:** não é para baixar. O problema é valor sem prova ou entrega fraca. Vá para OF-03 e meça o resultado antes de discutir preço.
6. **Sustente a decisão com o ciclo virtuoso:** preço alto gera mais compromisso do cliente, mais resultado, clientes melhores e margem para entregar mais. Preço baixo faz o inverso em todos os pontos.
7. **Defina a regra do desconto:** nunca desconto no produto principal. Quando o cliente travar, acrescente valor (OF-08) ou ajuste a forma de pagamento.
8. **Planeje o aumento:** avise a base e o funil antes de subir. O aviso vira urgência real (OF-07).
9. **Efeito multiplicador (só com números reais):** oferta melhor mexe ao mesmo tempo em resposta, conversão e preço. Se a pessoa tiver as taxas de antes e depois de um teste, `python3 scripts/calc.py oferta impacto FATOR_RESP FATOR_CONV FATOR_PRECO`. Sem dados, explique o conceito e não calcule.

## Saída
Tabela com custo, margem, LTV, valor devolvido, múltiplo atual e preço justo. Regime (subir ou provar valor). Frase de ancoragem para a proposta: "você ganha [valor devolvido] por mês e investe [preço]". Regra de desconto e plano de aumento.

## Checagem (check)
- O preço foi definido pelo valor entregue, e não pela média do mercado?
- A oferta é impossível de comparar item a item com a do concorrente?
- O cliente ganha pelo menos 3x o que paga, e isso aparece na proposta?
- Existe regra clara de nunca dar desconto no principal?
- A margem permite entregar uma experiência excepcional?

## Na agência
- Mensalidade de gestão "igual à dos outros" é o retrato da commodity. Mude o que é vendido (resultado, prazo, garantia), não só o número.
- Agência barata atrai o cliente que mais exige, menos executa e cancela primeiro. Preço também filtra churn.
- Desconto ensina o cliente que seu preço é negociável. Bônus mantém o preço e aumenta o valor.
- Com método próprio, ligue à Escada de Valor: cada degrau tem seu preço justo pela mesma régua.

## Conecta com
OF-03 (valor antes do preço), OF-05 (pacote que justifica o ticket), OF-07 (aumento de preço como urgência), OF-08 (bônus no lugar do desconto).

<!-- card OF-03 -->
meta: id=OF-03 | nome=Equação de Valor | termo_original=Value Equation | missao=Oferta e Preço | origem=Alex Hormozi, $100M Offers (2021) | card_versao=1.0.0

# OF-03 · Equação de Valor (Value Equation)

**Use quando:** precisar decidir preço, entender por que a oferta não vende, responder "está caro" ou escolher onde investir para a oferta valer mais.
**Aciona com:** precificar, quanto cobrar, está caro, oferta fraca, valor percebido, não converte, melhorar oferta.

## A ideia em uma linha
O valor percebido sobe com o resultado prometido e com a certeza de que ele vai acontecer, e cai com a espera e com o esforço exigido. Preço só sobe depois que o valor sobe.

## Entradas
1. **Resultado dos sonhos:** o que o cliente quer viver no fim. O destino, não o meio.
2. **Probabilidade percebida:** que prova existe (cases, números, experiência, garantia).
3. **Tempo:** quanto falta para a primeira vitória e para o resultado final.
4. **Esforço e sacrifício:** o que o cliente precisa fazer, aprender, pagar por fora ou abrir mão.
5. Preço atual, se houver.

## Execução
1. Dê nota de 1 a 10 para cada alavanca, do ponto de vista do cliente (adaptação AIL). Resultado e Probabilidade: 10 = máximo. Tempo e Esforço: 10 = muito demorado, muito trabalhoso. Se as notas forem suas, e não da pessoa, apresente como estimativa e peça que ela corrija.
2. Calcule o índice: (Resultado × Probabilidade) ÷ (Tempo × Esforço). `python3 scripts/calc.py oferta valor R P T E`. O índice só compara versões da mesma oferta. Não é nota absoluta, e nunca vire a diferença em promessa ("seu valor vai multiplicar por X").
3. Aponte a alavanca que mais derruba o índice. Em empate, e na dúvida, priorize Tempo e Esforço: prometer mais é fácil e todo concorrente faz; cortar espera e trabalho é o que diferencia.
4. Gere 3 ações concretas para cada alavanca fraca:
   - **Resultado:** descreva o destino e o ganho de status que o cliente terá diante dos outros.
   - **Probabilidade:** prova do mesmo nicho, processo mostrado, garantia condicional (OF-09).
   - **Tempo:** vitória rápida nos primeiros dias, marcos visíveis no caminho, progresso mostrado.
   - **Esforço:** fazer por ele ou com ele, modelos prontos, ferramenta no lugar de aula.
5. Teste soluções psicológicas além das lógicas: às vezes mostrar o progresso vale mais do que acelerar a entrega.
6. Lembre que só conta o que o cliente percebe. Toda melhoria precisa aparecer na proposta, na página e no onboarding.
7. Recalcule com as ações aplicadas e mostre antes e depois.
8. Só então sugira o preço, levando para OF-02.

## Saída
Tabela: alavanca | nota hoje | ações | nota depois. Índice antes e depois. Alavanca prioritária. Preço sugerido (via OF-02) e próxima ação.

## Checagem (check)
- O resultado prometido é o destino do cliente, e não a lista de tarefas do serviço?
- Há prova específica para este tipo de cliente?
- O resultado e o prazo prometidos são reais para este tipo de cliente, e a agência consegue mostrar de onde vêm?
- Existe uma vitória rápida nos primeiros 7 a 14 dias?
- O que o cliente precisa fazer está claro e reduzido ao mínimo?
- Cada melhoria aparece na comunicação, e não só na operação?

## Na agência
- Agência vende "gestão de tráfego" (o meio). O cliente compra agenda cheia ou faturamento (o destino). Venda o destino.
- Tempo é o maior inimigo do churn: o cliente compra o resultado de seis meses, mas só fica se vir progresso no primeiro mês. Coloque a primeira vitória dentro do onboarding.
- Cada tarefa do cliente (mandar acesso, aprovar criativo, responder lead) é sacrifício. Assuma o que puder.
- Com método próprio, ligue ao Cliente dos Sonhos e ao valor devolvido.

## Conecta com
OF-02 (preço depois do valor), OF-05 (entregáveis que cortam tempo e esforço), OF-09 (garantia sobe a probabilidade).

<!-- card OF-04 -->
meta: id=OF-04 | nome=Mapa Problema-Solução | termo_original=Grand Slam Offer (steps 1-3) | missao=Oferta e Preço | origem=Alex Hormozi, $100M Offers (2021) | card_versao=1.0.0

# OF-04 · Mapa Problema-Solução (Grand Slam Offer, passos 1 a 3)

**Use quando:** criar uma oferta do zero, reformular um serviço que virou commodity ou mapear todas as objeções de compra.
**Aciona com:** criar oferta, montar oferta, oferta irresistível, pacote, proposta de valor, objeções do cliente, o que incluir.

## A ideia em uma linha
Uma oferta irresistível nasce de listar todos os obstáculos que o cliente vai enfrentar no caminho até o resultado e transformar cada um em solução. Basta um obstáculo sem resposta para a venda não acontecer.

## Entradas
1. Quem é o cliente (nicho da OF-01).
2. O resultado final que ele quer.
3. As etapas que ele precisa atravessar para chegar lá, na ordem em que acontecem.
4. Objeções e dúvidas que aparecem nas conversas de venda.

## Execução
1. **Defina o resultado dos sonhos.** Escreva o destino, não o veículo: o que o cliente vai viver e sentir quando chegar. Se possível, com prazo.
2. **Liste as etapas.** O que o cliente precisa fazer antes, durante e depois de usar o seu serviço. Pense também no "próximo problema" que surge logo depois de cada etapa resolvida.
3. **Liste os obstáculos de cada etapa.** Para cada uma, pergunte pelos 4 medos ligados à Equação de Valor (OF-03):
   - **Não vale o dinheiro** (resultado).
   - **Não vai funcionar para mim**, não vou conseguir manter, algo de fora vai atrapalhar (probabilidade).
   - **Vai ser difícil**, confuso, chato (esforço).
   - **Vai demorar**, não tenho tempo, não encaixa na rotina (tempo).
   Quanto mais obstáculos, melhor: cada um é uma oportunidade de valor.
4. **Converta cada obstáculo em solução.** Inverta a frase e comece com "Como": "não tenho tempo para gravar vídeo" vira "Como ter conteúdo da semana gravado em 1 hora".
5. **Agrupe soluções repetidas** e marque as que mais aparecem nas objeções reais.
6. Leve a lista para OF-05, que define como entregar cada solução e monta o pacote.

## Saída
Resultado dos sonhos em uma frase. Tabela: etapa | obstáculo | medo (resultado, probabilidade, esforço ou tempo) | solução "Como...". Destaque das 5 objeções mais frequentes.

## Checagem (check)
- A oferta promete o destino, e não a lista de tarefas?
- Cada etapa do caminho do cliente tem seus obstáculos mapeados?
- Os 4 medos foram considerados em cada etapa?
- Toda objeção comum de venda tem uma solução dentro da oferta?
- Existe resposta para o "próximo problema" depois do resultado inicial?

## Na agência
- Etapas típicas de um cliente de tráfego: aprovar verba, produzir criativo, receber lead, atender rápido, converter, medir. Os obstáculos estão em todas, não só no anúncio.
- A objeção "meu time não atende o lead direito" mata mais contratos do que "anúncio caro". Ela também precisa de solução na oferta (roteiro, treinamento, automação).
- Liste as objeções das últimas 10 reuniões de venda perdidas. É a matéria-prima mais barata que existe.

## Conecta com
OF-03 (os 4 medos), OF-05 (como entregar e empilhar), OF-08 (soluções de destaque viram bônus).
