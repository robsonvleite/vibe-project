# Catálogo AIL

Mapa de tudo que a AIL sabe executar. Leia este arquivo primeiro. Ele decide a receita na maioria dos pedidos.

## Como escolher a receita (nesta ordem)

1. **Pedido disputado.** O pedido casa com uma linha da tabela "Pedidos que mais de uma missão disputa"? Use só essa receita. Não abra INDICE.md para escolher outra. Duas linhas casam: vale a mais específica para o que a pessoa quer fazer (ex.: "cancelam no 4º mês" é cancelamento num mês fixo, não churn geral; "reajustar em janeiro" é reajuste, não renovação). Empate: a de cima.
2. **Pedido de uma missão só.** Não casou: escolha a missão na tabela de missões, abra o `INDICE.md` dela e use **uma** receita, a de pedido mais parecido com o que a pessoa escreveu. Duas casam: fique com a de cima e ofereça a outra como próximo passo.
3. **Nenhuma receita casa:** escolha até 4 cards pela coluna "Use quando" do INDICE.md.

Teto de 4 cards por resposta. Receita com etapas: entregue a etapa 1 e ofereça a 2.

**Onde está o arquivo de cada card:** cada arquivo agrupa até 4 cards em sequência, com o intervalo no nome (`XX-01-a-XX-04.md`). O prefixo do ID dá a missão, e a pasta está na tabela abaixo (ex.: VV-09 fica em `missoes/venda-ao-vivo/VV-09-a-VV-12.md`). A coluna Arquivo do INDICE.md tem o nome exato. Leia só o bloco do card: do marcador `<!-- card ID -->` até o próximo.

## Missões

| Código | Missão | Cobre | Índice |
|---|---|---|---|
| OF | Oferta e Preço | nicho por demanda, preço, valor percebido, montagem da oferta, bônus, garantia, escassez, urgência, nome | missoes/oferta-preco/INDICE.md |
| LD | Aquisição e Leads | plano de aquisição, contato quente e frio, cadência de follow-up, lista qualificada, iscas, fases e blocos do funil, tráfego e base própria, engenharia reversa, anúncios, testes, CAC, indicação, afiliados, parcerias | missoes/aquisicao-leads/INDICE.md |
| MM | Monetização e Ticket | escada de valor e caixa em 30 dias, três alavancas, ofertas de entrada, grátis + frete, order bump, upsell e página pós-compra, pacotes, downsell, parcelamento, recorrência, cobrança, permuta | missoes/monetizacao/INDICE.md |
| RT | Retenção e Receita Recorrente | jornada pós-venda, oito fases da experiência do cliente, régua de contato, reativação de ex-clientes, onboarding, remorso, impacto, renovação, expansão, churn, GRR e NRR, fidelidade, presentes, indicação e depoimento, painel e metas, descoberta comercial | missoes/retencao-cs/INDICE.md |
| PC | Persuasão e Copy | princípios de influência aplicados com ética a copy, roteiro, proposta, follow-up e objeções; carta de vendas, VSL e roteiro curto | missoes/persuasao-copy/INDICE.md |
| PS | Posicionamento | personagem atraente e enredos, proposta única, preeminência, promessa, menor mercado viável, mapa de posicionamento, status, tensão, sinais, narrativa, confiança, tribo | missoes/posicionamento/INDICE.md |
| CO | Conteúdo Social | sequência de boas-vindas, mensagens diárias para a base, proporção dar e pedir, conteúdo nativo, micro-conteúdo, CTA, comunidade nas redes, calendário, testes, impulsionamento | missoes/conteudo-social/INDICE.md |
| VV | Venda ao Vivo | aula paga, lançamento em vídeos, funil de aplicação, setter e closer, Grande Dominó, história de origem, estrutura de webinário e live, stack, fechamento, funil, proposta comercial | missoes/venda-ao-vivo/INDICE.md |
| HE | Hábito e Engajamento | ciclo do hábito, gatilhos, ação simples, recompensa, investimento, ética do engajamento, teste de hábito | missoes/habito-engajamento/INDICE.md |
| IA | IA e Serviços | inteligência x julgamento, copiloto x piloto automático, por onde começar, mapa de oportunidades | missoes/ia-servicos/INDICE.md |

## Pedidos que mais de uma missão disputa

O primeiro card é o principal. Esta tabela vence qualquer receita dos INDICE.md para o mesmo pedido.

| Pedido | Cards, em ordem |
|---|---|
| **Preço e oferta** | |
| Precificar, quanto cobrar, mensalidade | OF-03 → OF-02 → OF-05 → RT-13 (piso de custo) |
| "Está caro" porque não vê valor; oferta não converte | OF-03 → OF-02 → PC-02 → OF-09 |
| "Está caro agora": quer o serviço, mas não cabe no caixa | MM-11 → MM-13 → MM-12 |
| Cliente pede desconto, concorrente mais barato | OF-02 → OF-08 → PC-02 → RT-21 |
| Escolher ou validar nicho, Cliente dos Sonhos | OF-01 → PS-02 → PS-03 |
| Lançar uma oferta nova do zero | Etapa 1: OF-01 → PS-02 → OF-04 → OF-05. Etapa 2: OF-02 → OF-09 → OF-10 → VV-05 |
| Lançamento, abertura de turma, campanha com prazo | OF-06 → OF-07 → OF-08 → LD-20 |
| Lançamento em sequência de vídeos (aquecimento e abertura) | VV-11 → OF-07 → CO-16 → LD-20 |
| Escassez, vagas limitadas, urgência na copy | OF-06 → OF-07 → PC-12 (só limite e prazo reais) |
| **Venda** | |
| Proposta comercial, proposta de venda, deck, reunião de fechamento | Etapa 1: VV-09 → VV-01 → OF-05 → PC-11. Etapa 2: OF-09 → OF-02 → VV-07 |
| Proposta parada, cliente sumiu, follow-up | RT-20 → PC-05 → PC-13 → PC-03 |
| Reunião de diagnóstico, descoberta, qualificação | RT-18 → RT-19 → RT-21 → PC-09 |
| Ticket alto: aplicação, filtrar lead, setter e closer | VV-12 → VV-13 → RT-18 → RT-21 |
| Página de vendas completa, carta de vendas longa, VSL | Etapa 1: PC-15 → OF-03 → PC-01 → VV-05. Etapa 2: OF-09 → PC-07 → PC-12 → OF-07 |
| Live de vendas, webinário ou aula com oferta | Etapa 1: VV-01 → VV-03 → VV-04 → VV-05. Etapa 2: VV-06 → VV-07 → OF-08 → VV-08 |
| **Aquisição e conteúdo** | |
| Primeiros clientes, começar do zero (até 5 clientes) | LD-04 → LD-05 → OF-03 → LD-21 |
| Plano de aquisição para quem já tem clientes | LD-01 → LD-13 → LD-21 → LD-14 |
| Dobrar faturamento, meta anual, de onde vem o crescimento | MM-21 → LD-13 → MM-22 → RT-25 |
| Montar ou auditar funil, jornada do cliente, onde está o gargalo | LD-25 → MM-18 → LD-27 → LD-26 |
| CAC, LTV, payback, "a aquisição se paga?" | LD-13 → RT-13 → MM-01 → RT-08 |
| Prospecção ativa: lista, mensagem fria, cadência | LD-08 → LD-09 → LD-31 → LD-30 |
| Follow-up de lead que pediu contato: chamar no mesmo dia, qualificar, acompanhar quem não fechou | LD-30 → LD-09 → RT-18 → PC-16 |
| Prospecção pelas redes, puxar conversa sem vender | CO-10 → CO-09 → LD-08 |
| Anúncio (criar ou revisar), inclusive copy de anúncio com gatilhos | LD-10 → LD-11 → PC-01 → OF-03 |
| Copy com gatilhos mentais (e-mail, mensagem, texto de oferta) | PC-01 → PC-07 → PC-11 → PC-12. O PC-01 escolhe 1 ou 2 sinais para a peça; os outros só entram se o mapa apontar |
| Post que vende, CTA, divulgar oferta | CO-08 → CO-01 → PC-01 → OF-07 (só prazo real) |
| Sequência de conteúdo que leva à venda | CO-01 → CO-04 → CO-08 → LD-07 |
| Sequência de e-mail ou WhatsApp para lead novo, nutrição, boas-vindas | CO-16 → PS-19 → CO-17 → PS-20 |
| Conteúdo que gera cliente, monetizar audiência | LD-07 → CO-01 → LD-06 → LD-02 |
| Indicação, boca a boca | LD-15 → RT-35 → LD-16 → RT-09 |
| **Posicionamento** | |
| Posicionar ou reposicionar a agência | PS-01 → PS-02 → PS-04 → OF-01 |
| Diferenciação, "por que me escolher", "vocês são todos iguais" | PS-04 → PS-22 → PS-05 → PC-11. Com IA no pedido, troque o 4º por IA-02 |
| Bio, página "sobre", narrativa da marca | PS-16 → PS-01 → PS-09 → PC-11 |
| Oferta de serviço com IA, vender ferramenta ou trabalho | IA-02 → IA-01 → IA-03 → OF-05 |
| **Carteira de clientes** | |
| Reduzir churn da carteira | Etapa 1: RT-08 → RT-04 → RT-05 → HE-01. Etapa 2: RT-06 → RT-03 → MM-17 → MM-13 |
| Cancelamento concentrado num mês fixo (ex.: 3º ou 4º mês, fim da fidelidade) | RT-03 → RT-04 → RT-05 → RT-06 |
| Cliente não usa a entrega (não abre relatório, não acessa painel) | HE-01 → HE-04 → HE-05 → HE-10 |
| Primeiros 90 dias do cliente novo, onboarding | RT-04 → RT-26 → RT-30 → RT-32 |
| Muro de renovação de janeiro, contratos vencendo | RT-06 → RT-05 → MM-15 → RT-20 |
| Reajuste de preço da carteira, comunicar aumento | OF-02 → PC-13 → PC-10 → RT-06 |
| Aumentar faturamento sem cliente novo, vender mais para a base | RT-07 → MM-22 → MM-07 → MM-14 |
| Reativar ex-clientes, leads parados, base inativa | RT-24 → MM-10 → LD-16 → PC-16 |
| Comunidade de clientes ou alunos (criar ou reanimar) | PS-17 → HE-01 → HE-07 → RT-34 |
| **Auditar** página de vendas, proposta, anúncio com oferta ou qualquer peça com oferta e copy juntas | Base: OF-03 → PC-01. Some o card de cada elemento presente, nesta ordem de prioridade: vagas ou escassez PC-12, prazo OF-07, prova PC-07, garantia OF-09, preço OF-02, pilha VV-05, proposta VV-09. Teto de 5 cards |

## Convenções

- ID = código da missão + número de dois dígitos. Um ID nunca é reaproveitado nem renumerado.
- Um card pode ter mais de uma origem. Livro novo sobre o mesmo tema reforça o card existente em vez de duplicar.
- Card que cita outra missão sem ID ("missão RT, Retenção"): abra o INDICE.md dessa missão e escolha o card pelo "Use quando".
- Quando um card pede como entrada o resultado de outro card que não está na receita, use o que a pessoa contou no lugar (ex.: as objeções que ela relata em vez do mapa da OF-04).
- Pedido novo que duas missões disputam ganha linha na tabela acima, e não receita repetida nos INDICE.md.
- Missão nova só nasce quando nenhuma das existentes serve. Ao criar uma missão, atualize a tabela de missões, crie o INDICE.md dela e acrescente os gatilhos na descrição do `SKILL.md`.
