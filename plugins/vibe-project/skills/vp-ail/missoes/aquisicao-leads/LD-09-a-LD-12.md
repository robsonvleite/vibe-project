# Cards LD-09 a LD-12 · Aquisição e Leads

Cada bloco é um card independente. Leia só o bloco do card pedido: do marcador `<!-- card ID -->` até o próximo marcador.

<!-- card LD-09 -->
meta: id=LD-09 | nome=Volume e Follow-up do Frio | termo_original=Cold Outreach Volume | missao=Aquisição e Leads | origem=Alex Hormozi, $100M Leads (2023) | card_versao=1.0.0

# LD-09 · Volume e Follow-up do Frio (Cold Outreach Volume)

**Use quando:** a prospecção ativa não dá resultado, é preciso definir quantos contatos por dia, montar cadência de follow-up, automatizar a prospecção ou medir um time de pré-vendas.
**Aciona com:** follow-up, cadência de prospecção, quantos contatos por dia, automatizar prospecção, SDR, meta de prospecção, ninguém responde.

## A ideia em uma linha
No frio, previsibilidade nasce de conta: meça quantas abordagens produzem um lead engajado e então suba a entrada. Mais tentativas, mais canais e uma nova rodada na mesma lista meses depois, porque a vida da pessoa muda.

## Entradas
1. Lista e mensagem da LD-08.
2. Tamanho do universo de alvos (centenas ou milhares).
3. Números do funil: contatos, respostas, leads engajados, reuniões, vendas.
4. Custos: horas, salários, ferramentas, listas.
5. Meta de clientes no mês.

## Execução
1. **Automatize a entrega quando possível:** a mensagem é produzida uma vez (vídeo de tela, áudio, modelo de e-mail) e chega a muitos, em vez de ser refeita a cada pessoa.
2. **Automatize a distribuição com critério:** disparo, discador e sequências trocam personalização por escala. A régua é o tamanho do universo: poucas centenas de alvos pedem mão humana em cada envio; dezenas de milhares aceitam mais máquina.
3. **Reserve de 10% a 20% do esforço para tecnologia nova** (referência do autor). Ex.: uma ferramenta de vídeo personalizado com IA roda em um quinto da lista e o resultado é comparado ao vídeo gravado à mão.
4. **Faça follow-up em vários canais.** Cada pessoa prefere um meio, então quem some no e-mail pode responder no direct ou no telefone. Use o toque anterior como ponte para o seguinte e mantenha intervalos curtos: insistência organizada comunica que o assunto é sério.
5. **Ticket alto:** conte com 2 ou 3 conversas antes da venda (referência do autor).
6. **Terminou a lista, volte ao topo.** Depois da rodada completa, deixe a lista descansar de 3 a 6 meses e recomece (referência do autor). Silêncio não é recusa: o problema pode ter piorado nesse meio tempo, a semana pode ter sido corrida ou a mensagem simplesmente se perdeu.
7. **Meça cada etapa e todo custo** (mão de obra, ferramentas, listas). Referência do autor para e-mail personalizado: mirar perto de 3% da lista virando lead engajado. `python3 scripts/calc.py aquisicao_leads cac GASTO LEADS FECHAMENTO%`
8. **Regra de saúde:** o custo para adquirir deve ficar em até um terço do lucro bruto da vida do cliente (3:1, LD-13).
9. **Feche a equação "a cada X contatos, Y clientes".** Para a meta, resolva X e divida pelos dias e pelas pessoas. `python3 scripts/calc.py aquisicao_leads reverso META DIAS TAXA% ...`
10. **Quando o lucro por lead pagar uma pessoa, treine alguém** para fazer (LD-17).

**Por que vale o esforço:** o autor lista vantagens do frio, como o sigilo diante da concorrência, um processo difícil de copiar, uma mensagem só sem fadiga de criativo e menos peso de regra de plataforma (a lei continua valendo). Teste AIL para a sua agência: conte quantos contratos do último trimestre só fecharam com o dono na venda e quanto as reuniões variaram de um mês para o outro. Se a resposta for "quase todos" e "muito", o frio com processo é o remédio: tira o rosto do dono da captação e troca sorte por previsão.

## Saída
Cadência (dia | canal | mensagem), cota diária por pessoa, painel de métricas por etapa, equação X contatos para Y clientes e data de recontato da lista.

## Checagem (check)
- Cada lead recebe várias tentativas em mais de um canal?
- A falta de resposta é usada como motivo para o próximo contato?
- Existe data para recontatar a lista?
- As métricas são medidas por etapa, com todos os custos?
- O CAC fica em até um terço do lucro bruto da vida do cliente?
- A meta está traduzida em contatos por dia?

## Na agência
- Cadência de 8 dias: D1 e-mail, D2 DM, D3 ligação, D5 vídeo curto personalizado, D8 e-mail de encerramento ("vou parar de escrever, fica o diagnóstico de presente").
- Meta de 4 reuniões por semana com taxas medidas vira cota diária pelo comando reverso.
- Agência que prospecta ativo não depende do humor do algoritmo para fechar o mês.

## Conecta com
LD-08 (lista e mensagem), LD-13 (contas), LD-17 (treinar quem prospecta), LD-14 (Regra dos 100).

<!-- card LD-10 -->
meta: id=LD-10 | nome=Anúncio que Gera Lead | termo_original=Callout, Value, Call to Action | missao=Aquisição e Leads | origem=Alex Hormozi, $100M Leads (2023) | card_versao=1.0.0

# LD-10 · Anúncio que Gera Lead (Callout, Value, Call to Action)

**Use quando:** criar ou revisar um anúncio, roteiro de vídeo de anúncio, criativo ou página de captura; o anúncio não segura ninguém nos primeiros segundos.
**Aciona com:** criar anúncio, criativo, roteiro de anúncio, anúncio não converte, gancho do anúncio, página de captura, landing page, CTA do anúncio.

## A ideia em uma linha
Todo anúncio tem três blocos: a chamada, para o público certo notar; o valor, para querer; e a chamada para ação, para saber o que fazer. A abertura carrega quase todo o peso: se ela não segura a pessoa, o resto da peça não existe para ela.

## Entradas
1. Cliente ideal: rótulos com que ele se identifica, região, situação típica.
2. Resultado, dor e prova disponíveis.
3. Isca (LD-02) ou oferta anunciada.
4. Plataforma, formato e regras dela.

## Execução
1. **Gaste o grosso do esforço na abertura e no título.** É onde estão a maioria dos testes. Basta o lead se reconhecer ali para dar a chance ao resto.
2. **Escreva chamadas verbais** (quatro tipos do autor). Calibre o alcance: fechada demais, poucos se veem; aberta demais, ninguém se sente chamado.
   - **Rótulo:** um nome de grupo que o lead usa para si (profissão, cargo, fase do negócio, lugar). Lugar somado a tipo de pessoa costuma vencer, e quanto menor o recorte geográfico, mais forte.
   - **Pergunta de sim:** só quem tem o problema se reconhece na resposta, e já chega pré-qualificado.
   - **Se, então:** um critério de entrada seguido do que a pessoa ganha por atendê-lo.
   - **Resultado inusitado:** um ganho real e desejado que soa improvável à primeira vista.
3. **Some chamadas não verbais** (três tipos do autor):
   - **Contraste:** o elemento que quebra o padrão do feed nos primeiros segundos (cor, movimento, som).
   - **Semelhança:** quem aparece no anúncio fala, veste e trabalha como o público. Se o rosto não for o do dono, a agência ainda fica menos dependente dele.
   - **Cena:** a dor ou o critério da chamada verbal virando imagem; um ponto conhecido da cidade também prende o morador.
4. **Construa o valor com a LD-11.** O tamanho da peça só muda quantos ângulos cabem; abertura e CTA continuam os mesmos.
5. **Feche com CTA impossível de errar:** uma ação só, dita com todas as letras, e o caminho mais curto possível (botão claro, palavra para responder, link que se digita de cabeça), com motivo real (OF-06, OF-07, OF-08).
6. **Capture o contato numa página que continua o anúncio:** mesmo texto-chave, mesmo visual e a promessa do anúncio cumprida logo no topo. O autor usa o princípio da consistência (Cialdini): quem já deu um passo tende a dar o seguinte. Forma da AIL: mostre o progresso na tela ("etapa 1 de 2 concluída") e peça um campo por vez, começando pelo mais fácil.
7. **Peça interesse, não a compra.** O objetivo do anúncio é o lead engajado.
8. **Reaproveite o que já provou:** o post orgânico que mais vendeu é forte candidato a anúncio. Mantenha um processo fixo para clientes gravarem depoimentos e promova os que performarem no orgânico.
9. **Estude anúncios do seu público com olho de quem faz:** a cada peça que prender você, registre como ela chamou, que valor mostrou e qual ação pediu.

## Saída
Cinco chamadas (pelo menos dois tipos verbais e uma não verbal), roteiro curto com os três blocos, CTA e título da página de captura espelhando o anúncio.

## Checagem (check)
- O anúncio tem chamada que faz o público certo se reconhecer nos primeiros segundos?
- O valor está claro (LD-11)?
- Existe um único CTA, explícito e fácil?
- A página repete a promessa e o visual do anúncio?
- Promessa e prova são verdadeiras e respeitam as regras da plataforma e do setor?

## Na agência
- Rótulo local: "Dentistas da Zona Sul de Porto Alegre".
- Pergunta de sim: "Seu WhatsApp recebe lead no sábado e ninguém responde até segunda?"
- Se, então: "Se você investe mais de R$ 3 mil por mês em anúncio e não sabe quanto volta, assista até o fim."
- Cena: celular no balcão da recepção com 27 mensagens não lidas.
- Nichos regulados (saúde, jurídico, finanças) têm regra de conselho para promessa e antes e depois. Cheque antes de publicar.

## Conecta com
LD-11 (ângulos de valor), LD-12 (plataforma, público e verba), LD-03 (CTA e página de obrigado), OF-10 (nome da oferta), missão PC, Persuasão e Copy.

<!-- card LD-11 -->
meta: id=LD-11 | nome=Ângulos do Anúncio | termo_original=What-Who-When Framework | missao=Aquisição e Leads | origem=Alex Hormozi, $100M Leads (2023) | card_versao=1.0.0

# LD-11 · Ângulos do Anúncio (What-Who-When)

**Use quando:** faltam ideias de anúncio, o criativo cansou, é preciso testar vários ângulos, escrever roteiro longo ou copy de página.
**Aciona com:** ângulo de anúncio, criativo cansado, ideia de copy, variações de anúncio, roteiro longo, copy de página, por que o cliente deveria se interessar.

## A ideia em uma linha
Ângulo nasce do cruzamento de três lentes: o quê (os quatro elementos de valor e seus opostos), quem (as pessoas que mudam o status do cliente) e quando (passado, presente e futuro). Cada cruzamento vira um anúncio diferente para o mesmo serviço.

## Entradas
1. Os quatro elementos de valor da oferta (OF-03): resultado, prova, prazo, esforço.
2. Quem convive com o cliente e percebe a mudança.
3. Como o cliente chegou à situação atual e para onde ela vai.
4. As palavras que o cliente usa para descrever a dor e o desejo.

## Execução
1. **O quê: os 8 elementos** (os 4 de valor e seus 4 opostos, do autor). Em vez de responder no abstrato, a AIL pede um número da agência para cada par:
   - **Resultado e pesadelo:** o melhor resultado medido de um cliente do nicho e quanto a dor custa por mês (leads sem resposta × taxa de fechamento × ticket).
   - **Probabilidade e risco:** quantos cases com número você tem no mesmo nicho e quantas agências o prospect típico já trocou.
   - **Rapidez e lentidão:** dias até o primeiro resultado no último onboarding, contra onde a tendência atual do prospect chega em 12 meses.
   - **Facilidade e esforço:** horas por semana que o dono gasta hoje com marketing e quantas sobram com você.
   Par sem número é ângulo fraco: fica para depois.
2. **Quem: liste quem dá ou tira status do cliente.** No mundo dele: sócio, equipe, clientes, concorrentes, colegas de setor, fornecedores, família. Para cada um, descreva como o olhar sobre o cliente muda depois da compra ou piora sem ela.
3. **Quando: ponha na linha do tempo:** passado (como chegou aqui), presente (como é hoje), futuro (como fica com e sem a solução).
4. **Cruze as lentes:** elemento × pessoa × tempo. Escreva uma frase por cruzamento escolhido. Ganho e perda, cada um pela visão de várias pessoas, em vários tempos, dão dezenas de ângulos.
5. **Escreva no vocabulário do cliente** e mapeie a ordem das objeções: cada dúvida que surgiria na cabeça dele recebe resposta no parágrafo em que aparece.
6. **Ajuste ao tamanho:** anúncio curto usa 1 ou 2 ângulos; longo, vários. Chamada e CTA da LD-10 não mudam.
7. **Escolha 5 ângulos para teste** e rode um por vez contra o controle (LD-14).
8. **Verdade:** pesadelo sem exagero e promessa só do que você entrega.

## Saída
Matriz: elemento | quem | quando | frase do ângulo. Os 5 escolhidos para teste, marcados como ganho ou perda.

## Checagem (check)
- O anúncio usa pelo menos um elemento de valor de forma explícita?
- Trabalha ganho e perda (valor e oposto)?
- Inclui a visão de alguém além do próprio cliente?
- Situa passado, presente ou futuro?
- Está na linguagem do cliente, com promessas verdadeiras?
- Há pelo menos 3 ângulos em teste?

## Na agência
Ângulos para agência que vende gestão de tráfego para clínicas:
- Pesadelo × concorrente × presente: "A clínica da esquina aparece primeiro quando o paciente procura implante no seu bairro."
- Facilidade × dono × futuro: "Daqui a 60 dias você abre a agenda e vê os horários preenchidos, sem gravar dancinha."
- Status × equipe × presente: "Recepção ocupada confirmando consulta, não ligando para ex-paciente."
- Risco × sócio × passado: "Você já teve que explicar ao sócio por que a última agência gastou e não trouxe paciente."
- Use apenas o que a sua entrega sustenta. Ângulo que promete mais que o serviço vira churn no terceiro mês.

## Conecta com
LD-10 (estrutura do anúncio), OF-03 (elementos de valor), LD-06 (conteúdo com os mesmos ângulos), LD-20 (fase de provocação), missão PC, Persuasão e Copy.

<!-- card LD-12 -->
meta: id=LD-12 | nome=Escala de Anúncios em 3 Fases | termo_original=Track, Lose, Print Money | missao=Aquisição e Leads | origem=Alex Hormozi, $100M Leads (2023) | card_versao=1.0.0

# LD-12 · Escala de Anúncios em 3 Fases (Track, Lose, Print Money)

**Use quando:** decidir quanto investir em anúncio, definir verba de teste, saber quando desligar ou escalar um anúncio, escolher plataforma e público.
**Aciona com:** quanto investir em anúncio, verba, orçamento de tráfego, quando desligar anúncio, escalar campanha, público semelhante, lookalike, qual plataforma.

## A ideia em uma linha
Com anúncio, a exposição é comprada com certeza; o lucro, não. É jogo de eficiência: achar o público certo numa poça pequena e lucrativa, testar com limite de perda e, quando um vencedor aparece, escalar com verba calculada pela meta de clientes.

## Entradas
1. Plataformas que o público usa e a verba mínima de cada uma.
2. Listas: clientes atuais e antigos, contatos quentes, contatos frios.
3. Caixa que um cliente deixa nos primeiros 30 dias.
4. CAC atual e meta (ou capacidade) de clientes por mês.

## Execução
1. **Plataforma:** a escolhida precisa passar em quatro filtros (do autor): a verba mínima cabe no seu caixa, o seu público pode ser segmentado ali, você domina o formato de peça que ela pede e você mesmo já a usa e conhece por dentro. Comece por uma só e transforme os anúncios que aparecem para você nela em material de estudo.
2. **Público semelhante (lookalike):** alimente a plataforma com as suas listas, da melhor para a pior (quem já comprou, depois a rede, depois os contatos frios), somando até atingir o tamanho mínimo exigido. Em cima disso, aplique só os filtros que você sabe que decidem (região, faixa etária, interesse). Se a plataforma não oferece essa opção, a largada é por interesse. E separe desde o começo quem deixou contato e não comprou: essa lista vira público depois.
3. **Poça antes do oceano:** público estreito converte melhor, mas se esgota rápido. Prove o lucro num recorte pequeno e vá abrindo. Cada abertura piora a proporção entre gasto e retorno e, mesmo assim, aumenta o lucro em reais. O limite da expansão é o ponto em que o público novo deixa de se pagar.
4. **Fase 1, rastrear (Track Money):** antes do primeiro real, medição funcionando de ponta a ponta (eventos, origem do lead, CRM, venda). Sem isso, não anuncie.
5. **Fase 2, perder para aprender (Lose Money):** a lógica é perder pouco muitas vezes e ganhar muito poucas vezes. Limites por anúncio novo (referência do autor): sem nenhum lead até gastar 1x o caixa de 30 dias de um cliente, desligue; com leads, deixe rodar até 2x antes de julgar. `python3 scripts/calc.py aquisicao_leads teste CAIXA_30_DIAS`. Quando um vencedor aparece, a verba migra para ele em peso. O balanço da fase se faz no trimestre, nunca na semana. Antes do primeiro anúncio, defina o valor mensal que é verba de aprendizado e trate esse dinheiro como já gasto.
6. **Fase 3, imprimir (Print Money):** com empate ou lucro, a verba deixa de ser um palpite e passa a ser derivada da meta. O ponto de partida é a quantidade de clientes que você quer e consegue atender. Verba = clientes × CAC + 20% de folga, porque o anúncio perde eficiência ao escalar (referência do autor). Divida por 30 e comprometa-se com a diária. `python3 scripts/calc.py aquisicao_leads verba META CAC [FOLGA%]`
7. **Reserve de 1% a 10% da verba para testes** sem expectativa de retorno (canal, página, público ou ideia nova), regra que o autor adotou de um colega. Conte como estudo.
8. **Conta certa importa mais que criativo bonito:** não busque o anúncio perfeito, busque o que já se paga e pode crescer. As contas ficam na LD-13.

## Saída
Plataforma escolhida, públicos em ordem, fase atual, limites de teste, verba mensal e diária, reserva de testes.

## Checagem (check)
- A medição estava pronta antes do primeiro real?
- O público nasce da melhor lista disponível?
- Existe limite de corte por anúncio novo?
- A escala só começou depois de empatar?
- A verba é calculada pela meta de clientes, com folga?
- Há reserva para testes?

## Na agência
- Combine os limites de corte com o cliente no onboarding. Ele não entra em pânico na primeira semana, e a fase 2 vira expectativa combinada, não promessa quebrada.
- Ponha na proposta em que fase o cliente vai começar e o que muda quando passar para a fase 3.
- Para a própria agência: lista de clientes e ex-clientes gera o público semelhante de donos do seu nicho.

## Conecta com
LD-13 (contas), LD-10 (o anúncio), LD-14 (testes semanais), missão RT, Retenção (expectativa do cliente).
