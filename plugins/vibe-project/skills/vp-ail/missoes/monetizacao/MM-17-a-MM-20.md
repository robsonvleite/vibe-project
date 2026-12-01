# Cards MM-17 a MM-20 · Monetização e Ticket

Cada bloco é um card independente. Leia só o bloco do card pedido: do marcador `<!-- card ID -->` até o próximo marcador.

<!-- card MM-17 -->
meta: id=MM-17 | nome=Cobrança que Segura Receita | termo_original=Continuity Billing Tactics | missao=Monetização e Ticket | origem=Alex Hormozi, $100M Money Models (2025) | card_versao=1.0.0

# MM-17 · Cobrança que Segura Receita (Continuity Billing Tactics)

**Use quando:** a receita recorrente perde dinheiro em cobrança recusada, cartão vencido, cancelamento sem conversa ou ciclo de cobrança mal desenhado.
**Aciona com:** inadimplência, cobrança recusada, cartão vencido, ciclo de cobrança, cancelamento, entrevista de saída, recorrência.

## A ideia em uma linha
Na recorrência, pequenos detalhes de cobrança e de saída valem muito dinheiro: ciclo de cobrança, segundo meio de pagamento, caminho claro para cancelar e conversa antes de perder o cliente.

## Entradas
1. Mensalidade e ciclo atual de cobrança.
2. Taxa de cobranças recusadas.
3. Política de cancelamento atual.
4. Margem do negócio.

## Execução
1. **Ciclo de 4 semanas (opcional):** um ano tem 13 ciclos de 4 semanas e 12 meses. Cobrar a cada 4 semanas gera cerca de 8% a mais de receita anual sem trabalho extra. `python3 scripts/calc.py monetizacao ciclos MENSAL`. Deixe o ciclo explícito na proposta; no Brasil o padrão mensal é tão forte que a mudança precisa ser clara.
2. **Preço por forma de pagamento:** cobrar diferente conforme o meio (o custo de processamento é real) pode somar margem. Verifique a regra local antes; onde for permitido, mostre a diferença de forma transparente.
3. **Segundo meio de pagamento:** ofereça a quem cadastrar um segundo meio (débito automático, outra conta) a isenção do custo de processamento. Reduz cobranças perdidas por cartão vencido ou sem limite.
4. **Prefira meios diretos da conta bancária** quando disponíveis: costumam custar menos e falhar menos.
5. **Cobrança recusada:** tente de novo no mesmo dia e alinhe a data com o recebimento do cliente.
6. **Política de cancelamento definida antes:** aviso prévio, multa (devolução do desconto recebido) ou cancelamento livre. Escreva e comunique.
7. **Caminho claro para cancelar:** o pedido é aceito pelo mesmo canal em que o cliente contratou, sem barreira. Cliente que não encontra esse caminho leva a queixa para as redes e as avaliações, e você perde a chance de salvar.
8. **Entrevista de saída (oferecida, nunca exigida):** convide para uma conversa curta e, se fizer sentido, ofereça isentar a multa a quem aceitar. O cancelamento nunca depende da conversa: quem recusar sai do mesmo jeito, nas regras do contrato. Na conversa, deixe o cliente falar, assuma o problema, resolva se der, ou ofereça o plano que serve melhor (MM-10, MM-13). Você aprende o motivo mesmo quando não salva.

## Saída
Ciclo de cobrança recomendado com o ganho anual, política de pagamento e de recusa, política de cancelamento escrita e roteiro da entrevista de saída.

## Checagem (check)
- O ciclo de cobrança foi escolhido conscientemente e está explícito?
- Existe um segundo meio de pagamento cadastrado?
- Há rotina para cobrança recusada?
- A política de cancelamento é escrita, simples e comunicada?
- Todo pedido de cancelamento recebe o convite para uma conversa, e o cancelamento segue mesmo se o cliente recusar?

## Na agência
- Cliente de agência raramente cancela só por preço. A entrevista de saída costuma revelar falta de resultado percebido ou de comunicação, que dá para corrigir.
- Na sua rotina: todo pedido de cancelamento recebe, em até 24 horas, o convite para 20 minutos com o responsável pela conta. Quem não quiser conversar tem o cancelamento confirmado no mesmo prazo.

## Conecta com
MM-15 (multa igual ao desconto), MM-10 (crédito para salvar), MM-13 (plano menor em vez de sair), missão RT, Retenção.

<!-- card MM-18 -->
meta: id=MM-18 | nome=Escada de Valor e Fórmula Secreta | termo_original=Value Ladder, Secret Formula | missao=Monetização e Ticket | origem=Russell Brunson, DotCom Secrets (2015) | card_versao=1.0.0

# MM-18 · Escada de Valor e Fórmula Secreta (Value Ladder, Secret Formula)

**Use quando:** o negócio vende uma coisa só, não sabe o que oferecer antes ou depois do serviço principal, ou vai desenhar um funil do zero.
**Aciona com:** escada de valor, degraus, porta de entrada, backend, o que vender depois, só tenho um serviço, mapa de ofertas, funil completo.

## A ideia em uma linha
Ninguém compra o serviço mais caro de quem acabou de conhecer. A escada leva o cliente certo de uma isca barata até o nível de entrega mais profundo, e cada degrau entrega valor suficiente para o cliente querer subir sozinho.

## Entradas
1. Para quem você quer trabalhar (e para quem não quer).
2. Onde esse cliente já se reúne (ver LD-22).
3. Ofertas que existem hoje, com preço.
4. O resultado máximo que você poderia entregar se o preço não fosse problema.

## Execução
1. **Responda as 4 perguntas da Fórmula Secreta, nesta ordem:**
   - Quem: descreva o cliente ideal como uma pessoa concreta (nome fictício, faturamento, momento, o que valoriza). Faça uma versão para cada perfil relevante.
   - Onde: liste 3 a 5 lugares em que ele presta atenção hoje.
   - Isca: o que esse cliente quer tanto que pararia para pegar, e que afasta quem não é o perfil.
   - Resultado: o lugar final para onde você quer levá-lo. Pense em resultado, não em serviço.
2. **Desenhe a escada em 4 degraus**, de menor valor e preço para maior:
   - Isca (grátis ou quase): primeiro contato com valor real.
   - Entrada (ticket baixo): primeira compra, que separa curioso de comprador.
   - Meio (ticket médio): o serviço ou programa principal.
   - Topo (ticket alto): o nível mais próximo e personalizado.
   Some a **recorrência** em paralelo: algo cobrado todo mês que mantém a relação (ver MM-14).
3. **Ache os degraus que faltam.** A maioria tem só o meio. Para o topo, pergunte: posso entregar mais perto, mais rápido, feito por mim, com acompanhamento? Para a frente: que parte pequena e desejada do serviço cabe numa isca?
4. **Isca sem graça é escada quebrada:** se a porta de entrada é algo que o cliente só procura em último caso, troque por algo que ele deseja hoje.
5. **Transforme cada degrau num funil próprio:** uma fatia de quem pega a isca compra a entrada, uma fatia destes compra o meio, poucos chegam ao topo. Escolha o tipo de funil pela temperatura (LD-26): frio entra pela isca e pela entrada; morno sobe por aula ou webinário (VV-04, VV-10, VV-11); quente vai para aplicação e conversa (VV-12).
6. **Projete a fatia que sobe:** para cada degrau, estime quantos de 100 do degrau anterior compram (estimativa até ter dado real). Quanto mais fundo o funil, mais você pode pagar para conquistar um cliente (ver LD-13).
7. **Comece pela ordem do autor:** defina quem atender, crie a isca rápido sem buscar perfeição, complete a escada, construa um funil por vez.

## Saída
Ficha da Fórmula Secreta (4 respostas), tabela da escada (degrau, oferta, preço, valor entregue, funil, fatia que sobe), degraus faltando marcados e a próxima oferta a criar.

## Checagem (check)
- O cliente ideal está descrito como pessoa concreta, além de dados demográficos?
- Existem os 4 degraus e uma recorrência?
- A isca é algo que o cliente ideal deseja hoje, e não só quando a dor aperta?
- Cada degrau entrega valor completo por si, sem depender do próximo?
- Há um caminho claro, com funil definido, de cada degrau para o seguinte?

## Na agência
- Escada típica de agência de tráfego: checklist de anúncios do nicho (isca), auditoria de conta paga (entrada), gestão mensal (meio), implantação completa com comercial e CRM feita pela equipe (topo), comunidade ou ferramenta mensal (recorrência).
- Agência que só vende gestão mensal costuma ter fila vazia na frente e cliente que vai embora sem ter para onde subir atrás.
- Com método próprio, esta é a Escada de Valor vista pelo caminho do cliente; o MM-01 olha a mesma escada pelo caixa.

## Conecta com
MM-01 (caixa de 30 dias da escada), LD-02 (isca), LD-25 (fases do funil), MM-19 (entrada grátis + frete), MM-14 (recorrência).

<!-- card MM-19 -->
meta: id=MM-19 | nome=Grátis + Frete e Order Bump | termo_original=Free-Plus-Shipping, Order Form Bump | missao=Monetização e Ticket | origem=Russell Brunson, DotCom Secrets (2015) | card_versao=1.0.0

# MM-19 · Grátis + Frete e Order Bump (Free-Plus-Shipping, Order Form Bump)

**Use quando:** a oferta de entrada converte pouco tráfego frio, poucos chegam a ver o upsell, ou o carrinho tem um valor médio baixo.
**Aciona com:** oferta grátis, pagar só o envio, taxa simbólica, order bump, adicional no checkout, aumentar ticket do carrinho, tráfego frio não compra.

## A ideia em uma linha
Dar o item principal de graça e cobrar só um valor pequeno de custo transforma muito mais gente em compradora do que vender o mesmo item. Quem já tirou o cartão diz o segundo sim com muito mais facilidade, e uma caixinha no checkout recupera o valor que o grátis deixou de cobrar.

## Entradas
1. Oferta de entrada atual: preço e conversão por 100 visitantes.
2. Um pedaço do serviço ou do conhecimento que o cliente quer muito e que custa pouco para entregar.
3. Custo real de entrega ou envio desse pedaço.
4. A oferta seguinte (upsell) e o preço dela.

## Execução
1. **Escolha o item grátis:** a parte mais desejada e única do que você sabe, não conteúdo genérico. Precisa ser algo que o cliente sentiria falta de não ter pegado.
2. **Cobre só um custo real e pequeno:** frete de material físico, impressão, taxa de reserva. O valor tem de ser verdadeiro e dito na primeira tela. Cobrança escondida queima o cliente antes de ele subir a escada.
3. **Prefira um formato que dê para enviar ou entregar** e que exija pagamento: assim você usa a palavra grátis e, ao mesmo tempo, separa quem compra de quem só se cadastra. Digital grátis perde o filtro; digital barato perde o grátis.
4. **Use formulário em 2 passos:** passo 1 pede nome, e-mail e endereço (vira contato mesmo se parar); passo 2 pede o pagamento. Quem parou no 1 recebe lembrete para concluir.
5. **Ponha um order bump no passo 2:** uma caixinha antes do botão final, com duas linhas, oferecendo um complemento de preço baixo que combina com o pedido. Ela vale para qualquer checkout, com ou sem grátis.
6. **Mande para o upsell logo depois do pagamento** (roteiro no MM-20).
7. **Compare pela conta de 100 visitantes,** não pela conversão de cada página:
   `python3 scripts/calc.py monetizacao visitantes100 PRECO_A CONV_A% FRETE CONV_B% BUMP BUMP% UPSELL UPSELL%`
   O cenário A é a venda direta; o B é grátis + bump + upsell. Ganha quem traz mais receita e mais compradores por 100 visitantes. Use os seus números; sem eles, rode com estimativas e marque como estimativa.
8. **Teste e troque se não fechar:** em alguns mercados a venda direta vence. Mude o bloco (LD-27) em vez de insistir.

## Saída
Item grátis escolhido, valor cobrado com justificativa, texto do order bump (2 linhas), sequência da página e a conta de 100 visitantes com o veredito.

## Checagem (check)
- O item grátis é específico e desejado, e não genérico?
- O valor cobrado é real e aparece antes do formulário de pagamento?
- O formulário captura o contato antes de pedir o pagamento?
- Existe order bump coerente com o pedido?
- Há uma oferta logo depois da compra?
- A decisão foi tomada pela receita por 100 visitantes?

## Na agência
- Agência para clínicas: "kit impresso com 30 roteiros de atendimento no WhatsApp, grátis, você paga só o envio". Bump: planilha de controle de leads. Upsell: implantação do roteiro na clínica.
- Sem nada físico: diagnóstico de conta com taxa de reserva de agenda, abatida se virar contrato. Diga isso com clareza.

## Conecta com
MM-18 (degrau de entrada), MM-20 (upsell logo depois), MM-04 (isca e premium), LD-27 (outros blocos de entrada), PC-06 (pequeno sim primeiro).

<!-- card MM-20 -->
meta: id=MM-20 | nome=Roteiro da Oferta Pós-compra | termo_original=OTO Script | missao=Monetização e Ticket | origem=Russell Brunson, DotCom Secrets (2015) | card_versao=1.0.0

# MM-20 · Roteiro da Oferta Pós-compra (OTO Script)

**Use quando:** vai escrever a página, o vídeo ou a fala que aparece logo depois de uma compra, ou o upsell existe e quase ninguém aceita.
**Aciona com:** OTO, oferta única, página de upsell, depois do checkout, segundo sim, vídeo de upsell, oferta pós-compra.

## A ideia em uma linha
O segundo sim depende mais de como a oferta é montada do que do texto. Com a oferta certa, um roteiro curto, focado em confirmar a primeira compra e em uma única coisa da nova oferta, fecha melhor que uma carta longa.

## Entradas
1. O que o cliente acabou de comprar e o objetivo por trás da compra.
2. A oferta seguinte: o que é, preço normal e preço desta página.
3. O elemento mais forte dessa oferta.
4. Garantia, bônus e depoimentos reais disponíveis.

## Execução
1. **Monte a oferta antes do roteiro** (é a maior parte do resultado):
   - Não ofereça mais do mesmo: aquela vontade acabou de ser atendida.
   - Não ofereça algo sem ligação com a compra.
   - Escolha um dos 3 formatos: **o próximo passo** (o que ele precisa em seguida para chegar ao objetivo), **mais rápido** (ferramenta ou atalho que acelera o que comprou) ou **precisa de ajuda?** (você implementa junto, que é subir a escada).
   - No formato "mais rápido", nunca diga nem insinue que a primeira compra não funciona sozinha.
2. **Escreva o roteiro nesta ordem** (vídeo de 3 a 5 minutos ou texto equivalente):
   1. Mantenha o pedido aberto: diga que falta uma etapa, em vez de "pedido concluído", que encerra a decisão.
   2. Confirme a escolha: por que a compra foi inteligente e o que ela vai fazer por ele.
   3. Pergunte se ele quer o resultado em menos tempo ou com mais intensidade.
   4. Explique por que a oferta é só para quem acabou de comprar.
   5. Diga como a nova oferta complementa a primeira.
   6. Apresente **uma coisa só** da oferta: o que é, o que já gerou de resultado e o que ele pode esperar. Listar tudo mata a venda.
   7. Faça-o imaginar a vida com essa coisa funcionando.
   8. Chamada para ação.
   9. Garantia.
   10. Bônus, cada um com valor justificável.
   11. Motivo para decidir agora, só se for verdade (ver regras).
   12. Segunda chamada para ação.
   13. Depoimentos, quanto mais reais, melhor.
3. **Tenha resposta para o não:** a mesma oferta parcelada ou uma versão menor (MM-11, MM-13).

## Regras de verdade
- "Só nesta página" só vale se o preço ou a condição realmente não voltarem depois. Se a oferta fica no site por mais caro, diga exatamente isso.
- Valor de bônus tem de ser defensável. Depoimento tem de existir e ter autorização.
- Usar o elemento mais desejado do produto como bônus é permitido se ele for entregue de verdade.

## Saída
Formato escolhido (próximo passo, mais rápido ou ajuda), a "coisa só" destacada, roteiro completo nos 13 passos e a resposta ao não.

## Checagem (check)
- A oferta tem ligação com a compra e não é mais do mesmo?
- O roteiro mantém o pedido aberto e confirma a primeira escolha?
- A apresentação foca em um elemento só da oferta?
- A urgência ("só aqui", "só agora") é verdadeira?
- A oferta não diz nem insinua que a primeira compra é incompleta?
- Existe uma alternativa para quem recusa?

## Na agência
- Comprou o curso de anúncios para clínicas: próximo passo é o roteiro de atendimento dos leads; mais rápido é o pacote de 20 criativos prontos; ajuda é a implantação feita pela agência.
- Em venda consultiva, a mesma ordem serve para o e-mail enviado logo depois da assinatura do contrato.

## Conecta com
MM-07 (mapa de próximos problemas), MM-19 (entrada que leva ao OTO), MM-11 e MM-13 (resposta ao não), OF-09 (garantia), PC-07 (prova).
