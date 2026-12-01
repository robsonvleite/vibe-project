# Cards MM-01 a MM-04 · Monetização e Ticket

Cada bloco é um card independente. Leia só o bloco do card pedido: do marcador `<!-- card ID -->` até o próximo marcador.

<!-- card MM-01 -->
meta: id=MM-01 | nome=Modelo de Monetização em 30 Dias | termo_original=Money Model | missao=Monetização e Ticket | origem=Alex Hormozi, $100M Money Models (2025) | card_versao=1.0.0

# MM-01 · Modelo de Monetização em 30 Dias (Money Model)

**Use quando:** a aquisição não se paga, falta caixa para anunciar, o negócio vende uma coisa só ou é preciso desenhar a sequência de ofertas de um produto ou serviço.
**Aciona com:** ticket médio, caixa, aumentar faturamento por cliente, upsell, downsell, recorrência, sequência de ofertas, CAC, payback, só vendo uma coisa.

## A ideia em uma linha
Um modelo de monetização é a sequência deliberada de ofertas que um cliente recebe. O objetivo é que o lucro dos primeiros 30 dias pague o custo de conquistar e atender aquele cliente e, no estágio maduro, o de mais clientes.

## Entradas
1. Custo para conquistar um cliente (CAC): mídia, comercial, comissão.
2. Custo para entregar nos primeiros 30 dias.
3. O que o cliente compra hoje nos primeiros 30 dias e quanto paga.
4. Que outros problemas ele tem logo depois de comprar.
5. Ofertas que já existem (inclusive de parceiros).

## Execução
1. **Faça a conta do caixa de 30 dias:** lucro bruto em 30 dias = receita em 30 dias menos custo de entrega em 30 dias. Compare com o CAC. `python3 scripts/calc.py monetizacao caixa30 CAC CUSTO_ENTREGA RECEITA_30D`
   - Abaixo de 1x o CAC: a aquisição não se paga no mês. Crescer depende de caixa externo.
   - Entre 1x e 2x: se paga e sobra.
   - 2x ou mais: um cliente financia a conquista de outros. Aí dá para acelerar mídia.
2. **Classifique o que existe nos 4 tipos de oferta:**
   - **Atração:** transforma desconhecido em cliente (MM-02 a MM-06).
   - **Upsell:** o que você oferece em seguida (MM-07 a MM-10).
   - **Downsell:** o que você oferece depois de um não (MM-11 a MM-13).
   - **Recorrência:** pagamento contínuo por valor contínuo (MM-14 a MM-17).
3. **Monte por estágios, nunca tudo de uma vez:**
   - Estágio 1, conseguir caixa: uma oferta de atração que traz clientes com previsibilidade.
   - Estágio 2, mais caixa: upsell e downsell que elevam o lucro dos 30 dias.
   - Estágio 3, o máximo de caixa: recorrência que estende o valor do cliente.
   Só avance quando o estágio atual estiver confiável, operacional e financeiramente.
4. **Mapeie o próximo problema:** toda solução revela um novo problema. Liste em ordem os problemas que o cliente sente depois da primeira compra. Cada um é uma oferta candidata.
5. **Multiplique formas de oferecer, não produtos:** prefira dez jeitos de vender o mesmo serviço (quantidade, prazo, nível de atenção, forma de pagamento) a criar dez serviços.
6. **Tape buracos com parceiros:** se falta uma oferta, indique o produto de outra empresa com comissão.
7. **Suba o preço por degraus:** a oferta nova nasce barata para juntar clientes e aprender com eles. A cada lote, suba e meça a receita total do lote; no lote em que a receita cair, volte um degrau (adaptação AIL).

## Saída
Conta do caixa de 30 dias com veredito, mapa das ofertas atuais nos 4 tipos, a lacuna mais urgente, a sequência proposta por estágio e a próxima oferta a testar.

## Checagem (check)
- Existe mais de uma oferta na jornada do cliente?
- O lucro de 30 dias foi calculado e comparado com o CAC?
- Cada oferta resolve um problema que o cliente sente naquele momento?
- Há uma resposta pronta para quem diz não à oferta principal?
- A implantação está em um estágio por vez?

## Na agência
- Agência que só vende mensalidade de gestão tem um modelo de uma oferta só. O primeiro mês quase nunca paga a prospecção.
- Sequência típica de agência: diagnóstico pago na entrada, implantação com taxa de setup, mensalidade, e upsells de criativo, landing page, CRM e treinamento comercial do time do cliente.
- Com método próprio, este card é a Escada de Valor vista pelo caixa: cada degrau precisa caber no tempo certo.

## Conecta com
OF-02 (preço por valor), OF-05 (pacote), MM-07 (próxima oferta), MM-11 (resposta ao não), missão RT, Retenção (recorrência que dura).

<!-- card MM-02 -->
meta: id=MM-02 | nome=Ganhe Seu Dinheiro de Volta | termo_original=Win Your Money Back | missao=Monetização e Ticket | origem=Alex Hormozi, $100M Money Models (2025) | card_versao=1.0.0

# MM-02 · Ganhe Seu Dinheiro de Volta (Win Your Money Back)

**Use quando:** o serviço depende do esforço contínuo do cliente para dar resultado, você quer caixa na entrada e quer clientes que executam.
**Aciona com:** oferta de entrada, desafio, cliente não executa, programa com meta, devolução por resultado, crédito.

## A ideia em uma linha
O cliente paga na entrada e recebe o valor de volta, em dinheiro ou crédito, se cumprir ações combinadas, atingir uma meta, ou os dois. Ele aposta em si mesmo, você ganha caixa, compromisso e um caso de sucesso.

## Entradas
1. Preço do programa de entrada.
2. O que os melhores clientes fazem para ter resultado.
3. Meta realista e mensurável para o período.
4. Próxima oferta, mais cara, para onde o crédito pode ir.
5. Taxa de reembolso atual.

## Execução
1. **Escolha o critério:**
   - **Ações:** devolve se o cliente fizer o combinado (comparecer, registrar, entregar tarefas).
   - **Resultado:** devolve se atingir a meta.
   - **Ações e resultado:** os dois. Melhor quando o cliente não tem a habilidade sozinho.
2. **Passe cada critério por três testes (adaptação AIL):**
   - Os seus três clientes de melhor resultado fizeram isso nos primeiros 90 dias?
   - Você confere sem depender da palavra do cliente (painel, CRM, lista de presença)?
   - Gera material que pode virar case, com autorização dele? Depoimento nunca é condição para receber o dinheiro de volta.
3. **Coloque encontros obrigatórios no critério.** Cada check-in ajuda o cliente e é o momento natural da próxima oferta.
4. **Prefira crédito a dinheiro** e aplique o crédito numa oferta maior, diluído no tempo (ex.: crédito de 3 meses vira desconto mensal ao longo de 12). Detalhe em MM-10.
5. **No meio do programa, trate todos como vencedores:** ofereça a próxima etapa já creditando o valor, cumprindo ou não a meta curta. Diminui a ansiedade e aumenta a permanência.
6. **No fim, quem não cumpriu também recebe uma saída honrosa:** crédito para continuar.
7. **Regra de reembolso:** se alguém pedir o dinheiro, devolva. Só use esta oferta se o seu índice de reembolso atual for baixo (referência do autor: abaixo de 5%); senão, conserte a entrega primeiro.

## Saída
Oferta escrita com preço, critério (ações, resultado ou ambos), lista de critérios rastreáveis, calendário de check-ins com a oferta de cada um, regra do crédito e texto do anúncio.

## Checagem (check)
- Existe um critério claro para ganhar o valor de volta?
- Os critérios são fáceis de acompanhar e levam ao resultado?
- Algum critério divulga o negócio de forma honesta?
- Há uma próxima oferta pronta para receber o crédito?
- O índice de reembolso atual permite usar a oferta?

## Na agência
- Exemplo: "Programa 30 dias de agenda cheia para clínicas: R$ 1.500 na entrada. Compareça às 4 reuniões, responda os leads em até 15 minutos e grave um depoimento no fim. Cumpriu, os R$ 1.500 viram crédito na gestão anual."
- O critério "responder lead rápido" resolve o maior motivo de fracasso de campanha: atendimento ruim do cliente.
- Depoimento como critério só vale se o cliente puder dizer a verdade, positiva ou não.

## Conecta com
OF-09 (garantia condicional), MM-10 (crédito na próxima oferta), MM-12 (versão em que se paga só se não cumprir), missão RT, Retenção (primeiros 90 dias).

<!-- card MM-03 -->
meta: id=MM-03 | nome=Sorteio com Prêmio Parcial | termo_original=Giveaways | missao=Monetização e Ticket | origem=Alex Hormozi, $100M Money Models (2025) | card_versao=1.0.0

# MM-03 · Sorteio com Prêmio Parcial (Giveaways)

**Use quando:** você quer muitos leads interessados no seu produto mais caro e consegue entregar uma condição especial para todos os inscritos.
**Aciona com:** sorteio, bolsa, concurso, prêmio, captar leads qualificados, campanha de inscrição.

## A ideia em uma linha
Anuncie a chance de ganhar o seu melhor produto. Um vence o prêmio principal; todos os outros inscritos recebem uma condição real para comprar esse mesmo produto. Quem se inscreveu já mostrou interesse nele.

## Entradas
1. Produto principal (o que você quer que todos comprem) e seu preço real.
2. Condição para os demais: desconto, bônus ou versão ajustada.
3. Capacidade do time para atender os inscritos em poucos dias.
4. Regras legais de sorteio e promoção no seu país.

## Execução
1. **Escolha um prêmio grande de verdade:** o próprio produto principal, com o valor real declarado. Prêmio fraco é a causa número um de sorteio sem inscritos.
2. **Defina a condição dos demais** (o prêmio parcial): desconto, crédito ou bônus sobre o produto principal. Referência do autor: um desconto equivalente a uma fração pequena da margem já cria grande distância entre valor e preço.
3. **Monte a inscrição:** contato com permissão de follow-up e perguntas que qualificam e já alimentam a proposta (ex.: quanto fatura por mês, o que já tentou em marketing, quanto investe hoje). Se quiser, uma ação de qualificação, como assistir a uma aula. Cada pergunta a mais filtra: entra menos gente, e mais pronta.
4. **Coloque prazo:** inscrição aberta por poucos dias ou até um número de inscritos que o time consegue atender. Atualize os inscritos todos os dias com prova e benefícios.
5. **Anuncie o vencedor em público** e contate os demais em particular: todos os inscritos recebem a condição especial, como o regulamento e a divulgação disseram desde o primeiro dia. Ninguém é "selecionado" para ela. Agende conversa.
6. **Dê prazo para usar a condição.** Sem prazo, ninguém resgata.
7. **Tenha downsell:** quem não pode o principal recebe a mesma condição em outro produto.
8. **Dobre a indicação (opcional):** quem indicar um inscrito que vencer também ganha um prêmio.
9. **Cumpra a lei:** alguém precisa ganhar de fato, regras escritas e claras, e consulta jurídica sobre sorteio e promoção comercial.

## Saída
Regulamento resumido, prêmio e valor, condição dos demais, formulário de inscrição com perguntas, calendário de divulgação e prazos, roteiro da conversa de resgate.

## Checagem (check)
- O prêmio é o produto principal com valor real?
- Existe uma condição verdadeira para todos os demais inscritos, dita no regulamento e na divulgação desde o início?
- Há prazo para inscrição e para resgate?
- O time consegue atender os inscritos no prazo?
- O sorteio respeita a regulação local e alguém de fato vence?

## Na agência
- Exemplo: "Concorra a 6 meses de gestão completa para o seu negócio local." Inscrição com diagnóstico curto. Os demais recebem o primeiro mês de setup grátis na contratação até sexta.
- As respostas de elegibilidade viram munição para a proposta personalizada de cada lead.
- No Brasil, sorteio comercial tem regulação própria. Valide o formato antes de anunciar.

## Conecta com
OF-07 (prazos reais), OF-08 (bônus como condição), MM-13 (downsell), missão LD, Aquisição (captação).

<!-- card MM-04 -->
meta: id=MM-04 | nome=Oferta Isca e Premium | termo_original=Decoy Offer | missao=Monetização e Ticket | origem=Alex Hormozi, $100M Money Models (2025) | card_versao=1.0.0

# MM-04 · Oferta Isca e Premium (Decoy Offer)

**Use quando:** os leads estão caros, a oferta direta não atrai e você tem uma versão premium claramente melhor para mostrar lado a lado.
**Aciona com:** oferta gratuita, oferta de entrada barata, isca, lead caro, versão básica e completa, plano gratuito.

## A ideia em uma linha
Anuncie uma versão simples, grátis ou barata. Quando o lead se interessar, mostre ao lado a versão premium, muito mais completa. O contraste faz a premium parecer o caminho óbvio, e quem fica na simples ainda vira cliente para um upgrade depois.

## Entradas
1. Versão premium: componentes, garantia, nível de atenção, preço.
2. O que dá para tirar dela e ainda ser útil (versão isca).
3. Resultado dos sonhos que será anunciado.
4. Taxa de comparecimento atual das reuniões.

## Execução
1. **Monte a versão isca** tirando da premium: menos componentes, menos personalização, sem acompanhamento, sem garantia. Ela precisa funcionar, só que de forma básica.
2. **Monte a premium com o máximo de contraste:** mais entregas, acompanhamento, bônus e garantia (OF-05, OF-08, OF-09). Quanto maior a distância, melhor o negócio percebido.
3. **Anuncie o resultado, não os itens:** "agenda cheia em 30 dias", não a lista de entregáveis. Detalhes ficam para a conversa.
4. **Escolha grátis ou desconto:** grátis traz mais leads; preço simbólico traz menos, mas com mais comparecimento. Comparecimento baixo pede desconto em vez de grátis.
5. **Na conversa, comece pelo objetivo:** pergunte onde ele quer estar em 90 dias. Com o objetivo dito, apresente a premium primeiro, sempre que possível.
6. **Se ele pedir a isca, mostre as duas lado a lado** e compare com o objetivo que ele mesmo disse: o que cada versão entrega até lá. A escolha é dele.
7. **Quem ficar na isca:** entregue bem, surpreenda com um item pequeno da premium e prepare o upgrade (MM-07).

## Saída
Quadro lado a lado (isca e premium) com componentes, garantia e preço, anúncio da oferta isca, pergunta de abertura da conversa e roteiro de apresentação.

## Checagem (check)
- Existe uma versão premium muito superior à isca?
- O anúncio vende o resultado, e não os itens?
- A isca entrega algo útil de verdade?
- O roteiro apresenta a premium primeiro ou lado a lado?
- Há plano de upgrade para quem fica na isca?

## Na agência
- Isca: "diagnóstico gratuito do seu perfil e das suas campanhas, você implementa sozinho". Premium: "implantação completa em 14 dias, campanha no ar, roteiro de atendimento e garantia condicional".
- Isca honesta precisa resolver alguma coisa. Diagnóstico que só mostra problemas sem nenhum caminho é propaganda disfarçada e gasta a confiança.
- Com método próprio, a isca é o primeiro degrau da Escada de Valor e a premium é o Ticket Base.

## Conecta com
OF-03 (contraste de valor), OF-05 (pilha da premium), MM-07 (upgrade), missão LD, Aquisição (iscas).
