# Prompt para o Claude Code . vp-app-approval

Modelo do entregável `{APP} - Prompt Claude Code.md`: o pedido completo para o Claude Code (ou um dev) montar as telas e os fluxos que o analista vai testar e que os vídeos vão mostrar. Quem não programa só cola o arquivo no Claude Code, dentro da pasta do sistema.

## 1. Como a skill monta o arquivo

1. Copie o modelo da seção 3 (entre as marcas de início e fim).
2. Troque todas as chaves pelos dados da Ficha: nome do app, empresa, domínios, App ID, config_id, Client ID, permissões, escopos, ativos de teste, e-mail da conta do analista.
3. Mantenha só as seções das permissões e escopos do plano. Apague as outras.
4. Nunca coloque senha, segredo ou token no arquivo. Onde precisar, o texto manda usar variável de ambiente.
5. Salve como `{APP} - Prompt Claude Code.md`.
6. Se a sessão for o Claude Code dentro do repositório do sistema, ofereça rodar o prompt ali mesmo, como tarefa de desenvolvimento, depois do OK do usuário. Se não, entregue o arquivo com a frase: "Abra o Claude Code na pasta do seu sistema e cole este arquivo inteiro."

## 2. Contrato de rotas (padrão)

A skill usa estes endereços nos painéis da Meta e do Google já na Rodada 1, e o prompt manda o sistema usar os mesmos. Assim o painel e o código batem sem ninguém precisar combinar nada. Se o sistema já tem rotas próprias, use as dele e atualize a Ficha.

| Uso | Endereço |
|---|---|
| Sistema (APP_URL) | `https://app.{dominio}` (ou o endereço atual do sistema) |
| Site (SITE_URL) | `https://{dominio}` |
| Login do sistema (conta do analista) | `{APP_URL}/login` |
| Meta: retorno do login (OAuth redirect URI) | `{APP_URL}/api/meta/callback` |
| Meta: desautorização | `{APP_URL}/api/meta/deauthorize` |
| Meta: callback de exclusão de dados | `{APP_URL}/api/meta/data-deletion` |
| Meta: status da exclusão | `{APP_URL}/data-deletion/status` |
| Meta: webhook | `{APP_URL}/api/meta/webhook` |
| Google: retorno do login (redirect URI) | `{APP_URL}/api/google/callback` |
| Página inicial | `{SITE_URL}/` |
| Política de privacidade | `{SITE_URL}/privacy` |
| Termos de uso | `{SITE_URL}/terms` |
| Instruções de exclusão de dados | `{SITE_URL}/data-deletion` |

## 3. O modelo

=== INÍCIO DO PROMPT ===

# {APP} . Telas e fluxos para a aprovação na Meta e no Google

Você vai construir (ou ajustar) as telas e os fluxos do sistema {APP} que a Meta (App Review) e o Google (verificação OAuth) precisam testar. O analista entra com uma conta de teste e reproduz cada função. Cada tela precisa funcionar de verdade, com chamadas reais às APIs.

## 1. Contexto

- **Empresa:** {RAZÃO SOCIAL} ({CIDADE}, {PAÍS})
- **O que o {APP} faz:** {FRASE DO BRIEFING B2}
- **Sistema:** {APP_URL} · **Site:** {SITE_URL}
- **Stack:** use a stack que o projeto já tem. Se estiver começando do zero, use Next.js (App Router) com TypeScript, Postgres (Supabase) e deploy na Vercel.
- **Meta:** App ID {APP_ID} · config_id do Facebook Login for Business {CONFIG_ID} · Graph API na versão que o painel do app mostrar
- **Permissões Meta do plano:** {LISTA}
- **Google:** Project ID {PROJECT_ID} · Client ID {CLIENT_ID}
- **Escopos Google do plano:** {LISTA}
- **Ativos reais de teste:** Página {PAGE NAME} · Instagram @{IG} · conta de anúncios {AD ACCOUNT} · WhatsApp {NUMBER}
- **Conta do analista:** {TEST EMAIL}

## 2. Regras inegociáveis (é o que os analistas avaliam)

1. **Tudo real.** Nenhuma tela com dado fixo, simulado ou congelado na versão avaliada. Cada função chama a API de verdade e mostra o resultado real.
2. **Interface em inglês**, ou com seletor EN/PT abrindo em inglês para a conta do analista.
3. **Pessoa no comando.** Publicar, responder, enviar mensagem, enviar e-mail e mexer em anúncio só acontecem depois de uma confirmação humana explícita: caixa "I reviewed this" marcada e clique no botão de ação. IA pode sugerir rascunho, nunca enviar. Nada automático.
4. **Login oficial, nunca imitação.** Meta: botão "Continue with Facebook" do SDK oficial, com o config_id (nunca um formulário pedindo a senha do Facebook). Google: botão "Sign in with Google" do Google Identity Services, nas regras de marca do Google.
5. **Ativo sempre identificado.** Toda Página, conta do Instagram, conta de anúncios, número de WhatsApp ou conta Google conectada aparece com nome, foto e ID.
6. **Selo do acesso.** Em cada tela que usa uma permissão ou escopo, mostre um selo discreto "Meta permission: {nome}" ou "Google scope: {nome}". Ele aparece para a conta do analista e quando a URL tem `?review=1`.
7. **Segredos só no servidor.** META_APP_SECRET, GOOGLE_CLIENT_SECRET, META_WEBHOOK_VERIFY_TOKEN e a chave de criptografia dos tokens ficam em variáveis de ambiente. Nunca no repositório, no front-end, em log ou em resposta de API. Peça ao dono para colocar os valores no painel da hospedagem; não peça os valores no chat.
8. **Tokens protegidos.** Tokens e refresh tokens criptografados no banco. Chamadas da Meta no servidor com `appsecret_proof`. Parâmetro `state` em todo fluxo OAuth. Webhook da Meta valida `X-Hub-Signature-256`.
9. **Só o que foi pedido.** Peça exatamente as permissões e os escopos do plano. No Google, autorização incremental (cada escopo pedido na hora em que a função é usada, com `include_granted_scopes=true`).
10. **Desconectar.** Cada integração tem botão "Disconnect": na Meta, remove as permissões (`DELETE /me/permissions`) e apaga os tokens; no Google, revoga o token (`https://oauth2.googleapis.com/revoke`) e apaga.
11. **Nada de publicar sem o dono.** Deploy em produção só com o OK do dono.

## 3. Endereços (use exatamente estes)

{TABELA DO CONTRATO DE ROTAS, PREENCHIDA}

## 4. Conta do analista

- E-mail: {TEST EMAIL}. A senha é definida pelo dono, nunca por você: crie a conta sem senha no código (convite, link de definição de senha ou variável de ambiente temporária que o dono apaga depois) e nunca grave a senha no repositório nem em log.
- Entra direto no painel: sem cadastro, sem código por e-mail, sem 2FA, sem captcha, sem onboarding, sem plano pago, sem bloqueio por país. Não expira e não troca a senha sozinha.
- Já fica conectada aos ativos reais de teste (Página, Instagram, conta de anúncios, WhatsApp, conta Google), para o analista testar tudo logo depois do login.
- Acesso a todas as telas da seção 5 e 6.

## 5. Telas da Meta (só as do plano)

Para cada tela: rota, o que mostra, a ação, a chamada da API e o critério de pronto (o resultado aparece no Facebook, no Instagram, no WhatsApp ou no Gerenciador de Anúncios).

### 5.1 Conectar (Facebook Login for Business) · pages_show_list, instagram_basic
- Rota: /integrations/meta
- Botão oficial "Continue with Facebook" com o config_id {CONFIG_ID} (o config_id substitui o `scope`). Troca do `code` por token no servidor.
- Lista Páginas (`/me/accounts`), a conta do Instagram de cada Página (`instagram_business_account`) e as contas de anúncios (`/me/adaccounts`), com nome, foto e ID. A pessoa marca o que conectar.
- Se houver webhooks: assina a Página (`POST /{page-id}/subscribed_apps` com os campos usados).
- Pronto: depois da autorização, os ativos escolhidos aparecem conectados, com nome, foto e ID, e o botão Disconnect funciona.

### 5.2 Ativos do portfólio · business_management
- Rota: /meta/assets
- Seletor de portfólio (`/me/businesses`) e, para o escolhido, Páginas, contas de anúncios e contas do Instagram do portfólio, com nome e ID.
- Pronto: os ativos do portfólio aparecem iguais aos das Configurações do negócio.

### 5.3 Caixa de mensagens · pages_messaging, instagram_manage_messages, Human Agent
- Rota: /meta/inbox
- Conversas do Messenger e do Direct (`/{page-id}/conversations` com `platform=messenger` ou `instagram`) e mensagens novas pelo webhook.
- Compositor: resposta enviada com a Send API (`POST /{page-id}/messages`) só no clique em "Send".
- Human Agent (se estiver no plano): mostra a data e a hora da última mensagem do cliente; entre 24 horas e 7 dias, mostra o aviso "Human agent reply" e envia com `messaging_type=MESSAGE_TAG` e `tag=HUMAN_AGENT`; acima de 7 dias, bloqueia o envio. A mensagem enviada leva um selo "Human agent".
- Pronto: a resposta aparece no Messenger ou no Direct do Instagram.

### 5.4 Comentários · pages_read_user_content, pages_manage_engagement, instagram_manage_comments
- Rota: /meta/comments
- Posts da Página e comentários de cada post (`/{post-id}/comments`); posts e comentários do Instagram (`/{ig-media-id}/comments`).
- Ações, cada uma com confirmação dentro da página (nunca alerta do navegador): responder (`POST /{comment-id}/comments`; no Instagram, `POST /{ig-comment-id}/replies`), ocultar (Facebook `is_hidden`; Instagram `hide`) e apagar (`DELETE`), só as ações do plano.
- Pronto: a resposta aparece embaixo do comentário, no Facebook ou no Instagram.

### 5.5 Publicador · pages_manage_posts, instagram_content_publish
- Rota: /meta/publish
- Imagem, legenda, destino (Página ou Instagram) e agendamento. Caixa "I reviewed this post" e botão "Publish" (ou "Schedule"). "Suggest with AI" só preenche o rascunho.
- Página: `POST /{page-id}/photos` ou `/feed` (agendado com `published=false` e `scheduled_publish_time`). Instagram: `POST /{ig-user-id}/media` e depois `/media_publish`.
- Mostra o link do post publicado.
- Pronto: o post aparece na Página ou no feed do Instagram.

### 5.6 Configurações da Página · pages_manage_metadata
- Rota: /meta/page-settings
- Chave "Real time updates" que assina ou remove a assinatura dos webhooks da Página. {SE O PLANO INCLUIR: campos de categoria e descrição da Página com "Save changes".}
- Pronto: o status da assinatura muda e as mensagens e comentários passam a chegar na hora.

### 5.7 Relatório de anúncios · ads_read
- Rota: /meta/ads
- Seletor de conta de anúncios e período. Insights por campanha (`/act_{id}/insights`, `level=campaign`): gasto, impressões, alcance, cliques, leads e custo por lead, em tabela e gráfico. Link "Open in Ads Manager".
- Cache dos relatórios para não estourar o limite da API.
- Pronto: os números batem com o Gerenciador de Anúncios para o mesmo período.

### 5.8 Criador de campanhas · ads_management
- Rota: /meta/campaigns/new
- Objetivo, orçamento, público básico e criativo. Cria campanha, conjunto, criativo e anúncio sempre com status PAUSED. Pausar, retomar e mudar orçamento com confirmação. Link "View in Ads Manager".
- Pronto: a campanha pausada aparece no Gerenciador de Anúncios.

### 5.9 Leads · leads_retrieval, pages_manage_ads
- Rota: /meta/leads
- Formulários da Página (`/{page-id}/leadgen_forms`) com chave para mandar os leads ao sistema (assinatura `leadgen` da Página). Webhook `leadgen` busca o lead (`/{leadgen-id}`) e cria o contato no CRM.
- Pronto: um lead da ferramenta de teste de leads da Meta aparece na lista com as respostas.

### 5.10 WhatsApp · whatsapp_business_messaging, whatsapp_business_management
- Rota: /meta/whatsapp
- Caixa de conversas (webhook `messages`), resposta de texto dentro da janela de 24 horas e modelo aprovado fora dela.
- Criação de modelo de mensagem (`POST /{waba-id}/message_templates`) com nome, categoria, idioma e texto.
- Se o sistema conecta o WhatsApp dos clientes: cadastro incorporado (Embedded Signup) com a configuração própria do Facebook Login for Business.
- Pronto: a mensagem aparece no aplicativo do WhatsApp; o modelo aparece como enviado para aprovação.

### 5.11 Métricas orgânicas · read_insights ou pages_read_engagement, instagram_manage_insights
- Rota: /meta/insights
- Métricas da Página (`/{page-id}/insights`) e do Instagram (`/{ig-user-id}/insights`) por período.
- Pronto: os números batem com o Meta Business Suite.

### 5.12 Exclusão de dados e desautorização
- `{APP_URL}/api/meta/data-deletion`: recebe o `signed_request` (POST), valida a assinatura HMAC-SHA256 com o App Secret, apaga os dados do `user_id` e responde JSON com `url` (página de status) e `confirmation_code`.
- `{APP_URL}/data-deletion/status`: mostra em linguagem clara o status do pedido pelo código.
- `{APP_URL}/api/meta/deauthorize`: valida o `signed_request` e desconecta o usuário.

### 5.13 Webhook
- `{APP_URL}/api/meta/webhook`: no GET, responde o `hub.challenge` quando o `hub.verify_token` bate com META_WEBHOOK_VERIFY_TOKEN; no POST, valida `X-Hub-Signature-256` e processa só os campos assinados.

## 6. Telas do Google (só as do plano)

### 6.1 Login e conexão
- Botão oficial "Sign in with Google" em /login (se o plano tiver login com Google) e "Connect Google" em /integrations/google.
- Fluxo de servidor com `access_type=offline`, `include_granted_scopes=true` e `state`. Refresh token criptografado.
- Mostra a conta Google conectada (e-mail e foto), os acessos concedidos e o botão "Disconnect" (revoga o token).

### 6.2 Enviar e-mail · gmail.send
- Rota: /google/gmail/compose
- Para, assunto e texto (IA pode sugerir o rascunho). Caixa "I reviewed this email" e botão "Send". Envio com `users.messages.send`.
- Pronto: o e-mail aparece em "Enviados" no Gmail do usuário.

### 6.3 Ler e-mails · gmail.readonly
- Rota: /clients/{id} (aba "Emails")
- Mensagens trocadas com o endereço do cliente (`users.messages.list` com filtro do endereço e `users.messages.get`).
- Pronto: o mesmo e-mail aparece no Gmail.

### 6.4 Agenda · calendar.events
- Rota: /google/calendar
- Criar evento a partir de um agendamento do sistema (`events.insert`), com convidado, e listar os próximos (`events.list`).
- Pronto: o evento aparece no Google Agenda.

### 6.5 Arquivos · drive.file
- Rota: /google/drive
- Botão "Choose from Google Drive" com o Google Picker. O sistema usa só o arquivo escolhido (ou os que ele mesmo cria).
- Pronto: o arquivo escolhido aparece no sistema e o arquivo criado aparece no Drive.

### 6.6 Google Ads · adwords
- Rota: /google/ads
- Contas acessíveis (ListAccessibleCustomers), escolha da conta (com `login-customer-id` quando houver conta de administrador), relatório por campanha (GAQL: custo, cliques, conversões). {SE O PLANO INCLUIR: pausar campanha e mudar orçamento com confirmação.}
- Não envie developer token: os níveis de acesso agora ficam no projeto do Google Cloud.
- Pronto: os números batem com o Google Ads.

### 6.7 Perfil da Empresa · business.manage
- Rota: /google/business-profile
- Contas e locais do usuário, avaliações de cada local e resposta com confirmação ("Publish reply").
- Pronto: a resposta aparece no Perfil da Empresa no Google Maps.

### 6.8 Planilhas · drive.file (ou spreadsheets)
- Rota: /google/reports
- "Export to Google Sheets" cria a planilha no Drive do usuário e atualiza os dados.
- Pronto: a planilha aparece no Drive com os dados.

## 7. Páginas públicas (se faltarem)

Crie no site ({SITE_URL}), abrindo sem login, com o texto do arquivo "{APP} - Páginas legais.md":
- Página inicial que explica o produto, com links para privacidade e termos.
- /privacy (bilíngue, com a seção de dados da Meta, a seção de dados do Google e a declaração de Uso Limitado).
- /terms
- /data-deletion

## 8. Teste final e chamadas registradas

1. Rode cada função uma vez com a conta conectada aos ativos reais (a Meta exige pelo menos uma chamada de API com sucesso por permissão nos 30 dias antes do envio).
2. Teste a conta do analista numa janela anônima: entra direto, vê os ativos e consegue executar cada função.
3. Confira que nenhuma tela usa dado fixo e que nenhum segredo aparece no front-end ou nos logs.

## 9. Relatório de volta (devolva exatamente neste formato)

- URL de login e e-mail da conta do analista (sem senha)
- Caminho exato do botão "Continue with Facebook" e do "Connect Google"
- Rotas criadas e a permissão ou escopo de cada tela
- Para cada permissão ou escopo: passo a passo para testar e data da última chamada com sucesso
- Endereços de webhook, desautorização e exclusão de dados no ar
- Variáveis de ambiente que o dono precisa preencher (só os nomes)
- O que ficou para o dono fazer (definir a senha da conta do analista, colar o verify token no painel da Meta, outros)
- Lista do que mudou

=== FIM DO PROMPT ===

## 4. Depois que o Claude Code devolver o relatório

1. Atualize a Ficha: caminho do botão, rotas, data das chamadas, o que ficou para o dono.
2. Se uma rota mudou, corrija o painel (Meta e Google) na Rodada 2.
3. Siga para a Rodada 2 (`execucao-chrome.md`).
