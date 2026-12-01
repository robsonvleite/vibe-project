# Cards RT-13 a RT-16 · Retenção e Receita Recorrente

Cada bloco é um card independente. Leia só o bloco do card pedido: do marcador `<!-- card ID -->` até o próximo marcador.

<!-- card RT-13 -->
meta: id=RT-13 | nome=Custo para Servir e Sustentabilidade | termo_original=Cost to Serve | missao=Retenção e Receita Recorrente | origem=Jacco van der Kooij, Revenue Architecture (2023) | card_versao=1.0.0

# RT-13 · Custo para Servir e Sustentabilidade (Cost to Serve)

**Use quando:** a margem está apertada, é preciso saber quantos clientes um gestor aguenta, decidir se um canal ou pacote se paga, contratar gestor de contas ou provar que reter custa menos que conquistar.
**Aciona com:** margem, quantos clientes por gestor, carteira por CS, custo de aquisição, CAC, payback, capacidade do time, agência não lucra, cliente dá prejuízo.

## A ideia em uma linha
Crescer de forma sustentável é somar o custo à fórmula: aquisição, onboarding, retenção e expansão, por movimento, contra a receita acumulada num horizonte fixo. Recuperar o custo de aquisição é só o começo da conta.

## Entradas
1. Custos de mídia, pré-venda, vendas e ferramentas de cada movimento.
2. Custo anual de quem implanta, de quem atende a carteira e de quem expande.
3. Horas por ano dedicadas a clientes e horas médias por conta.
4. Ticket, receita da safra e NRR (RT-08).

## Execução
1. **Separe custos por centro da gravata:** aquisição (consciência, educação, seleção), onboarding (uma vez por cliente), retenção ou custo de servir (todo ano) e expansão. Faça por movimento, não por departamento.
2. **Calcule o onboarding por conta:** custo anual de quem implanta ÷ contas implantadas no ano.
3. **Calcule a capacidade de atendimento:** horas anuais com cliente ÷ horas por conta = carteira máxima; custo anual ÷ carteira = custo de retenção por conta. `python3 scripts/calc.py retencao_cs capacidade HORAS_ANO HORAS_POR_CONTA CUSTO_ANUAL TICKET_MENSAL`
4. **Aloque a expansão com critério:** gestor de contas só nas contas com potencial real; o custo dele é dividido por elas.
5. **Escolha um horizonte padrão** para toda a carteira, por exemplo três anos para mensalidade de serviço (adaptação AIL).
6. **Rode a sustentabilidade:** receita acumulada ano a ano contra custo acumulado ano a ano. `sustentabilidade RECEITA_ANO1 NRR ANOS CUSTO_AQ CUSTO_ONB CUSTO_RET_ANO CUSTO_EXP_ANO TETO`. O teto é seu: defina quanto da receita acumulada pode ir para custo de ir ao mercado (adaptação AIL).
7. **Leia o efeito do churn cedo:** cliente que sai no primeiro ano leva todo o custo de aquisição junto. Por isso onboarding (RT-04) é tema de margem.
8. **Acompanhe todo mês** o custo de cada movimento como percentual da receita que ele gera. Em mês ruim a receita cai mais rápido que o custo, e o percentual dispara.
9. **Proporcione o atendimento ao valor da conta:** cliente pequeno não recebe a mesma agenda de reuniões do grande. Em casos raros, encerre com respeito o cliente que consome muito mais do que paga.
10. **Corte custo sem cortar impacto:** base de conhecimento, comunidade de clientes, automação de relatórios e padronização de entregas.

## Saída
Tabela de custo por centro e por movimento, capacidade e custo por conta, curva de sustentabilidade com o ano em que o movimento fica dentro do teto e as três ações de custo em ordem.

## Checagem (check)
- O custo de cada movimento é conhecido por centro (aquisição, onboarding, retenção, expansão)?
- Existe uma carteira máxima calculada por pessoa que atende?
- A sustentabilidade é medida num horizonte fixo, e não só pelo payback?
- O custo como percentual da receita é acompanhado todo mês?
- O nível de atendimento é proporcional ao valor da conta?

## Na agência
- Gestor de tráfego com 1.100 horas de cliente por ano e 22 horas por conta: carteira de 50 contas. Custo anual de R$ 72.000 dá R$ 1.440 por conta, 3,4% da receita de um ticket de R$ 3.500. Com ticket de R$ 1.500 e 55 horas por conta (reunião semanal), a carteira cai para 20 e o custo vai a 20% da receita: o pacote não fecha.
- Dono que atende todo cliente pessoalmente tem custo de servir invisível. Coloque as horas dele na conta.

## Conecta com
RT-11 (fórmula), RT-14 (nível de atendimento por ticket), RT-08 (LTV), RT-04 (churn cedo), RT-07 (gestor de contas), OF-05 (cortar custo sem cortar valor).

<!-- card RT-14 -->
meta: id=RT-14 | nome=Nível de Toque por Ticket | termo_original=GTM Motions | missao=Retenção e Receita Recorrente | origem=Jacco van der Kooij, Revenue Architecture (2023) | card_versao=1.0.0

# RT-14 · Nível de Toque por Ticket (GTM Motions)

**Use quando:** definir como vender e atender cada faixa de ticket, montar planos com níveis de atendimento diferentes, decidir se vale atacar clientes maiores ou menores, ou quando canais e processos estão misturados.
**Aciona com:** como atender cada plano, níveis de serviço, cliente pequeno x grande, subir de ticket, modelo comercial, autoatendimento, conta dedicada, canais, parceiros.

## A ideia em uma linha
Quanto dá para gastar para vender e atender um cliente depende do quanto ele paga e de quantos clientes por ano a meta exige. O nível de toque alinha marketing, vendas e atendimento a esse ticket, e cada nível roda com um motor diferente.

## Entradas
1. Produtos ou planos com o valor anual recorrente (sem setup nem avulso).
2. Quantos clientes por ano cada um precisa para bater a meta.
3. Como cada um é divulgado, vendido e atendido hoje.
4. NRR e tendência do ticket médio por plano.

## Execução
1. **Plote no quadro X-Y:** X é o valor anual do contrato, Y é o número de clientes por ano. Ticket baixo com muito volume pede pouca mão humana; ticket alto com pouco volume pede muita.
2. **Escolha o nível:** sem toque (cliente compra e se atende sozinho: curso, modelo pronto, ferramenta); baixo toque (pouca intervenção, chat, eventos, atendimento por volume); médio toque (pré-venda qualifica, especialista fecha, marketing por segmento); alto toque (vendedor sênior, marketing sob medida, atendimento próximo); dedicado (time inteiro para um cliente grande).
3. **Conheça o motor de cada nível:** sem toque roda em produto e boca a boca; baixo toque em velocidade e facilidade de começar; médio toque em conteúdo e autoridade (eventos, aulas); alto toque em marca de expertise e networking; dedicado em relacionamento, resposta rápida e indicação entre diretores.
4. **Alinhe na vertical:** marketing, venda e atendimento do mesmo nível. Combinações que o autor aponta como naturais, traduzidas para agência: relacionamento e eventos do setor alimentam a carteira de poucas contas grandes; lista de contas-alvo pede vendedor sênior; prospecção ativa combina com dupla pré-venda e especialista de nicho; e conteúdo em volume casa com compra sem reunião ou com uma única conversa.
5. **Escolha o atendimento:** comunidade e base de conhecimento, suporte de triagem, atendimento por volume, por nicho ou por conta.
6. **Decida pelo valor de dois a três anos,** com o NRR, e não só pelo ticket do primeiro ano.
7. **Tenha poucos movimentos:** um até amadurecer, poucos depois. Cada novo pede linguagem e dados comuns. Diante da vontade de abrir outro, pergunte: por que o meu caso seria diferente?
8. **Vigie a tendência do ticket:** se o valor médio de um plano está mudando, ele pode estar saindo do nível certo.
9. **Conserte antes de abrir:** ache a causa raiz no movimento atual (reter, expandir, adquirir com mais eficiência) antes de lançar outro.
10. **Avalie a maturidade:** escalável (mais recurso gera mais receita), sustentável (a receita cobre o custo, RT-13), durável (clientes com impacto longo).
11. **Use canais com papel claro:** revendedor vende, parceiro complementa a oferta, afiliado divulga por comissão, integrador encaixa sua entrega em projetos maiores.

## Saída
Quadro com cada plano posicionado, nível de toque, motor, combinação de marketing, venda e atendimento, decisão sobre movimentos a manter, ajustar ou fechar e papel de cada canal.

## Checagem (check)
- Cada plano tem um nível de toque definido e coerente com o ticket?
- Marketing, venda e atendimento estão no mesmo nível?
- A escolha considera o valor de dois a três anos, e não só o primeiro?
- A agência opera poucos movimentos, cada um com processo próprio?
- Há uma regra antes de abrir um movimento novo?

## Na agência
- Na Escada de Valor, o degrau de entrada pode ser sem ou baixo toque (curso, diagnóstico gravado, grupo), o meio, médio toque (gestão com reunião mensal), e o topo, alto toque (consultoria, conta dedicada).
- Ticket de R$ 1.500 com reunião semanal e grupo de WhatsApp exclusivo é alto toque com preço de baixo toque: churn e margem sofrem juntos.

## Conecta com
RT-13 (custo de cada nível), RT-11 (fórmula por movimento), RT-15 (rupturas ao abrir movimento), RT-03 (modelo de cobrança), OF-05 (pacote e entrega), missão MM, Monetização (escada de ofertas).

<!-- card RT-15 -->
meta: id=RT-15 | nome=Pontos de Ruptura da Receita | termo_original=Revenue Breakpoints | missao=Retenção e Receita Recorrente | origem=Jacco van der Kooij, Revenue Architecture (2023) | card_versao=1.0.0

# RT-15 · Pontos de Ruptura da Receita (Revenue Breakpoints)

**Use quando:** a agência cresceu e travou, o dono ainda carrega vendas e clientes, cada problema vira troca de pessoa, ou é preciso um diagnóstico de maturidade e um plano de 18 a 24 meses.
**Aciona com:** agência travou, escalar a agência, maturidade, dono centralizador, depender do fundador, processo, organizar a operação, próximo nível.

## A ideia em uma linha
Todo negócio de receita recorrente passa pelos mesmos doze pontos de ruptura, em três fases: escalar, sustentar e durar. Ruptura pulada volta para cobrar, e ruptura futura pede preparo com meses de antecedência.

## Entradas
1. Receita recorrente atual e meta para 18 a 24 meses.
2. Movimentos de venda ativos (RT-14).
3. Papel do dono hoje: vende, atende, entrega, decide tudo?
4. Como a equipe reage quando um resultado falha.

## Execução
1. **Marque cada ruptura** como alcançada, perdida, em curso ou próxima, pelo critério de pronto:
   - **Fase 1, escalar:** (1) preço e pacote: planos, prazo, pagamento, desconto e reembolso definidos; (2) fundador: importante, mas não indispensável na operação; (3) dados: uma definição de métrica para todas as áreas (RT-10); (4) movimentos: poucos e estruturados (RT-14); (5) processo repetível: escrito, explicável e treinável por movimento; (6) fórmula de crescimento por movimento (RT-11).
   - **Fase 2, sustentar:** (7) velocidade: melhores recursos no movimento que mais cresce; (8) custo por movimento acompanhado e caindo (RT-13); (9) produtividade medida por pessoa, com programa de rampa e melhoria (RT-17); (10) dados, método e linguagem comuns entre movimentos (RT-18).
   - **Fase 3, durar:** (11) a empresa se ancora no impacto do cliente (RT-05); (12) movimentos principais lucrativos, com caixa para inovar.
2. **Pague a dívida antes de subir:** ruptura pulada não some, ela reaparece mais cara na fase seguinte. Resolva as perdidas antes de investir nas próximas.
3. **Prepare as próximas com antecedência:** quando a próxima ruptura exige mudança de fase (de pessoa para processo, de um nicho para outro, de mensal para anual), a preparação começa muitos meses antes (o autor fala em até um ano e meio) e pede atenção do dono.
4. **Tire o fundador da operação sem perder a força dele.** O autor lista as frentes para onde a energia do dono deve migrar (conselho de clientes, ensino do time, palco e conteúdo, novos serviços, mercado novo). Teste AIL da agenda: some as horas da última semana do dono em atendimento e entrega contra as horas nessas frentes. A meta é inverter a proporção em seis meses.
5. **Troque a caça ao culpado pela busca da causa:** quando algo falha, a pergunta é se faltou processo, se o processo existe e não foi seguido ou se ele está errado, e não quem errou. Contratar e demitir em ciclo desestabiliza o que precisa de estabilidade.
6. **Não dependa de heróis:** se o resultado oscila mesmo com mais investimento, falta processo.
7. **Use as métricas da fase:** crescimento e receita na fase 1; custo e payback na 2; GRR e NRR na 3.

## Saída
Tabela das 12 rupturas com status e critério, as perdidas em ordem de ataque, as próximas com data de preparo e o plano de saída do fundador da operação.

## Checagem (check)
- Existe um diagnóstico das 12 rupturas com status?
- As rupturas perdidas têm plano antes de novos investimentos?
- O dono deixou de ser indispensável em venda e entrega?
- Os processos de cada movimento estão escritos e são treináveis?
- Falhas são analisadas pela causa no processo, e não pela pessoa?

## Na agência
- Dono que fecha todas as vendas e atende os maiores clientes está preso na ruptura 2. Primeiro passo: escrever o diagnóstico de venda e ensinar alguém com gravações.
- Agência que lança curso, consultoria e gestão ao mesmo tempo, sem processo em nenhum, quebra a ruptura 4.
- Churn alto em janeiro, analisado como "o gestor errou", esconde a causa: falta de relatório de impacto e de processo de renovação.
- Com método próprio, a estruturação empresarial ataca exatamente as rupturas 1 a 6.

## Conecta com
RT-14 (movimentos), RT-11 (fórmula), RT-13 (custo), RT-16 (implantação em sprints), RT-17 (produtividade e coaching), RT-02 (fases do crescimento).

<!-- card RT-16 -->
meta: id=RT-16 | nome=Sprint de Impacto e Momentos que Importam | termo_original=Impact Sprint | missao=Retenção e Receita Recorrente | origem=Jacco van der Kooij, Revenue Architecture (2023) | card_versao=1.0.0

# RT-16 · Sprint de Impacto e Momentos que Importam (Impact Sprint)

**Use quando:** precisar implantar melhorias sem parar a agência, treinar o time em algo que fique, montar o plano de 90 dias de melhoria ou responder "por onde eu começo".
**Aciona com:** implantar, treinar equipe, plano de 90 dias, melhoria contínua, por onde começar, experiência do cliente, momentos da jornada, rotina de gestão.

## A ideia em uma linha
A implantação tem três tempos (Think Big, Act Small, Move Fast): visão completa com os modelos, foco em poucos momentos que marcam o cliente e execução em ciclos curtos, uma habilidade por vez. Pequenas melhorias simultâneas compõem.

## Entradas
1. Receita atual, meta em 18 a 24 meses e rupturas pendentes (RT-15).
2. Painel da gravata com as conversões (RT-10).
3. O que os melhores clientes dizem que ganham com a agência.
4. Gravações de reuniões com clientes e prospects.

## Execução
1. **Visão completa:** grupo pequeno de liderança (o autor limita a cerca de dez; numa agência, dono, sócios e líderes). Cada um vira referência de um tema (gravata, fórmula, custos, renovação) e o apresenta num encontro de abertura. Revisem juntos RT-02, RT-14 e RT-11.
2. **Desenhe a jornada a partir do fim:** comece pelos resultados recorrentes comuns aos melhores clientes (o autor sugere cinco; confirme com eles) e volte etapa por etapa até o primeiro contato, sabendo que o que o cliente valoriza muda no caminho. Nomeie etapas por compromisso e resultado, nunca "fechado".
3. **Escolha de sete a dez Momentos que Importam (Moments that Matter)** na jornada toda, com peso igual para o pós-venda: primeira resposta ao contato, diagnóstico, proposta, kickoff, primeiro impacto, resposta a um problema, relatório mensal, revisão trimestral, renovação, um gesto espontâneo.
4. **Junte os pares que se amplificam (do autor):** a revisão com resultado acumulado facilita a renovação; o mapa de nova área de impacto abre a expansão; critério de compra amarrado a impacto encurta o onboarding; diagnóstico bem feito alimenta a demonstração.
5. **Ligue cada momento a uma conversão,** anote o valor atual e uma meta pequena, e recalcule a fórmula.
6. **Rode o sprint de 30 dias:**
   - **Analisar:** o painel aponta uma única métrica, e ela define a habilidade (churn na safra nova aponta para onboarding; renovação fraca, para revisão de impacto).
   - **Quebrar:** o momento vira poucas micro-habilidades observáveis (no onboarding, as do RT-04).
   - **Treinar:** aula curta (até duas horas) sobre uma habilidade só, com quem domina, terminando num exemplo do que é excelente. Comece pela mais simples.
   - **Acompanhar:** quatro sessões semanais analisando gravações reais, as boas e as ruins, com o líder da área presente e um indicador de esforço fácil de contar (adaptação AIL: quantos clientes receberam o plano conjunto em até 48 horas).
7. **Encadeie sprints:** depois do diagnóstico, demonstração; depois do relatório, renovação.
8. **Foque no grupo do meio.** O sprint rende mais na faixa intermediária do time (achado do autor). Em agência pequena, a AIL aplica isso às contas: some o MRR dos clientes com resultado entre 50% e 80% do combinado. Esse é o alvo: churn evitável e virada rápida.
9. **Crie o conselho mensal:** encontro fixo de uma hora a uma hora e meia, diante do painel da gravata aberto ao time, que fecha o sprint e escolhe o próximo.
10. **Leve para o time inteiro:** cada área repete o exercício com os seus momentos. Quem desenha defende a execução.

## Saída
Jornada de impacto, lista dos momentos com conversão atual e meta, o primeiro sprint (métrica, micro-habilidades, data da masterclass, quatro coachings, indicador) e a pauta do conselho mensal.

## Checagem (check)
- Existe uma lista de momentos que importam cobrindo venda e pós-venda?
- Cada sprint trabalha uma única habilidade com métrica definida?
- O treino é seguido de coaching semanal com gravações reais?
- Há indicador antecedente medido toda semana?
- Um conselho mensal avalia o painel e escolhe o próximo sprint?

## Na agência
- Antes do muro de janeiro, rode em outubro o sprint "relatório mensal de impacto" com os gestores de conta; em novembro, o de "conversa de renovação".
- Closer que diagnostica pouco: sprint de diagnóstico com análise de três gravações por semana.

## Conecta com
RT-10 (painel), RT-12 (ganhos marginais), RT-15 (rupturas), RT-17 (coaching), RT-04 e RT-06 (momentos de onboarding e renovação), RT-11 (recalcular a fórmula).
