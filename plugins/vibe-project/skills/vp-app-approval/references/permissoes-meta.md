# Permissões e recursos da Meta . vp-app-approval

Catálogo para montar o plano de acessos (Etapa 2) e escrever cada card da análise. Fonte: Permissions Reference e Features Reference da Meta, conferidos em 30/10/2026. Antes de afirmar uma dependência ou um requisito, confira a página da permissão: `https://developers.facebook.com/docs/permissions/reference/{nome}`.

## 1. Como usar

1. Pegue as funções marcadas no briefing (E1 a E14).
2. Some os pacotes da seção 2, com as dependências.
3. Tire o que o sistema não usa de verdade na versão que será avaliada.
4. Mostre o plano no formato da seção 6: uma frase em português por item e o porquê.
5. Na Rodada 2, escreva cada card com o modelo da ficha (seção 3), adaptado ao sistema real. **Cada descrição é única.** A Meta pede uma descrição própria por permissão e diz para não copiar e colar de um card para outro.

## 2. Pacotes por função

| Função (briefing) | Permissões principais | Entram junto (dependências oficiais) | Observação |
|---|---|---|---|
| E1. Conectar Página e Instagram | pages_show_list, instagram_basic | pages_read_user_content (dependência de instagram_basic) | business_management só se o sistema mostra os ativos do portfólio ou usa token do usuário do sistema |
| E2. Messenger | pages_messaging | pages_manage_metadata, pages_show_list | Precisa de webhooks |
| E3. Direct do Instagram | instagram_manage_messages | instagram_basic, pages_read_engagement, pages_show_list | Webhooks pela Página ligada (pages_manage_metadata, confirme na tela) |
| E4. Comentários da Página | pages_read_user_content, pages_manage_engagement | pages_show_list | pages_read_engagement se o sistema lista os posts da Página |
| E5. Comentários do Instagram | instagram_manage_comments | instagram_basic, pages_read_engagement, pages_show_list | |
| E6. Publicar na Página | pages_manage_posts | pages_read_engagement, pages_show_list | |
| E7. Publicar no Instagram | instagram_content_publish | instagram_basic, pages_read_engagement, pages_show_list | |
| E8. Relatório de anúncios | ads_read | nenhuma | Marketing API Access Tier depois, para escalar |
| E9. Criar e editar campanhas | ads_management | pages_read_engagement, pages_show_list | Mais ads_read se o sistema também mostra relatório |
| E10. Leads de formulário | leads_retrieval | Marketing API Access Tier (Ads Management Standard Access), ads_management, ads_read, business_management, pages_manage_ads, pages_read_engagement, pages_show_list | Mais pages_manage_metadata para o webhook de leads. O Access Tier exige 500 chamadas em 15 dias (seção 4) |
| E11. WhatsApp | whatsapp_business_messaging, whatsapp_business_management | whatsapp_business_management (dependência da messaging) | business_management quando há cadastro incorporado (Embedded Signup) de clientes |
| E12. Resposta humana após 24 horas | recurso Human Agent | pages_messaging ou instagram_manage_messages | Só com caso real (seção 4) |
| E13. Métricas orgânicas | Página: pages_read_engagement (inclui métricas da Página) ou read_insights; Instagram: instagram_manage_insights | read_insights e instagram_manage_insights dependem de pages_read_engagement e pages_show_list | Use a que o endpoint do dev pedir |
| E14. Login com Facebook (só identificar a pessoa) | public_profile, email | nenhuma | Caso de uso de login de consumidor. No Facebook Login for Business, email e public_profile não podem ser pedidos sozinhos |

**Regra de ouro:** dependência é pedida porque a permissão principal precisa dela. Na descrição da dependência, diga qual permissão principal a exige e mostre o uso dela no vídeo.

## 3. Fichas das permissões

Cada ficha traz: o que é em português simples (use no plano), o uso permitido oficial, as dependências, o que o analista quer ver no vídeo e um modelo de descrição em inglês. Troque as chaves pelos dados reais e reescreva o que não bater com o sistema.

### pages_show_list

- **Em português:** mostra ao sistema a lista de Páginas do Facebook que a pessoa administra, para ela escolher qual conectar.
- **Uso permitido:** mostrar a lista de Páginas que a pessoa gerencia e confirmar que ela gerencia uma Página.
- **Depende de:** nada.
- **No vídeo:** o login completo e as Páginas da pessoa aparecendo conectadas no sistema.
- **Modelo:** "{APP} uses pages_show_list right after the business clicks "Continue with Facebook" in {PATH}. We list the Facebook Pages the person manages, with name, picture and Page ID, so they can choose which Page to connect to {APP}. We store only the ID and name of the selected Page, and the business can disconnect it at any time on the same screen. Without this permission the business cannot pick its Page, so none of the Page features of {APP} can start. To test: log in with the reviewer account, open {PATH} and click "Continue with Facebook"; the connected Pages appear in the list."

### pages_read_engagement

- **Em português:** lê o conteúdo publicado pela Página, os dados da Página e nome e foto de quem segue ou interage.
- **Uso permitido:** ler o conteúdo publicado pela Página; ler nome, PSID e foto dos seguidores; ler os metadados da Página.
- **Depende de:** pages_show_list.
- **No vídeo:** o login e o conteúdo de um post da Página aparecendo dentro do sistema.
- **Modelo:** "On {PATH}, {APP} shows the latest posts of the connected Page (text, image, date and engagement counts) so the team can choose which post to work on. pages_read_engagement is what lets us read the Page's own posts and basic Page details such as name, category and picture. The data is displayed to the team, cached for {TIME} and never shared with third parties. Without it the team would have to leave {APP} and search each post on Facebook. To test: log in, open {PATH} and select the Page; its recent posts load from the Page."

### pages_manage_metadata

- **Em português:** assina os avisos automáticos (webhooks) da Página, para mensagens e comentários chegarem na hora, e permite mudar configurações da Página.
- **Uso permitido:** assinar os webhooks da Página e atualizar configurações da Página.
- **Depende de:** pages_show_list.
- **No vídeo:** o login e a pessoa ligando o recebimento em tempo real (assinatura dos webhooks) ou alterando uma configuração da Página.
- **Modelo:** "When a Page is connected, {APP} subscribes it to webhooks with pages_manage_metadata so new messages and comments reach the team inbox in real time. In {PATH} the business sees the status "Real time updates: on" and can turn it off, which removes the subscription. {APP} does not change any other Page setting{OR: and the business can also edit the Page category and description in {PATH}}. Without this permission the inbox would only update when someone reloads it, and customers would wait longer for an answer. To test: open {PATH}, turn on real time updates and send a test message to the Page."

### pages_messaging

- **Em português:** recebe as conversas do Messenger da Página e deixa uma pessoa da equipe responder pelo sistema.
- **Uso permitido:** criar experiências iniciadas pelo usuário e enviar mensagens de atendimento.
- **Depende de:** pages_manage_metadata, pages_show_list.
- **No vídeo:** o login e uma mensagem enviada pelo sistema aparecendo na caixa do Messenger. Gravação do envio, não print.
- **Particularidade do card:** tem campo de instruções e seletor de Página de teste.
- **Modelo:** "{APP} has a shared inbox in {PATH} where the business answers customers who wrote to its Facebook Page on Messenger. pages_messaging lets {APP} receive these conversations and send the reply that a team member types and sends by clicking "Send". Replies are sent inside the standard messaging window; nothing is sent automatically and no promotional message is sent. Without this permission the team would have to answer from another tool and lose the customer history kept in {APP}. To test: send a message to the Page {PAGE NAME}, open {PATH}, select the conversation, type a reply and click "Send"; it appears in Messenger."

### pages_read_user_content

- **Em português:** lê o que outras pessoas escrevem na Página (comentários, avaliações, posts de visitantes) e permite apagar comentário de usuário.
- **Uso permitido:** ler conteúdo gerado por usuários na Página; apagar comentários de usuários nos posts da Página.
- **Depende de:** pages_show_list.
- **No vídeo:** o login e um comentário de usuário lido da Página e exibido no sistema.
- **Modelo:** "{APP} brings the comments people leave on the Page's posts into {PATH}, so the team can read every comment in one list instead of opening each post. pages_read_user_content is used only to read these comments (author name, text and date){OR: and to delete a comment when a team member clicks "Delete" and confirms}. Comments are shown to the team and are not used for any other purpose. Without this permission the team could not see what customers are asking on the Page. To test: comment on a post of {PAGE NAME}, open {PATH} and the comment appears."

### pages_manage_engagement

- **Em português:** publica respostas a comentários nos posts da Página (e curte), em nome da Página.
- **Uso permitido:** publicar um comentário em post da Página; curtir ou descurtir post da Página.
- **Depende de:** pages_read_user_content, pages_show_list.
- **No vídeo:** o login, a resposta publicada pelo sistema e o comentário novo aparecendo na Página, no Facebook.
- **Modelo:** "In {PATH} a team member opens a customer comment, writes a reply and clicks "Reply as Page". {APP} uses pages_manage_engagement only to publish that reply under the comment{OR: and to hide a comment when the team member clicks "Hide"}. Every reply is typed and confirmed by a person; AI may suggest a draft but nothing is posted without the click. Without this permission the team would read comments in {APP} but have to answer them somewhere else. To test: open {PATH}, pick the test comment, type a reply, click "Reply as Page" and check the reply on the Page."

### pages_manage_posts

- **Em português:** cria, agenda, edita e apaga posts da Página.
- **Uso permitido:** publicar post, foto ou vídeo na Página; apagar post, foto ou vídeo da Página.
- **Depende de:** pages_read_engagement, pages_show_list.
- **No vídeo:** o login, a criação do post (e edição ou exclusão, se pedidas) e o post aparecendo na Página.
- **Modelo:** "{APP} has a publisher in {PATH} where the business writes a post, attaches an image, picks the Page and either publishes now or schedules it. pages_manage_posts is used to create and schedule these posts{OR: and to delete a scheduled post when the user clicks "Delete"}. A person always reviews the post and clicks "Publish" or "Schedule"; nothing is published automatically. Without it the business would need a second tool to publish what it plans in {APP}. To test: open {PATH}, write "Meta review test", choose the Page, tick "I reviewed this post" and click "Publish"; the post appears on {PAGE NAME}."

### pages_manage_ads

- **Em português:** gerencia anúncios ligados à Página e, na prática, lista os formulários de lead da Página e assina o aviso de leads.
- **Uso permitido:** criar e gerenciar anúncios da Página.
- **Depende de:** pages_show_list.
- **No vídeo:** o login e a lista de formulários de lead da Página aparecendo no sistema, com a assinatura de leads ligada.
- **Modelo:** "To bring lead ads into the CRM, {APP} needs to list the lead forms of the connected Page and subscribe the Page to lead notifications. In {PATH} the business sees each form (name, ID, status) and turns on "Send leads to {APP}". pages_manage_ads is required by leads_retrieval for these steps. Without it the business could not choose which forms feed its CRM. To test: open {PATH}, select the Page and its forms load; turn on a form."

### read_insights

- **Em português:** lê as métricas (insights) das Páginas que a pessoa administra.
- **Uso permitido:** ler insights de Páginas, apps e domínios que a pessoa administra.
- **Depende de:** pages_read_engagement, pages_show_list.
- **No vídeo:** o login e as métricas da Página no sistema, conferindo com o Meta Business Suite.
- **Modelo:** "{APP} shows a monthly report in {PATH} with the Page's reach, impressions, new followers and engagement, so the business can follow its organic results next to its other channels. read_insights is used only to read these Page metrics for the dates the user selects. Numbers are shown in charts and in a downloadable summary for the same business. Without this permission the report would be empty. To test: open {PATH}, choose the Page and the last 28 days; the metrics load."

### instagram_basic

- **Em português:** lê o perfil do Instagram profissional (nome de usuário, foto, ID) e as publicações dele.
- **Uso permitido:** ler os dados básicos do perfil de uma conta profissional do Instagram, como nome de usuário e ID.
- **Depende de:** pages_read_user_content, pages_show_list.
- **No vídeo:** o login completo, a pessoa concedendo a permissão e escolhendo a conta do Instagram, e o nome de usuário e o ID aparecendo no sistema.
- **Modelo:** "After the business connects its Page, {APP} uses instagram_basic to read the Instagram professional account linked to it: username, profile picture, account ID and recent media. We show these on {PATH} so the business can confirm it connected the right account before using inbox, comments or publishing. Without this permission {APP} cannot identify the Instagram account at all. To test: log in, open {PATH}, click "Continue with Facebook", select the Instagram account; its username and ID appear."

### instagram_manage_messages

- **Em português:** recebe e responde as mensagens do Direct do Instagram pelo sistema.
- **Uso permitido:** empresas que querem buscar conversas e mensagens da caixa do Direct.
- **Depende de:** instagram_basic, pages_read_engagement, pages_show_list.
- **No vídeo:** o login e uma mensagem enviada pelo sistema aparecendo no Direct do Instagram. Gravação do envio, não print.
- **Modelo:** "Customers send Direct messages to the business's Instagram account, and {APP} shows them in the team inbox at {PATH} next to Messenger conversations. instagram_manage_messages lets {APP} receive these messages and send the reply a team member types and confirms with "Send". Nothing is sent automatically and no promotional messages are sent. Without it the team would have to answer from the phone and lose the shared history. To test: send a Direct message to @{IG USER}, open {PATH}, reply and check the reply in Instagram."

### instagram_manage_comments

- **Em português:** lê, responde, oculta e apaga comentários nos posts do Instagram profissional.
- **Uso permitido:** ler, atualizar e apagar comentários de contas profissionais do Instagram.
- **Depende de:** instagram_basic, pages_read_engagement, pages_show_list.
- **No vídeo:** o login, o comentário lido no sistema, a resposta (ou ocultação) e o resultado no Instagram.
- **Modelo:** "{APP} lists the comments on the business's Instagram posts in {PATH} and lets a team member reply to a comment{OR: or hide it} with one click after reviewing the text. instagram_manage_comments is used only for reading these comments and for the reply or hide action the person confirms. Without this permission the business would manage Instagram comments outside {APP}, apart from its Facebook comments. To test: comment on a post of @{IG USER}, open {PATH}, reply to it and see the reply on Instagram."

### instagram_content_publish

- **Em português:** publica fotos, carrosséis e vídeos no feed do Instagram profissional.
- **Uso permitido:** gerenciar a criação de conteúdo orgânico do Instagram, publicando no feed em nome da empresa.
- **Depende de:** instagram_basic, pages_read_engagement, pages_show_list.
- **No vídeo:** o login, a criação de um post com foto e a publicação aparecendo no feed do Instagram.
- **Modelo:** "The publisher in {PATH} also posts to Instagram: the business uploads an image, writes the caption, chooses the Instagram account and clicks "Publish to Instagram" after ticking "I reviewed this post". instagram_content_publish is used to create the media container and publish it to the feed. Posts only go out when a person clicks the button. Without it the business would plan content in {APP} but publish manually on the phone. To test: open {PATH}, upload an image, write "Meta review test", publish and open the profile."

### instagram_manage_insights

- **Em português:** lê as métricas da conta e das publicações do Instagram profissional.
- **Uso permitido:** acessar os insights da conta do Instagram ligada a uma Página.
- **Depende de:** instagram_basic, pages_read_engagement, pages_show_list.
- **No vídeo:** o login e as métricas do Instagram aparecendo no relatório do sistema.
- **Modelo:** "{APP} includes the Instagram account's reach, impressions, profile visits and the performance of each post in the report at {PATH}. instagram_manage_insights is used only to read these metrics for the period the user picks; they are displayed to the same business. Without this permission the business could not compare Instagram with its other channels inside {APP}. To test: open {PATH}, choose the Instagram account and the last 28 days."

### business_management

- **Em português:** lê (e, se o sistema fizer, gerencia) o portfólio empresarial e os ativos dele: Páginas, contas de anúncios, Instagram.
- **Uso permitido:** gerenciar ativos da empresa, como uma conta de anúncios; reivindicar contas de anúncios.
- **Depende de:** pages_read_engagement, pages_show_list.
- **No vídeo:** o login e os ativos do portfólio aparecendo no sistema.
- **Modelo:** "Many of our customers keep their Pages, Instagram accounts and ad accounts inside a Meta business portfolio. {APP} uses business_management to list the portfolios the person can access and the assets in each one, shown in {PATH} with name and ID, so the business connects the right ad account and Page. {IF DEPENDENCY: It is also required by leads_retrieval.} We only read; we do not create or change anything in the portfolio. To test: open {PATH}, choose the portfolio and its assets load."

### ads_read

- **Em português:** lê o desempenho dos anúncios (gasto, impressões, cliques, leads) para mostrar no painel de relatórios.
- **Uso permitido:** dar acesso, via API, aos dados de desempenho de anúncios para painéis e análises; enviar eventos web do servidor.
- **Depende de:** nada.
- **No vídeo:** o login e as métricas dos anúncios (impressões, cliques, gasto, alcance) aparecendo no sistema. Vale mostrar os mesmos números no Gerenciador de Anúncios.
- **Particularidade do card:** marque só a opção de dados de desempenho para painéis, se a tela perguntar o tipo de uso.
- **Modelo:** "Agencies use {APP} to report results to their clients. In {PATH}, {APP} reads campaign performance of the connected ad account (spend, impressions, reach, clicks, leads and cost per lead) and shows it in charts by day and by campaign. ads_read is used only to read this data; {APP} does not change campaigns with it. Without this permission the agency would export spreadsheets from Ads Manager every week. To test: open {PATH}, choose the ad account {AD ACCOUNT NAME} and the last 30 days."

### ads_management

- **Em português:** cria, pausa, retoma e edita campanhas e orçamentos nas contas de anúncios que a empresa conectou.
- **Uso permitido:** criar campanhas, gerenciar anúncios e buscar métricas pela API; ferramentas de gestão de anúncios que geram valor para o anunciante.
- **Depende de:** pages_read_engagement, pages_show_list.
- **No vídeo:** o login, a criação ou edição da campanha (criada pausada) e o resultado no Gerenciador de Anúncios. A Meta também pede as métricas exibidas no sistema.
- **Modelo:** "The campaign builder in {PATH} lets the agency create a campaign for its client in a few steps: objective, budget, audience and creative. {APP} uses ads_management to create it in the client's ad account always as PAUSED, and to pause, resume or change the budget when a team member clicks the button and confirms. Results are shown on the same screen. Nothing is activated automatically. Without this permission the agency would rebuild every campaign by hand in Ads Manager. To test: open {PATH}, fill the form, click "Create as paused" and open the link "View in Ads Manager"."

### leads_retrieval

- **Em português:** traz para o sistema os contatos que preencheram os formulários dos anúncios de cadastro.
- **Uso permitido:** contatar quem preencheu o formulário pedindo mais informações; plataformas de CRM autorizadas pelo anunciante buscarem os leads em nome dele.
- **Depende de:** Marketing API Access Tier (Ads Management Standard Access), ads_management, ads_read, business_management, pages_manage_ads, pages_read_engagement, pages_show_list.
- **No vídeo:** um lead de teste (ferramenta de teste de leads da Meta) chegando no sistema.
- **Modelo:** "{APP} is a CRM authorized by the advertiser. When someone fills a lead ad form of the connected Page, {APP} receives the lead through the leadgen webhook and leads_retrieval, and creates a contact in {PATH} with the answers of the form, so the sales team can call them within minutes. We only retrieve leads of the forms the business turned on, and the business can turn them off at any time. Without this permission leads would stay in a CSV file inside Meta. To test: use the Lead Ads Testing Tool on {PAGE NAME}; the lead appears in {PATH}."

### whatsapp_business_management

- **Em português:** acessa a conta do WhatsApp Business (números, modelos de mensagem e configurações) da empresa ou dos clientes que se cadastraram pelo sistema.
- **Uso permitido:** gerenciar ativos do WhatsApp Business; mostrar análises da conta no portal do cliente.
- **Depende de:** nada.
- **No vídeo:** o sistema (ou o Gerenciador do WhatsApp) sendo usado para criar um modelo de mensagem. Um vídeo só para esta permissão.
- **Modelo:** "Businesses that connect their WhatsApp Business account to {APP} manage their message templates in {PATH}: they write a template, choose the category and language, and submit it for approval without leaving {APP}. whatsapp_business_management is used to read the account, its phone numbers and templates, and to create the templates the business submits. Without it the business would have to use WhatsApp Manager separately for every template. To test: open {PATH}, click "New template", fill it and submit."

### whatsapp_business_messaging

- **Em português:** envia e recebe mensagens de WhatsApp pelo número da empresa.
- **Uso permitido:** criar experiências de mensagens e chamadas iniciadas pelo cliente ou pela empresa.
- **Depende de:** whatsapp_business_management.
- **No vídeo:** uma mensagem enviada pelo sistema para um número de WhatsApp e aparecendo no aplicativo do WhatsApp. Um vídeo só para esta permissão, sem misturar com outro uso.
- **Modelo:** "{APP} gives the business a WhatsApp inbox at {PATH}. Customers write to the business number and a team member answers from {APP}; outside the 24 hour window the team can only send an approved template. whatsapp_business_messaging is used to receive these messages and send the replies or templates a person confirms. Without it the business would answer from a single phone and lose the shared history. To test: send a WhatsApp message to {NUMBER}, open {PATH}, reply and see the reply in WhatsApp."

### email e public_profile

- **Em português:** e-mail principal e dados públicos básicos (nome, foto) de quem faz login com o Facebook.
- **Uso permitido:** public_profile é concedida a todo app; email lê o e-mail principal da pessoa.
- **No envio:** em geral só pedem a concordância, sem vídeo. Peça só se o sistema tem "Entrar com o Facebook" (E14).

### catalog_management (só se o sistema mexe em catálogo de produtos)

- **Em português:** cria e atualiza os catálogos de produtos da empresa.
- **Depende de:** business_management.
- **No vídeo:** o login e um produto criado ou atualizado no catálogo, aparecendo no Gerenciador de Commerce.

### O caminho do Login do Instagram (instagram_business_*)

Para sistema só de Instagram, sem Página nem anúncios: instagram_business_basic, instagram_business_manage_messages, instagram_business_manage_comments e instagram_business_content_publish, com o produto "API do Instagram com login do Instagram". Não precisa de Página ligada, o login é com o Instagram e o app usa o ID do app do Instagram. Não misture as duas famílias (instagram_* e instagram_business_*) no mesmo fluxo de login. As fichas acima servem de base: troque o nome da permissão e o fluxo de login no texto e no vídeo.

## 4. Recursos (features)

### Human Agent

- **Em português:** deixa uma pessoa da equipe responder no Messenger ou no Direct depois da janela de 24 horas, até 7 dias depois da última mensagem do cliente, com a etiqueta HUMAN_AGENT.
- **Uso permitido oficial:** suporte quando o problema não se resolve na janela padrão. O exemplo da Meta: a empresa fechada no fim de semana.
- **Exige:** pages_messaging ou instagram_manage_messages, e um caso real. Nunca mensagem automática, nunca promoção.
- **No vídeo:** uma conversa com a última mensagem do cliente entre 24 horas e 7 dias, o aviso no compositor, a pessoa digitando e clicando em enviar, e a mensagem chegando no Messenger ou no Instagram.
- **Modelo:** "Our customers' teams do not work on weekends. When a customer writes on Saturday, the agent answers on Monday, after the 24 hour window. In {PATH} the composer shows the time of the customer's last message and, between 24 hours and 7 days, a notice "Human agent reply". The reply is sent with the HUMAN_AGENT tag only when the agent types it and clicks "Send"; after 7 days the composer is blocked. It is never automated and never promotional. To test: open the conversation "{NAME}" in {PATH}, type a reply and click "Send"."

### Marketing API Access Tier (antes Ads Management Standard Access)

- **Em português:** o nível de uso da API de anúncios. O padrão (acesso limitado) tem limite apertado por conta; o acesso completo libera limites maiores, mais usuários do sistema e contas ilimitadas.
- **Requisitos oficiais:** pelo menos 500 chamadas à Marketing API com sucesso nos últimos 15 dias e taxa de erro abaixo de 15% nas últimas 500 chamadas. A verificação da empresa entra quando há dado sensível.
- **Sem vídeo** em geral. O card mostra o contador (ex.: "484 de 500"); abaixo de 500 o envio não libera.
- **Atenção:** é dependência de leads_retrieval. Sem o contador cheio, envie o resto e deixe o Tier (e o leads_retrieval) para o envio seguinte. Nunca segure as outras permissões esperando o Tier.
- **Modelo:** "{APP} reads performance (ads_read) and manages campaigns (ads_management) for a growing number of client ad accounts. The Marketing API Access Tier gives us the rate limits needed as more agencies connect their accounts. We cache reports, use batch requests and keep our error rate below 15%."

### Page Public Content Access e Page Public Metadata Access

Leem dados públicos de Páginas que a pessoa **não** administra. Revisão difícil. Não peça para Páginas dos próprios clientes (as permissões pages_* já cobrem). Só entra se o produto for monitorar Páginas públicas de terceiros, e a skill avisa que é um pedido de alto risco de recusa.

### Business Asset User Profile Access

Lê id, nome e foto de quem interage com os ativos da empresa. Só entra se o dev precisar desses campos e a tela pedir o recurso. Na dúvida, não peça.

## 5. Combinações que derrubam o envio

- **ads_management só para ler relatório:** peça ads_read.
- **pages_manage_engagement sem botão de responder no sistema:** tire, ou construa a função antes.
- **business_management sem tela de ativos do portfólio:** diga na descrição qual permissão principal precisa dela, ou tire.
- **leads_retrieval sem o Access Tier cheio:** o envio dessa permissão não fecha.
- **Human Agent sem conversa real entre 24 horas e 7 dias,** ou com envio automático.
- **instagram_* e instagram_business_* juntas** no mesmo login.
- **Permissão "para o futuro":** a Meta recusa pedido de acesso que o app ainda não usa.
- **Mesma descrição colada em vários cards.**
- **WhatsApp com um vídeo para duas permissões** ou print no lugar da gravação.

## 6. Como apresentar o plano (Etapa 2)

```
Plano de acessos . {APP} . Meta

Modo de conexão: Facebook Login for Business (cada cliente conecta as contas dele)
Token: de acesso do usuário

Permissões ({N})
- pages_show_list: mostra a lista de Páginas da pessoa para ela escolher qual conectar. Por quê: base de tudo (E1).
- pages_manage_posts: publica e agenda posts na Página. Por quê: o seu publicador (E6).
- ...

Recursos
- Human Agent: resposta humana entre 24 horas e 7 dias. Por quê: a loja não abre no domingo (E12).

Fora deste envio, e por quê
- Marketing API Access Tier: só depois de 500 chamadas em 15 dias.

Autorizações marcadas: J1, J2

1 - Aprovo o plano
2 - Quero mudar (diga o que tirar ou incluir)
```

Se o usuário quiser incluir algo que o sistema não usa, explique o risco em uma frase e pergunte de novo. Se ele insistir, registre na Ficha e siga (a decisão é dele), mas avise que a permissão sem uso tende a ser recusada.
