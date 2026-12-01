# Cards RT-01 a RT-04 · Retenção e Receita Recorrente

Cada bloco é um card independente. Leia só o bloco do card pedido: do marcador `<!-- card ID -->` até o próximo marcador.

<!-- card RT-01 -->
meta: id=RT-01 | nome=Gravata da Receita | termo_original=Bowtie | missao=Retenção e Receita Recorrente | origem=Jacco van der Kooij, Revenue Architecture (2023) | card_versao=1.0.0

# RT-01 · Gravata da Receita (Bowtie)

**Use quando:** precisar mapear a jornada do cliente além da assinatura, o churn está alto, venda e CS falam línguas diferentes ou a reunião de resultados só discute venda nova.
**Aciona com:** jornada do cliente, funil, pós-venda, churn, onboarding, renovação, CS, gravata, bowtie, alinhar comercial e operação.

## A ideia em uma linha
O funil clássico para no contrato assinado, mas a receita que se repete só nasce depois dele. A gravata dá o mesmo peso ao lado da promessa (aquisição) e ao lado da entrega (retenção e expansão), e o impacto no cliente costura os dois.

## Entradas
1. Etapas atuais do funil e do pós-venda, com os nomes que o time usa.
2. Quem responde por cada etapa hoje.
3. O que é medido em cada etapa.
4. Qual impacto foi prometido na venda e para quando.
5. Ticket, prazo do contrato e taxa de cancelamento, se houver.

## Execução
1. **Desenhe as 7 etapas:** Consciência (o cliente percebe o problema), Educação (entende os caminhos), Seleção (escolhe quem resolve), Compromisso Mútuo (a assinatura vira acordo de mão dupla: a agência garante a entrega, o cliente garante pagamento e participação), Onboarding (até o primeiro impacto), Adoção (impacto recorrente, que para você é retenção) e Expansão (impacto máximo).
2. **Insira a Priorização** entre Educação e Seleção: antes de gastar o recurso mais caro (reunião longa, proposta sob medida, diagnóstico gratuito), confirme que o impacto é prioridade para o cliente agora.
3. **Separe os domínios:** à esquerda, o domínio do valor (promessa de impacto futuro). À direita, o domínio do impacto (a promessa cumprida e medida).
4. **Dê um dono e um critério de saída** para cada etapa: o que precisa ser verdade para o cliente avançar.
5. **Percorra de trás para frente:** o cliente usa o que contratou? Já teve o primeiro impacto? Que impacto foi combinado na assinatura, e para quando? A primeira resposta "não" mostra onde a receita vaza.
6. **Meça os vícios do funil antigo.** Os vícios são do autor (funil que ignora a receita recorrente, foco só em fechar, crença em funil linear, ausência de circuito de volta); a medida é da AIL: % da reunião de resultados gasta com pós-venda; % do bônus do time ligado a permanência; quantos aprendizados de clientes ativos chegaram ao comercial no último mês; e, na última queda de receita, se a primeira ação foi comprar lead. Número perto de zero nos três primeiros, ou "sim" no último, é o que corrigir.
7. **Troque a linguagem:** "fechado/ganho" vira "compromisso". Cliente certo é o que expande, não só o que não cancela.
8. **Equilibre a pauta:** na reunião de resultados, reserve pelo menos metade do tempo para o lado direito (adaptação AIL).

## Saída
Desenho da gravata com as 7 etapas, dono, critério de saída e métrica de cada uma. Impacto combinado por cliente. O maior vazamento encontrado no passo 5 e as 3 correções em ordem.

## Checagem (check)
- Existe um mapa da jornada que vai além da assinatura até a expansão?
- Cada etapa tem dono e critério de saída escritos?
- O impacto prometido e o prazo ficam registrados no compromisso?
- Há uma medida de primeiro impacto e de impacto recorrente?
- A reunião de resultados dá peso igual à retenção e à expansão?
- A definição de cliente certo considera quem expande?

## Na agência
- Agência de tráfego para clínicas: Consciência (dono vê agenda vazia), Educação (conteúdo, aula), Priorização (diagnóstico confirma impacto e prazo), Seleção (proposta), Compromisso (contrato com o impacto escrito), Onboarding (acessos, campanha no ar, primeiro paciente vindo do anúncio), Adoção (rotina de atendimento dos leads, relatório), Expansão (nova unidade, novo serviço).
- Churn duas vezes acima do saudável quase sempre aparece no passo 5: ninguém sabe dizer qual impacto foi combinado, então ninguém consegue provar que entregou.
- Com método próprio, o lado direito é onde o valor devolvido aparece e onde os primeiros 90 dias decidem a renovação.

## Conecta com
RT-04 (onboarding até o primeiro impacto), RT-10 (métricas de cada etapa), RT-09 (circuitos que fecham a gravata), RT-18 (SPICED como linguagem comum), OF-03 (o valor percebido é a promessa do lado esquerdo).

<!-- card RT-02 -->
meta: id=RT-02 | nome=Três Fontes de Crescimento | termo_original=First Principles of Recurring Revenue | missao=Retenção e Receita Recorrente | origem=Jacco van der Kooij, Revenue Architecture (2023) | card_versao=1.0.0

# RT-02 · Três Fontes de Crescimento (First Principles of Recurring Revenue)

**Use quando:** precisar entender de onde vem o crescimento, o faturamento parou de subir, a vontade é contratar mais vendedor ou comprar mais lead, ou é hora de decidir onde investir o próximo real.
**Aciona com:** crescimento travou, de onde vem a receita, contratar vendedor, investir em aquisição ou retenção, taxa de crescimento caindo.

## A ideia em uma linha
Receita recorrente cresce por três fontes: aquisição (cliente novo), retenção (cliente que fica) e expansão (cliente que compra mais). No começo a aquisição puxa. Depois, retenção e expansão viram o motor, porque são fruto do impacto entregue.

## Entradas
1. Receita mensal dos últimos 12 meses (trimestral, se o contrato é longo).
2. Em cada período: receita de clientes novos, receita mantida da base e aumento vindo da base (serviço extra, unidade nova, reajuste).
3. Planos atuais de investimento (contratação, mídia, ferramentas).

## Execução
1. **Separe a receita nas três fontes** por período. Rode `python3 scripts/calc.py retencao_cs fontes AQ1/AQ2/... RET1/RET2/... EXP1/EXP2/...` para ver o peso de cada uma e em que período a retenção e a expansão passaram a aquisição.
2. **Leia peso e direção de cada fonte.** O autor usa um gráfico com tendência por fonte; a AIL usa o script: percentual de cada fonte no último período e variação média por período. Peso alto com variação negativa é o vazamento a atacar primeiro.
3. **Regra da perda (AIL):** se a receita perdida da base supera a nova em 2 de cada 3 períodos, a próxima contratação vai para onboarding e CS, não para venda. Expansão parada por 3 períodos pede o degrau seguinte (RT-07).
4. **Aplique os cinco princípios** antes de decidir:
   - base maior derruba o percentual de crescimento mesmo com o mesmo ganho em reais (efeito denominador), e isso não é sinal de piora;
   - passado certo porte, o motor muda de lado: retenção e expansão passam a puxar;
   - cliente recorrente dá lucro em parcelas, que engordam com os anos, e não no mês da venda;
   - no modelo de assinatura, o risco de o resultado não aparecer sai das costas do cliente e passa para as de quem vende;
   - a mensalidade só se repete enquanto o impacto se repete.
5. **Meça direito a taxa:** `crescimento INICIO FIM PERIODOS` dá a taxa total e a composta por período. Mostre o efeito denominador aos sócios antes que vire pânico.
6. **Evite os três erros da desaceleração (do autor):** adiar a virada de foco para a base (ela envolve entrega, produto e time, e leva meses, então comece quando a retenção encostar na aquisição); reagir à queda contratando mais vendedor, o que encarece a aquisição justo quando ela rende menos; e culpar o líder comercial, trocando de gestor a cada trimestre fraco.
7. **Não coloque o vendedor de aquisição para cuidar de renovação e expansão por padrão:** custa mais e ele tende a priorizar a venda fácil na base.
8. **Decida o investimento pela fonte:** a próxima contratação vai para a fonte que mais pesa ou que mais vaza (adaptação AIL).

## Saída
Tabela das três fontes por período com o percentual de cada uma, o estágio atual (aquisição domina, retenção puxa, expansão supera aquisição, vida longa do cliente gera lucro), peso e direção de cada fonte e a decisão de investimento.

## Checagem (check)
- A receita está separada em aquisição, retenção e expansão?
- Há pelo menos 12 meses analisados, com peso e variação de cada fonte?
- O time sabe em que ponto a retenção passou ou vai passar a aquisição?
- O investimento em retenção acompanha o peso que ela já tem na receita?
- A queda na taxa de crescimento foi lida considerando o efeito denominador?

## Na agência
- Agência com 30 clientes de mensalidade: se a maior parte do faturamento do mês vem de quem já era cliente, perder dois clientes por mês apaga o resultado do vendedor novo. Retenção vira prioridade antes de contratação.
- Expansão em agência: novo canal (Google além de Meta), nova unidade do cliente, CRM, landing page, reajuste anual justificado por impacto.
- O muro de janeiro aparece como queda brusca na coluna de retenção: a aquisição passa o ano correndo para empatar.
- Com método próprio, a Escada de Valor é o mapa da expansão: cada degrau é receita da fonte três.

## Conecta com
RT-08 (GRR e NRR medem retenção e expansão), RT-07 (como expandir), RT-11 (fórmula da aquisição), RT-15 (fases de maturidade), missão MM, Monetização (aumento de ticket na base).

<!-- card RT-03 -->
meta: id=RT-03 | nome=Modelo de Receita e Prazo de Contrato | termo_original=Revenue Model | missao=Retenção e Receita Recorrente | origem=Jacco van der Kooij, Revenue Architecture (2023) | card_versao=1.0.0

# RT-03 · Modelo de Receita e Prazo de Contrato (Revenue Model)

**Use quando:** escolher entre projeto, mensalidade, contrato anual ou cobrança por resultado, definir prazo e regras de cancelamento, o plano mensal cancela demais ou a receita chamada de recorrente é, na verdade, avulsa.
**Aciona com:** mensal ou anual, fidelidade, contrato, cobrança por resultado, setup, projeto, reajuste, cancelamento, reembolso, receita recorrente.

## A ideia em uma linha
Cada forma de cobrar muda quem carrega o risco e quem faz o trabalho de chegar ao resultado. Quanto mais a cobrança depende do período de uso ou do resultado, mais a receita depende de impacto entregue de forma contínua.

## Entradas
1. Formas de cobrança atuais: projeto, setup, mensalidade, anual, por resultado.
2. Prazo de contrato e churn por tipo de contrato.
3. Política de cancelamento, reembolso e reajuste.
4. Investimento de onboarding dos dois lados (horas, acessos, treinamento).

## Execução
1. **Posicione cada oferta no arco:** Posse (paga antes e leva: site, identidade visual; o cliente se vira para ter resultado), Assinatura (paga pelo período: mensal, anual, plurianual) e Consumo (paga por uso, por ação ou por resultado: por lead, por venda).
2. **Liste as responsabilidades:** entregar, fazer funcionar, usar, obter resultado. Quanto mais à direita no arco, mais delas são suas. Precifique e opere de acordo.
3. **Separe valor de impacto:** valor é a promessa; impacto é a promessa cumprida e medida. O cliente compra pelo valor e renova pelo impacto.
4. **Escolha o prazo** sabendo por que o mensal retém menos (quatro razões do autor): quem paga mês a mês se envolve menos; paga mais caro por mês, então cobra resultado com mais rigor; decidiu com menos cuidado; e sai com um aviso. Contrato anual pede qualificação melhor antes. Plurianual só se os dois lados investem pesado no começo, porque trava reajuste e parte do efeito composto.
5. **Anualize a retenção:** `python3 scripts/calc.py retencao_cs anual RETENCAO_MENSAL`. Mostre quantos clientes de janeiro sobram em dezembro.
6. **Separe recorrente de re-ocorrente:** o que define recorrente é o cliente manter acesso ao serviço enquanto paga, com data e valor previsíveis. Job extra e campanha pontual podem até se repetir, mas sem calendário nem valor certo. Não some os dois.
7. **Evite os quatro erros (do autor):** inflar a receita recorrente com avulso; acumular formas de cobrança até o cliente e o time se perderem; tratar troca de modelo (de projeto para mensalidade, de mensal para anual) como campanha de vendas, quando ela muda venda, entrega e métricas por meses; e planejar a mensalidade com taxas de conversão herdadas da venda de projeto.
8. **Deixe preço e pacote simples:** poucos planos, prazo e forma de pagamento definidos, política de desconto e regra escrita para quem quer sair no meio do contrato. Não deixe o "mensal para testar" virar regra.
9. **Compare três cenários de três anos:** projeto único, mensalidade plana e mensalidade com reajuste anual (`ltv RECEITA_ANO1 NRR ANOS`). Reajuste só entra depois de o cliente ver o impacto (RT-06).

## Saída
Tabela: oferta | posição no arco | responsabilidades | prazo recomendado | regra de saída | retenção anualizada. Decisão de modelo e prazo, com o motivo.

## Checagem (check)
- Cada oferta tem um modelo de cobrança claro e único?
- A receita recorrente está separada da avulsa nos relatórios?
- O prazo do contrato combina com o investimento de onboarding?
- A regra de cancelamento e reembolso está escrita e é conhecida pelo cliente?
- As metas de funil e retenção são do modelo de cobrança que a agência usa?
- O reajuste está previsto e amarrado ao impacto entregue?

## Na agência
- Setup mais mensalidade sem prazo em cliente pequeno costuma gerar churn alto nos três primeiros meses. Teste anual com saída sem multa se o impacto combinado não vier (OF-09).
- Cobrança por lead ou comissão põe quase todo o risco na agência: só aceite com medição transparente e acesso aos dados de venda do cliente.
- Muro de janeiro: se a maioria dos contratos vence no fim do ano, espalhe os aniversários pelo calendário (adaptação AIL).
- Cliente dos Sonhos com ticket alto aceita prazo maior quando o onboarding exige muito dos dois lados.

## Conecta com
RT-06 (renovação e reajuste), RT-08 (retenção anualizada e NRR), RT-14 (movimento certo para o ticket), OF-02 (preço), OF-09 (garantia que destrava o anual), missão MM, Monetização.

<!-- card RT-04 -->
meta: id=RT-04 | nome=Onboarding até o Primeiro Impacto | termo_original=Joint Impact Plan | missao=Retenção e Receita Recorrente | origem=Jacco van der Kooij, Revenue Architecture (2023) | card_versao=1.0.0

# RT-04 · Onboarding até o Primeiro Impacto (Joint Impact Plan)

**Use quando:** o cliente acabou de assinar, o churn se concentra nos primeiros meses, a passagem de venda para operação perde informação ou o cliente demora a ver resultado.
**Aciona com:** onboarding, kickoff, primeiros 90 dias, passagem de bastão, handoff, cliente novo, primeiro resultado, implantação.

## A ideia em uma linha
Depois da assinatura, agência e cliente deixam de negociar um contra o outro e passam a jogar no mesmo time. Onboarding bem feito não se mede por itens marcados, e sim pela distância até o primeiro impacto combinado, com data e dono.

## Entradas
1. O diagnóstico da venda em SPICED: situação, dor, impacto, evento crítico, decisão (RT-18).
2. Pessoas do cliente: quem sofre a dor, quem decide, quem vai operar no dia a dia.
3. O que conta como primeiro impacto, em número, e o prazo prometido.
4. Data de assinatura e prazo do contrato.

## Execução
1. **Passagem de bastão:** quem vendeu entrega o SPICED por escrito para quem vai implantar. Sem impacto e evento crítico preenchidos, o bastão não passa (adaptação AIL).
2. **Prepare o kickoff:** a lista de convidados sai do mapa que a venda montou (quem sente a dor, quem decide, quem opera). Se só o dono aparece, entre uma ligação e outra, a reunião vira coleta de senha.
3. **Use o kickoff como segunda descoberta:** desde a proposta, algo mudou no negócio do cliente? O resultado esperado e a data que importa para ele continuam os mesmos, ou surgiu outro marco? Atualize o SPICED com o que ouvir.
4. **Monte o Plano de Impacto Conjunto (Joint Impact Plan):** registre o resultado que o cliente vai passar a receber todo mês e a data em que ele começa. A linha do tempo nasce dessa data e volta até hoje, com poucas tarefas e um responsável de cada lado.
5. **Confirme por e-mail curto** com as datas combinadas. Ele vira referência se algo atrasar.
6. **Aceite recomeçar:** se a implantação trouxer à tona um dado que muda o que deve ser entregue, renegocie o plano com o cliente em vez de cumprir um roteiro que já não serve.
7. **Meça duas coisas:** tempo entre assinatura e primeiro impacto, e o percentual da safra que conclui o onboarding. Cada dia a mais aumenta o cancelamento cedo.
8. **Cruze os dois números numa matriz 2x2** (a matriz é do autor; régua e leituras são da AIL). No alvo = primeiro impacto em até 30 dias; cancelamento alto = mais de 1 em 10 da safra sai antes do terceiro mês. Longo e alto: a agência assume as tarefas de acesso do cliente e corta o que não leva ao primeiro impacto. No alvo e alto: o problema nasceu na venda (cliente fora do Cliente dos Sonhos ou impacto mal combinado). Longo e baixo: o cliente tolera agora e cobra na renovação; encurte o caminho até a primeira prova. No alvo e baixo: vira o processo padrão e o roteiro de treino.
9. **Agende o relatório de impacto** já no onboarding, alinhado à reunião mensal de gestão do cliente (RT-05).
10. **Pergunte por outra área ou unidade** que também ganharia com o serviço. Mapeie, não empurre: é sinal de expansão e de confiança.

## Saída
Plano de Impacto Conjunto em uma página: impacto e métrica, data do primeiro impacto, linha do tempo reversa com donos, e-mail de confirmação e o painel com tempo até o primeiro impacto e conclusão do onboarding.

## Checagem (check)
- Existe um Plano de Impacto Conjunto escrito para o cliente?
- O primeiro impacto tem número, data e foi confirmado pelo cliente?
- A passagem de bastão traz o SPICED completo da venda?
- O kickoff reuniu quem sente a dor, quem decide e quem opera?
- O tempo até o primeiro impacto é medido por safra?
- Há um gatilho claro para refazer o plano quando algo muda?

## Na agência
- Tráfego para restaurante: primeiro impacto = [meta de reservas vindas do anúncio] em [data]. Linha reversa: dia 30 primeiro impacto; dia 21 campanha rodando; dia 14 criativos aprovados; dia 7 acessos e pixel; dia 2 kickoff.
- O cliente esfria quando a agência pede dez acessos e não mostra nada em 30 dias. Assuma o que puder do trabalho do cliente.
- Nos primeiros 90 dias do cliente, este card é o roteiro: o primeiro impacto é a primeira prova de valor devolvido.

## Conecta com
RT-18 (SPICED da passagem), RT-20 (linha do tempo do evento crítico), RT-05 (impacto recorrente), RT-01 (etapa de onboarding da gravata), OF-03 (vitória rápida reduz tempo percebido), OF-09 (garantia amarrada ao primeiro impacto).
