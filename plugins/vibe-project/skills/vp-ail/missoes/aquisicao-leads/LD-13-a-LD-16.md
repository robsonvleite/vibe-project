# Cards LD-13 a LD-16 · Aquisição e Leads

Cada bloco é um card independente. Leia só o bloco do card pedido: do marcador `<!-- card ID -->` até o próximo marcador.

<!-- card LD-13 -->
meta: id=LD-13 | nome=Conta da Aquisição | termo_original=LTGP:CAC, Client Financed Acquisition | missao=Aquisição e Leads | origem=Alex Hormozi, $100M Leads (2023); Jay Abraham, Getting Everything You Can Out of All You've Got (2000) | card_versao=1.1.0

# LD-13 · Conta da Aquisição (LTGP:CAC e Client Financed Acquisition)

**Use quando:** saber se a aquisição dá lucro, quanto se pode pagar por cliente, por que falta caixa para escalar, ou decidir se o problema está no anúncio, na venda ou no modelo de negócio.
**Aciona com:** CAC, LTV, LTGP, custo por cliente, anúncio dá lucro, payback, caixa para escalar, culpa do tráfego ou do comercial.

## A ideia em uma linha
Aquisição boa é a que traz mais lucro bruto do que custa. Compare o lucro bruto da vida do cliente com o custo de conquistá-lo, descubra onde está o problema e faça o primeiro mês do cliente pagar a aquisição dele.

## Entradas
1. Preço, custo de entrega e meses médios de permanência (ou número de compras).
2. Tudo que foi gasto para adquirir no período (mídia, salários, comissões, ferramentas, listas) e clientes novos no mesmo período.
3. Lucro bruto que o cliente deixa nos primeiros 30 dias.
4. CAC médio do setor, se conhecido.

## Execução
1. **LTGP = (preço - custo de entrega) × meses ou compras.** A conta é em lucro bruto porque faturamento engana: o que paga mídia, folha e estrutura é o que sobra depois de entregar. `python3 scripts/calc.py aquisicao_leads ltgp PRECO CUSTO COMPRAS`
2. **CAC = gasto total de aquisição ÷ clientes novos.** `python3 scripts/calc.py aquisicao_leads cac GASTO LEADS FECHAMENTO%`
3. **Razão:** `python3 scripts/calc.py aquisicao_leads razao LTGP CAC`. Abaixo de 1, perde dinheiro. Referência do autor: 3:1 como linha de corte, porque é a faixa em que ele viu negócios travados voltarem a crescer. Trate como experiência de campo, não como regra.
4. **Escolha a alavanca:** CAC menor (anúncio e processo melhores) ou LTGP maior (preço, permanência, vendas seguintes). Passado certo ponto, baixar o CAC em R$ 100 dá mais trabalho do que subir o LTGP em R$ 100 (retorno decrescente, observação do autor). Muita agência troca de criativo quando o problema real é um modelo em que o cliente deixa pouco.
5. **Compare com o setor** (referência do autor): CAC até 3x a média do setor, trabalhe o LTGP; acima de 3x, trabalhe a aquisição.
6. **Venda ou anúncio? Uma pergunta:** os leads engajados têm o problema que você resolve e dinheiro para pagar?
   - Não: problema de anúncio ou segmentação.
   - Sim, compram, mas são poucos: falta volume de anúncio.
   - Sim e não compram: problema de venda.
   Diagnóstico antes de qualquer troca de pessoa: cada problema tem um dono diferente.
7. **Aquisição financiada pelo cliente:** se o lucro bruto dos primeiros 30 dias cobre o CAC, o caixa recicla e a verba deixa de ser o limite. A janela é de 30 dias porque é o fôlego que o cartão de crédito dá sem juros (referência do autor). `python3 scripts/calc.py aquisicao_leads cfa CAC LUCRO_30D [LUCRO_EXTRA TAXA%]`
8. **Se não cobre,** some uma venda logo na entrada: implantação, pacote inicial, plano pago antecipado (missão MM). Cada mês a mais no LTGP depois disso é lucro livre.
9. **Gaste o valor permitido de vários jeitos** (Abraham): se o cliente vale muito ao longo do tempo, dá para aceitar a primeira venda no empate. Esse valor que você abre mão pode virar desconto na entrada, comissão maior ao vendedor por cliente novo, o dobro da entrega na primeira compra, um pacote com complementos ou mais verba de mídia e parceiros. Escolha pelo teste, sempre com conta feita e dentro da lei.

## Saída
Tabela: LTGP | CAC | razão | leitura. Alavanca prioritária, diagnóstico venda ou anúncio, situação do caixa em 30 dias e a venda de entrada sugerida.

## Checagem (check)
- O LTGP está calculado com lucro bruto, e não com faturamento?
- O CAC inclui todo custo de aquisição, não só mídia?
- A razão LTGP:CAC foi calculada e comparada a 3:1?
- O diagnóstico venda ou anúncio foi feito antes de trocar alguém?
- O primeiro mês do cliente paga o CAC, ou há plano para isso?

## Na agência
- Mensalidade R$ 2.500, custo de entrega R$ 1.000, cliente fica 8 meses: LTGP de R$ 12.000. Prospecção e eventos de R$ 9.000 para 3 contratos: CAC de R$ 3.000, razão de 4:1.
- Taxa de implantação cobrada na entrada ajuda o primeiro mês a pagar o CAC.
- Cada mês a mais de permanência sobe a razão sem gastar um real em mídia: reduzir churn é alavanca de aquisição.
- No relatório do cliente, mostre LTGP:CAC dele, não só custo por lead. Isso é valor devolvido em linguagem de dono.

## Conecta com
LD-12 (verba e fases), LD-09 e LD-17 (custo de pessoas), OF-02 (preço), missão MM, Monetização (venda de entrada), missão RT, Retenção (LTGP).

<!-- card LD-14 -->
meta: id=LD-14 | nome=Mais, Melhor, Novo | termo_original=More Better New | missao=Aquisição e Leads | origem=Alex Hormozi, $100M Leads (2023) | card_versao=1.0.0

# LD-14 · Mais, Melhor, Novo (More Better New)

**Use quando:** os leads estagnaram, alguém diz que "saturou o mercado", é preciso escalar a aquisição, decidir o que testar ou montar a rotina de testes.
**Aciona com:** escalar aquisição, lead estagnou, saturou o mercado, platô, o que testar, teste A/B, Regra dos 100, gargalo do funil, novo canal.

## A ideia em uma linha
Aumentar leads exige uma de três alavancas, nesta ordem: volume no que já funciona, eficiência no mesmo canal e território novo. Quase nunca o mercado acabou: você está numa fatia pequena dele.

## Entradas
1. Canais em uso e volume diário de cada um.
2. Taxas de cada etapa do funil (ex.: clique para cadastro, cadastro para reunião, reunião para venda).
3. CAC atual e tendência.
4. Plataformas, formatos e atividades do Core Four ainda não usados.

## Execução
1. **Ache a trava do volume** (pergunta do autor): imagine o volume de hoje multiplicado por dez e anote o que quebraria primeiro (agenda, caixa, lista, time, oferta). Essa trava define se o próximo passo é mais ou melhor.
2. **Mais, com a Regra dos 100 (Rule of 100):** a regra do autor é 100 ações primárias por dia, durante 100 dias sem falhar. Traduzida para cada atividade do Core Four:
   - Rede e contato frio: 100 abordagens individuais por dia (no frio, com automação, porque a resposta é menor).
   - Conteúdo: 100 minutos diários de produção e ao menos uma peça publicada todo dia.
   - Anúncio: 100 minutos diários criando peças e 100 dias seguidos no ar com a verba calculada (LD-12), mirando a aquisição financiada pelo cliente (LD-13).
   Dobrar a entrada já aumenta a saída, mesmo sem otimizar nada. Por isso o volume vem antes.
3. **Melhor, no gargalo:** quando o volume quebra (o CAC sobe demais), ache a etapa com a maior queda. Ali está o ponto de maior alavanca: o mesmo ganho de pontos percentuais vale muito mais nessa etapa do que nas outras. `python3 scripts/calc.py aquisicao_leads gargalo PONTOS TAXA% TAXA% TAXA%`
4. **Rotina de teste.** A cadência é do autor: um teste por plataforma por semana, revisto toda segunda, uma variável por vez (senão não se sabe o que causou o resultado nem o efeito em outra etapa). Se o controle vence um mês de desafiantes, mude de gargalo. A ferramenta é da AIL: um log com data | plataforma | etapa | controle | desafiante | taxa antes | taxa depois | decisão. Regra AIL: vencedor só com pelo menos 20 leads por versão; com menos, estenda o teste.
5. **Novo, só quando compensar:** quando o retorno de fazer mais e melhor ficar abaixo do que um lugar novo daria. A ordem do autor vai do mais próximo ao mais distante do que você já domina:
   - outro posicionamento ou formato dentro da plataforma atual;
   - o formato que já funciona levado a outra plataforma;
   - uma atividade do Core Four que você ainda não faz.
   Depois de entrar no novo, volte a escalar com mais e melhor.
6. **Desmonte a Falácia do Tamanho da Torta (Size Of The Pie Fallacy):** um canal, um formato, um público e três concorrentes à vista não são o mercado. Liste as fatias que você não toca.
7. **Insista no que escolheu:** destravar uma fonte nova costuma levar de 3 a 6 meses (referência do autor).

## Saída
Resposta à pergunta dos 10x, cota diária da Regra dos 100, gargalo com números, teste da semana, modelo do log de testes e o próximo "novo" na fila.

## Checagem (check)
- Existe cota diária de ação primária por canal?
- O gargalo foi identificado com números, e não no palpite?
- Roda um teste por vez em cada plataforma?
- Existe log de testes com resultado registrado?
- "Novo" só entrou depois de esgotar mais e melhor?

## Na agência
- Agência local que diz "já falei com todas as clínicas da cidade" falou por um canal, uma vez. A torta é maior.
- Gargalo típico de agência: o lead responde, mas não aceita a reunião. Teste a mensagem de agendamento antes de mexer no anúncio.
- Mostre ao cliente o log de testes da conta dele: prova de método e argumento de renovação.
- Novo, na ordem: do reels para o carrossel, do Instagram para o YouTube Shorts, do conteúdo para o contato frio.

## Conecta com
LD-01 (mapa dos canais), LD-12 e LD-13 (verba e contas), LD-21 (plano diário), LD-04 e LD-09 (volume de contato).

<!-- card LD-15 -->
meta: id=LD-15 | nome=Indicação por Boa Vontade | termo_original=Word of Mouth Goodwill | missao=Aquisição e Leads | origem=Alex Hormozi, $100M Leads (2023) | card_versao=1.0.0

# LD-15 · Indicação por Boa Vontade (Word of Mouth Goodwill)

**Use quando:** os clientes não indicam, a ideia é crescer sem depender de anúncio, o churn come o crescimento, ou é preciso entender por que o boca a boca não acontece.
**Aciona com:** clientes não indicam, boca a boca, crescer por indicação, indicação espontânea, churn alto, cliente satisfeito que não fala de nós.

## A ideia em uma linha
Quando o cliente sente que levou bem mais do que pagou, nasce a boa vontade. Indicação é essa boa vontade transbordando. Ninguém indica serviço apenas correto, e indicação só faz a base crescer quando supera o churn.

## Entradas
1. Clientes ativos, indicações convertidas e cancelamentos no mês.
2. Quem são os clientes de maior resultado e menor churn.
3. Promessas feitas na venda e prazos combinados.
4. Principais reclamações (suporte, pesquisas, avaliações).
5. Próxima oferta disponível para quem já é cliente.

## Execução
1. **Linha de base:** % de indicação e % de churn no mês. `python3 scripts/calc.py aquisicao_leads indicacao ATIVOS INDICACOES CANCELAMENTOS [NOVOS]`. Indicação acima do churn: a base cresce sozinha. Igual: só repõe. Abaixo: anúncio e prospecção apenas tapam o buraco.
2. **Encare o motivo do silêncio:** se o cliente não comenta a agência com ninguém, o serviço é aceitável, mas não marcante. Liste com honestidade o que faria um cliente hesitar em recomendar você a um amigo empresário.
3. **Aumente o valor, não corte o preço.** As seis frentes, ligadas às partes de um anúncio, e o processo de cada uma são do autor (calibrar a promessa pela taxa de fechamento, repetir o que os melhores clientes fazem, marcos curtos com BAMFAM e as 48 horas, correção mensal da reclamação principal). O teste de cada frente é da AIL, com números da carteira:
   - **Chamada → clientes melhores:** compare quem ficou mais de 6 meses com quem saiu antes. Traço presente em 2 de cada 3 que ficaram vira filtro de venda.
   - **Resultado → expectativa:** promessa da proposta contra resultado médio no mês 3. Promessa acima do entregue é dívida de boa vontade.
   - **Probabilidade → mais gente com resultado:** ação presente nos clientes acima da média e ausente nos de baixo vira obrigatória no onboarding e condição de garantia (OF-09).
   - **Tempo → vitórias frequentes:** dias da assinatura à primeira entrega visível e % de reuniões que terminam com a próxima marcada. Prazo com folga (o autor soma 50%).
   - **Esforço → melhoria mensal:** reclamações do mês por tema. A do topo vira o projeto do mês, testada em poucos clientes antes de padronizar.
   - **CTA → próxima compra:** % de clientes com mais de 6 meses que já compraram algo além do plano inicial (missão MM).
4. **Faça o teste da conversa real:** escolha um cliente da carteira e escreva as três frases que ele diria hoje a um colega sobre a agência. Frase neutra ou negativa entra no plano das frentes. O autor propõe um experimento mental mais radical, o do último cliente que restou.
5. **Depois, peça:** a boa vontade abre a porta; o programa de indicação (LD-16) multiplica.

## Saída
Linha de base (indicação e churn), lista das "vergonhas", plano das seis frentes com dono e prazo e as três frases do teste da conversa real.

## Checagem (check)
- As taxas de indicação e de churn estão medidas?
- A venda mira só o perfil que tem resultado?
- As ações dos melhores clientes viraram obrigatórias no onboarding?
- Há vitórias nas primeiras 48 horas e o próximo contato sempre marcado?
- Os prazos prometidos têm folga?
- Existe uma próxima oferta para quem já é cliente?

## Na agência
- Primeiras 48 horas: grupo criado, acessos recebidos, plano da primeira campanha enviado e vídeo de boas-vindas gravado com o nome do cliente.
- Se os clientes que mais crescem respondem o lead em minutos, o roteiro de atendimento vira obrigatório e entra como condição da garantia.
- Com método próprio, as seis frentes desenham os primeiros 90 dias do Cliente dos Sonhos e encurtam o caminho da renovação.

## Conecta com
LD-16 (pedir a indicação), OF-09 (garantia pelas ações certas), OF-03 (valor), missão RT, Retenção, missão MM, Monetização.

<!-- card LD-16 -->
meta: id=LD-16 | nome=Programa de Indicação | termo_original=Ask For Referrals | missao=Aquisição e Leads | origem=Alex Hormozi, $100M Leads (2023); Jay Abraham, Getting Everything You Can Out of All You've Got (2000) | card_versao=1.1.0

# LD-16 · Programa de Indicação (Ask For Referrals)

**Use quando:** é hora de pedir indicação, criar um programa ou campanha de indicação, definir recompensa, ou o cliente está satisfeito e mesmo assim não indica.
**Aciona com:** pedir indicação, programa de indicação, recompensa por indicação, indique um amigo, campanha de indicação, comissão para cliente, vale-presente.

## A ideia em uma linha
Cliente satisfeito raramente indica por conta própria: ele precisa de convite. E o convite funciona quando é montado como oferta, com ganho visível para quem indica e para quem chega. Para o cliente, indicar arrisca a reputação dele com o amigo; o incentivo aumenta o lado bom da balança e a entrega consistente diminui o risco.

## Entradas
1. CAC atual: quanto você já paga por cliente novo.
2. LTGP (LD-13).
3. Momentos de maior satisfação na jornada (primeira vitória, renovação, marco).
4. Ativos que podem virar bônus.
5. Forma de recompensa aceitável: dinheiro, crédito, serviço, status.

## Execução
1. **Defina os 3 componentes (do autor):** quem recebe o incentivo (um lado ou os dois), o que ele recebe (dinheiro, crédito, serviço, status, bônus) e como e quando você pede.
2. **Use o CAC como teto do incentivo.** É um valor que a agência já paga para conquistar cliente; no programa, ele vai para quem já confia em você em vez de ir para a plataforma.
3. **Escolha 1 ou 2 das sete formas do autor.** A coluna de uso é da AIL:
   | Forma | Quando usar na agência | Custo |
   |---|---|---|
   | Um lado | indicação que precisa de empurrão para assinar | 1 CAC |
   | Dois lados | carteira de clientes parecidos entre si | 1 CAC dividido |
   | No ato da compra | onboarding com entusiasmo alto | quase zero |
   | Moeda de negociação | cliente que pede desconto; troca aberta também a quem pagou cheio | o desconto |
   | Evento (1 a 4 semanas) | semana da renovação ou data do setor | prêmio do evento |
   | Programa contínuo | agência com conteúdo e contato frequentes | 1 CAC por cliente |
   | Bônus desbloqueável | cliente que prefere serviço a dinheiro | custo do bônus |
   Em todas, o próprio cliente faz a ponte ao vivo (grupo com os três ou e-mail em cópia). Promessa de resultado melhor "em dupla" só com dado que prove.
4. **Combine formas** (exemplo AIL, moeda de negociação mais programa contínuo): toda proposta traz a linha "cada apresentação que virar contrato vale um mês de gestão com 50% de abatimento", e o relatório mensal repete a regra no rodapé.
5. **Peça na hora certa:** logo após uma vitória (LD-15) e no fechamento.
6. **Regras verdadeiras e escritas** (adaptação AIL): valor real do vale, prazo cumprido, pagamento em dia. Pela LGPD, o cliente apresenta o amigo; você não coleta dados de terceiros sem permissão nem usa truque para conseguir nomes.
7. **Sistema formal e múltiplo** (Abraham): rode de 4 a 5 rotinas ao mesmo tempo. Peça também a ex-clientes, parceiros e leads que não fecharam. Descreva o perfil exato e use gatilhos de momento (abriu empresa, nova unidade); mostre uma lista do perfil e pergunte quem ele conhece. Ofereça ao indicado uma conversa sem compromisso, para o cliente indicar por cuidado com o amigo (PS-21).

## Saída
Programa com nome (OF-10), incentivo dentro do teto do CAC, formas escolhidas, momento e frase do pedido, regras escritas.

## Checagem (check)
- Existe um pedido explícito de indicação?
- O incentivo cabe dentro do CAC atual?
- O ganho de quem indica ou de quem chega está claro?
- O pedido acontece numa vitória ou no fechamento?
- A apresentação é feita pelo próprio cliente?
- As regras são verdadeiras e estão escritas?

## Na agência
- **Pedido após vitória:** "Que bom que a agenda lotou em março! Você conhece outro dono de clínica passando pelo que você passava em janeiro? Se ele fechar, você ganha um mês de gestão e ele entra sem taxa de implantação."
- **Moeda de negociação:** "Desconto na mensalidade eu não faço, porque ele sai do tempo da equipe na sua conta. O que posso fazer: cada dono de clínica que você apresentar e fechar vale 10% de abatimento na sua mensalidade por seis meses."
- **Bônus desbloqueável:** auditoria trimestral extra ou um pacote de criativos para quem fizer uma indicação que vire reunião. Depoimento é sempre opcional.
- **Evento:** "Mês do Colega Indicado" na semana da renovação, quando a boa vontade está alta.

## Conecta com
LD-15 (boa vontade antes do pedido), OF-08 (bônus), OF-10 (nome do programa), LD-19 (quando o indicador vira parceiro).
