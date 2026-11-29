# Manual Meta . vp-app-approval

Tudo o que a skill precisa saber para aprovar um app na Meta. Conferido em 30/10/2026 nas páginas oficiais da seção 20. A Meta muda telas, nomes e regras com frequência: em dúvida, abra a página oficial e use o que estiver lá. Os nomes de tela aparecem em inglês e, entre parênteses, a tradução provável do painel em português (o texto exato pode variar).

## 1. Como a aprovação funciona (em linguagem de dono)

- **App:** o cadastro do sistema na Meta. É ele que pede acesso às Páginas, ao Instagram, aos anúncios e ao WhatsApp, e é o nome dele que aparece na janela de login.
- **Acesso padrão (Standard Access):** todo app já nasce com ele. Só funciona para quem tem função no app (administrador, desenvolvedor, testador) e para os ativos da própria empresa.
- **Acesso avançado (Advanced Access):** libera a permissão para qualquer pessoa ou empresa. Exige **App Review** (análise) e **verificação da empresa**. É o que um sistema que atende clientes precisa.
- **App Review:** a Meta testa o app para ver se ele usa de verdade cada permissão pedida. Se o analista não consegue entrar no app, o envio inteiro é recusado. Se entra mas não consegue testar uma permissão, só aquela é recusada.
- **Verificação da empresa (Business Verification):** a Meta confere documentos da empresa. Obrigatória para acesso avançado.
- **Modo do app:** todo app nasce em **Development** (desenvolvimento), visível só para quem tem função. Depois da aprovação, a página **Publish** (Publicar) coloca o app no ar para todos (modo Live).
- **Data Use Checkup (Verificação de Uso de Dados):** revisão anual obrigatória para apps publicados com caso de uso ou com acesso avançado. Também é exigida antes de publicar.
- **Data handling questions (Perguntas sobre tratamento de dados):** questionário sobre quem processa os dados, quem controla e pedidos de autoridades. Faz parte da análise e da revisão anual.
- **Tech Provider (provedor de tecnologia):** app que atende outras empresas. A Access Verification, que era uma etapa extra para esses apps, foi aposentada em 9/10/2026. Continuam valendo a verificação da empresa, o App Review das permissões avançadas, o Data Use Checkup e as perguntas de tratamento de dados.

## 2. Requisitos antes de começar

- Conta pessoal do Facebook do dono, com 2FA, registrada como desenvolvedora em developers.facebook.com (no primeiro acesso a Meta pede para aceitar os termos e confirmar telefone ou e-mail).
- Portfólio empresarial (antigo Business Manager) da empresa, com o dono como administrador.
- Verificação da empresa concluída ou iniciada (sem ela não há acesso avançado).
- Site com página inicial, política de privacidade, termos e instruções de exclusão de dados, abrindo sem login.
- Ícone do app 1024x1024.
- Sistema com as telas que usam cada permissão, chamando a API de verdade, e uma conta de teste para o analista.
- Ativos reais da empresa para os testes e os vídeos: Página, Instagram profissional, conta de anúncios, número de WhatsApp (o que o sistema usar).

## 3. Criar o app

Endereço: `https://developers.facebook.com/apps/creation/`. Passos da tela:

1. **App details (Detalhes do app):** nome do app e e-mail de contato. O nome não pode ter "Facebook", "FB" nem partes da marca ("Face", "Book") ou de Instagram e WhatsApp. O e-mail recebe os avisos da análise.
2. **Use cases (Casos de uso):** escolha os casos de uso do sistema. Os incompatíveis ficam cinza. Caso de uso não sai depois de criado (dá para acrescentar compatíveis). Nomes vistos em 2026 (podem variar):
   - "Manage everything on your Page" (Páginas)
   - "Manage messaging & content on Instagram" (Instagram)
   - "Engage with customers on Messenger from Meta" (Messenger)
   - "Connect with customers through WhatsApp" (WhatsApp)
   - "Create & manage ads with Marketing API" (anúncios)
   - "Measure ad performance data with Marketing API" (relatórios de anúncios)
   - "Capture & manage ad leads with Marketing API" (leads)
   - "Authenticate and request data from users with Facebook Login" (login de consumidor)
   - "Other" (outro)
3. **Business (Empresa):** ligue o portfólio empresarial. Dá para criar um ou deixar para depois, mas o acesso avançado exige portfólio verificado.
4. **Requirements (Requisitos):** a tela lista o que cada caso de uso exige (App Review, verificação).
5. **Overview (Visão geral):** confira e crie. A Meta pode pedir a senha de novo (humano).

Ao criar, o caso de uso já traz as permissões obrigatórias (não saem) e algumas opcionais (podem sair ou entrar durante o desenvolvimento). Exemplo oficial: "Manage everything on your Page" traz business_management, pages_show_list e public_profile como obrigatórias.

## 4. Configurações básicas (App settings > Basic, Configurações do app > Básico)

| Campo | Regra |
|---|---|
| App ID | Gerado na criação. Vai no código do sistema e no prompt do Claude Code. Não é segredo |
| App Secret | Segredo do app. Fica só com o dev, no servidor. A skill nunca clica em "Show" |
| Display name (Nome de exibição) | Obrigatório para publicar. Sem marcas da Meta |
| App domains (Domínios do app) | Domínio e subdomínios do sistema e do site |
| Contact email (E-mail de contato) | Obrigatório. Recebe os avisos da análise. Alguém lê todo dia |
| Privacy Policy URL | Aparece para o usuário na janela de autorização. Pública, sem login |
| Terms of Service URL | Obrigatório para publicar |
| User data deletion (Exclusão de dados do usuário) | Um link de instruções de exclusão ou uma URL de callback. Um dos dois é obrigatório |
| App icon (Ícone do app) | Obrigatório para publicar. Envie 1024x1024 (a tela aceita de 512x512 a 1024x1024, até 5 MB, JPG, GIF ou PNG). Sem logo da Meta |
| Category (Categoria) | Obrigatória para publicar |
| App purpose (Finalidade) | "Yourself or your own business" (só quem tem função) ou "Clients" (outras empresas) |
| Business verification (Verificação da empresa) | Atalho para iniciar a verificação ligada ao app |
| Data Protection Officer | Só para empresa que precisa de DPO pela GDPR (Europa) |
| Platform (Plataforma) | "Add platform" (Adicionar plataforma) > Website > URL do site. App de iPhone ou Android pede bundle ID, nome do pacote e key hash, que vêm do dev |

Abaixo dos campos pode aparecer um aviso de que o app não está qualificado para envio. Cada item desse aviso é pendência.

## 5. Configurações avançadas (Advanced)

Restrições de idade e de país e versão da API. Deixe sem restrição de país (restrição geográfica bloqueia o analista, que não está no Brasil). Não mexa em versão de API sem pedido do dev.

## 6. Casos de uso e permissões

Menu **Use cases** (Casos de uso) > caso de uso > **Customize** (Personalizar) > **Permissions and features** (Permissões e recursos). Para cada permissão do plano: **Add** (Adicionar). Tire as opcionais que não estão no plano. Permissão sem uso derruba o envio.

## 7. Facebook Login for Business

O login recomendado pela Meta para sistemas que atendem empresas. O cliente clica em "Continue with Facebook" no sistema, escolhe quais Páginas, Instagram e contas de anúncios libera, e o sistema recebe o acesso.

**Configuração (Facebook Login for Business > Configurations > Create configuration):**

1. **Nome:** "{APP} Login".
2. **Variação de login:** General (Geral), quando a tela perguntar. Existem modelos prontos para WhatsApp Embedded Signup e Instagram.
3. **Tipo de token:**
   - **User access token** (token de acesso do usuário): o cliente entra com o Facebook dele. Bom para ações feitas na hora, pela pessoa.
   - **System-user access token** (token do usuário do sistema): o cliente entra pelo portfólio empresarial dele; o token não expira por padrão; serve para o sistema trabalhar sozinho no servidor. Exige que o cliente tenha portfólio, que o seu app esteja num portfólio que você controla e que o login venha da web.
4. **Validade do token**, quando a tela perguntar.
5. **Ativos:** só os que o sistema usa (Páginas, contas de anúncios, contas do Instagram, e outros que a tela oferecer).
6. **Permissões:** exatamente as do plano.
7. Criar. A tela mostra o **Configuration ID** (config_id). Ele substitui o `scope` no código do login e vai no prompt do Claude Code. Não é segredo.

Regras oficiais que importam: toda permissão pedida no login precisa ser concedida, senão o app não recebe nenhuma; email e public_profile não podem ser pedidos sozinhos; o app precisa de acesso avançado em public_profile antes de ser publicado para gente de fora.

**Configurações do login (Facebook Login for Business > Settings):**

| Campo | Valor |
|---|---|
| Client OAuth login | Sim |
| Web OAuth login | Sim |
| Enforce HTTPS | Sim |
| Use Strict Mode for redirect URIs | Sim |
| Valid OAuth Redirect URIs | `{APP_URL}/api/meta/callback` (contrato de rotas) |
| Login with the JavaScript SDK | Sim, se o dev usar o SDK JavaScript |
| Allowed Domains for the JavaScript SDK | `{APP_URL}` |
| Deauthorize callback URL | `{APP_URL}/api/meta/deauthorize` |
| Data Deletion Request URL | `{APP_URL}/api/meta/data-deletion` (quando o dev publicar) |

**System User do portfólio da agência (sem botão de login):** quando a agência opera ativos que os clientes já compartilharam com o portfólio dela. O administrador gera o token no portfólio; a skill não gera tokens. Nesse modo, a resposta "Is Facebook Login integrated" é **No** e não pode existir botão de login do Facebook visível no sistema.

## 8. Webhooks

Avisos automáticos que a Meta manda para o sistema (mensagem nova, comentário, lead). Menu: no caso de uso, **Customize** > **Webhooks**, ou nas configurações do Messenger, Instagram ou WhatsApp.

- Campos: **Callback URL** (`{APP_URL}/api/meta/webhook`) e **Verify token** (gerado pelo dev, guardado no servidor; o humano cola no campo).
- Ao salvar, a Meta chama a URL na hora: o endpoint precisa estar no ar e responder o `hub.challenge`.
- Assine só os campos usados. Exemplos: Página (messages, messaging_postbacks, feed, leadgen), Instagram (messages, comments), WhatsApp (messages).
- O dev valida a assinatura `X-Hub-Signature-256` em cada aviso.

## 9. Funções do app e contas de teste

- **App roles (Funções do app):** Administrator, Developer, Tester. Quem tem função usa o app em desenvolvimento com acesso padrão.
- Para gravar os vídeos, use uma conta do Facebook com função no app (a do dono serve). Se outra pessoa gravar, adicione como Testador; ela aceita o convite em `https://developers.facebook.com/requests/`.
- **Nunca conta falsa.** A Meta recusa o envio inteiro se as credenciais forem de conta falsa.
- **Nunca credencial pessoal da Meta no envio.** Os analistas usam as contas de teste deles para o login do Facebook. O que o envio leva é a conta de teste **do sistema** (e-mail e senha do painel do cliente).

## 10. Teste (Testing)

A página **Testing** (Teste) lista os casos de uso e as permissões com requisito de teste. Regra oficial: pelo menos uma chamada de API com sucesso para cada permissão de acesso avançado, feita nos 30 dias antes do envio (pelo sistema ou pelo Graph API Explorer). Sem a chamada registrada, o botão de pedir acesso avançado fica cinza; o registro pode levar até 1 ou 2 dias para aparecer. Por isso o prompt do Claude Code manda o sistema executar cada função uma vez com a conta conectada.

## 11. Verificação da empresa

- **Onde:** Configurações do negócio (`https://business.facebook.com/settings`) > Central de Segurança (Security Center) > Iniciar verificação. Ou em Configurações do app > Básico > Verificação.
- **Quem:** só um administrador do portfólio conclui.
- **Dados:** razão social exatamente como no documento, endereço, telefone e site. Nome, endereço e telefone precisam bater com os documentos (diferença é a causa mais comum de recusa).
- **Documentos:** a lista oficial aparece na tela e muda por país. No Brasil costuma servir o Comprovante de Inscrição do CNPJ e o contrato social, mais um documento com endereço ou telefone no nome da empresa (conta de consumo ou extrato bancário da PJ). Documento vencido ou editado é recusado.
- **Contato de confirmação:** e-mail no domínio da empresa, telefone, SMS, WhatsApp ou verificação do domínio.
- **Prazo:** costuma levar de alguns dias a cerca de duas semanas (relatos). Pode pedir mais documentos.
- **Na skill:** a skill preenche os campos; o humano anexa os documentos e clica em enviar.

## 12. A análise por dentro (Rodada 2)

Fluxo oficial: em **Testing** ou em **App Review > Permissions and Features** (Análise do app > Permissões e recursos), clique em **Request advanced access** (Solicitar acesso avançado) em cada permissão do plano e depois em **Continue the request** (Continuar a solicitação). O rascunho do envio fica em **App Review > Requests** (Solicitações) e tem estas partes:

### 12.1 Data handling questions (Perguntas sobre tratamento de dados)

Aparece quando a empresa já é verificada. A resposta é avaliada na hora (até 30 segundos). Perguntas e opções oficiais:

1. Há processadores de dados ou prestadores de serviço (inclusive empresas do próprio grupo) com acesso aos dados da Meta? Sim ou Não. Se sim, liste cada um.
2. Para cada um, a categoria do serviço: Analytics and measurements; Advertising; Goods and services for purchase; IT solutions and services, including cloud storage and processing; Research and academics; Legal and law enforcement; Other. Para hospedagem e banco de dados (Vercel, Supabase, AWS, Google Cloud), a categoria é "IT solutions and services, including cloud storage and processing".
3. Para cada um, os países onde processa os dados.
4. Quem é o responsável (controlador) pelos dados: nome da empresa.
5. País do controlador.
6. Nos últimos 12 meses, entregou dados pessoais de usuários a autoridades por pedido de segurança nacional? Opções: No; Yes (cerca de 10 ou menos; 11 a 100; 101 a 1.000; mais de 1.000); proibido por lei ou política de responder.
7. Quais políticas a empresa tem para pedidos de autoridades: revisão obrigatória da legalidade; previsão de contestar pedido ilegal; minimização de dados; documentação dos pedidos; proibido de responder; nenhuma das anteriores.

Responda só com o briefing (H1 a H4). Marque as políticas do item 7 só se a empresa adotou (o modelo está em `paginas-legais.md`). Se houver outro app da empresa com as mesmas respostas, a tela pode oferecer preencher automaticamente: use e revise campo por campo.

### 12.2 Complete app settings (Concluir as configurações do app)

Ícone, URL da política de privacidade, finalidade do app (Clients ou Yourself or your own business), categoria e e-mail de contato principal.

### 12.3 Complete app verification (Concluir a verificação do app)

- **Is Facebook Login integrated?** (o login da Meta está integrado?): **Yes** quando o sistema tem o botão "Continue with Facebook"; **No** no modo System User. Precisa bater com as descrições.
- **Platform settings:** Website, com a URL do sistema, e as instruções de como o analista acessa o app.
- **Instruções para o analista:** use o modelo da seção 12.5. A senha da conta de teste aparece **uma vez**, nas instruções. Se houver campo separado de código de acesso ou pagamento, ele diz que não há plano pago e que o login está nas instruções acima.

### 12.4 Requested permissions and features (Permissões e recursos solicitados)

Um card por permissão ou recurso, cada um com:

1. **Descrição** em inglês, única, específica (modelos em `permissoes-meta.md`). Responda: como ajuda o usuário, por que o app precisa, como usa os dados e por que o app fica pior sem ela, mais onde fica a tela e como testar.
2. **Concordância** com o uso permitido (caixa "I agree"): a skill marca com a autorização J1.
3. **Vídeo** (screencast): o humano sobe. Permissão sem vídeo não é aprovada.
4. Casos especiais: pages_messaging tem campo de instruções e seletor de Página de teste; no WhatsApp a Meta sugere uma descrição por IA, que deve ser trocada pelo texto real; email e public_profile costumam pedir só a concordância.

### 12.5 Modelo das instruções para o analista (em inglês)

```
{APP} is a {TYPE OF SOFTWARE} developed and operated by {COMPANY LEGAL NAME} ({CITY}, {COUNTRY}). {ONE SENTENCE: WHO USES IT AND WHAT THEY DO WITH IT}.

HOW TO ACCESS THE APP
1) Open {LOGIN URL}
2) Email: {TEST EMAIL}
3) Password: [PASSWORD]
The reviewer account is ready to use: no sign-up, no email code, no 2FA, no captcha and no payment. It stays active during the whole review.

META ASSETS
{FACEBOOK LOGIN: Each business connects its own Facebook Page, Instagram professional account and ad account in {EXACT PATH} by clicking "Continue with Facebook" and choosing which assets to share. The reviewer account is already connected to a real Page ({PAGE NAME}), Instagram account (@{IG}) and ad account ({AD ACCOUNT}) owned by {COMPANY}, so every feature can be tested right after logging in. You can also click "Continue with Facebook" with your own test user to see the full authorization flow.}
{SYSTEM USER: There is no Facebook Login button. Clients share their assets with our Meta business portfolio and {APP} accesses them server to server with a System User access token. The connected assets are listed in {EXACT PATH}.}

HOW TO TEST EACH PERMISSION
- {permission}: open {PATH}, {ACTION}. Expected result: {RESULT, e.g. the reply appears under the comment on the Page}.
- ...

NOTES
- Every publish, reply, message and ad change is made by a person who clicks a confirmation button. Nothing is sent or published automatically.
- Please mark test content with "Meta review test".
```

### 12.6 Submit for review (Enviar para análise)

O envio aceita os Termos de Integração da Plataforma. **Só com o OK explícito do dono** (regra 6). Se a Meta pedir a senha, o humano digita.

## 13. Depois do envio

- **Prazo:** a Meta diz que costuma processar em menos de uma semana, muitas vezes em 2 a 3 dias; em picos demora mais. No WhatsApp, a média informada é de cerca de 24 horas.
- **Acompanhamento:** avisos no sino (Alerts) e em App Review > Requests. O e-mail de contato também recebe.
- **Durante a análise:** não edite o app. Mudar configurações pode exigir nova análise.
- **Aprovação parcial:** é comum. O que foi aprovado fica; o recusado volta com o motivo.
- **Recusa:** abra o feedback do envio (abre em aba nova), use `biblioteca-de-recusas.md`, corrija só o apontado e reenvie. "Request again" (Solicitar novamente) cria rascunho com o texto antigo (regra 13).
- **Aprovado:** a página **Publish** (Publicar) mostra os requisitos e o botão de publicar. Publicar só com OK explícito. Dados de teste criados em desenvolvimento ficam visíveis para todos depois de publicar.

## 14. Data Use Checkup e renovação

- Anual, obrigatório para app publicado com caso de uso ou com acesso avançado, e exigido antes de publicar.
- Pede: revisar as permissões aprovadas, certificar que o app segue o uso permitido e os Termos da Plataforma, responder as perguntas de tratamento de dados e dar instruções de teste.
- A aba de renovação pede a certificação de cada permissão aprovada que o app ainda usa. A skill marca com J1. Permissão que o app não usa mais: avise o dono (tirar é decisão dele).
- Não fazer pode custar o acesso à API.

## 15. Marketing API Access Tier

- **Acesso limitado** (padrão): só para desenvolvimento, limite apertado por conta de anúncios, 1 usuário do sistema.
- **Acesso completo:** limites folgados, 10 usuários do sistema. Exige pelo menos 500 chamadas com sucesso nos últimos 15 dias e erro abaixo de 15% nas últimas 500 chamadas.
- **Como pedir:** no painel, **+ Upgrade** no recurso Marketing API Access Tier, quando o contador estiver cheio. Depois, ads_read ou ads_management com acesso avançado.
- **Regra:** quem só mexe na própria conta de anúncios fica no acesso padrão de ads_read e ads_management. Contas de clientes pedem acesso avançado. Toda chamada, em qualquer nível, é sobre dado real.

## 16. WhatsApp Business Platform

- **Só o número da própria empresa:** app com o caso de uso "Connect with customers through WhatsApp", conta do WhatsApp Business, número e token permanente de usuário do sistema (gerado pelo administrador). Em geral, sem App Review, porque o acesso é aos ativos da própria empresa.
- **Sistema que conecta o WhatsApp dos clientes (Tech Provider):** caso de uso WhatsApp > Customize > Tech Provider onboarding; verificação da empresa antes de tudo; App Review com acesso avançado em whatsapp_business_messaging e whatsapp_business_management; dois vídeos (mensagem enviada pelo app e recebida no WhatsApp; criação de um modelo de mensagem, pelo app ou pelo Gerenciador do WhatsApp); cadastro dos clientes pelo Embedded Signup; webhooks; cartão de crédito do cliente na conta.
- **Regras do vídeo:** cada permissão com descrição e vídeo próprios; não misture permissões de usos diferentes num vídeo; print não vale.
- **Janela de 24 horas:** fora dela, só modelo aprovado.

## 17. Instagram: dois caminhos

| | Instagram com Facebook Login for Business | Instagram com login do Instagram |
|---|---|---|
| Página do Facebook ligada | Obrigatória | Não precisa |
| Login | Facebook | Instagram |
| Permissões | instagram_basic, instagram_manage_messages, instagram_manage_comments, instagram_content_publish, instagram_manage_insights, mais pages_show_list e pages_read_engagement | instagram_business_basic, instagram_business_manage_messages, instagram_business_manage_comments, instagram_business_content_publish |
| Quando usar | Sistema que também mexe com Página ou anúncios | Sistema só de Instagram |

As duas exigem conta profissional (empresa ou criador) e, para atender contas de outras pessoas, App Review e verificação da empresa.

## 18. Messenger e Instagram: janela de 24 horas e Human Agent

- A empresa responde livremente até 24 horas depois da última mensagem do cliente.
- Depois disso, só com etiqueta. A HUMAN_AGENT (recurso Human Agent, aprovado na análise) permite resposta humana até 7 dias depois da última mensagem do cliente, quando o problema não se resolveu na janela (exemplo oficial: empresa fechada no fim de semana).
- Etiqueta nunca para promoção. Contato só com consentimento, e pedido de saída respeitado na hora.

## 19. Regras de marca (nome e ícone)

- Nome sem "Facebook", "FB" ou partes da marca que sugiram a Meta (ex.: "Face", "Book"). "Works with Facebook" ou "Log in with Facebook" como descrição é aceito.
- Ícone próprio, sem o "f", sem a palavra Facebook, sem outros símbolos da Meta, do Instagram ou do WhatsApp.
- Botão de login: o oficial do SDK, nunca uma imitação da tela de login do Facebook.

## 20. Páginas oficiais (conferidas em 30/10/2026)

- App Review (visão geral): https://developers.facebook.com/docs/app-review
- Guia de envio: https://developers.facebook.com/docs/app-review/submission-guide
- Gravação de tela: https://developers.facebook.com/docs/app-review/submission-guide/screen-recordings
- Erros comuns: https://developers.facebook.com/docs/app-review/submission-guide/common-mistakes
- Introdução e prazos: https://developers.facebook.com/docs/app-review/introduction
- Logos e marcas: https://developers.facebook.com/docs/app-review/resources/logos
- Níveis de acesso: https://developers.facebook.com/docs/graph-api/overview/access-levels
- Permissões: https://developers.facebook.com/docs/permissions/reference
- Recursos (features): https://developers.facebook.com/docs/apps/features-reference
- Criar app e casos de uso: https://developers.facebook.com/docs/development/create-an-app
- Painel do app: https://developers.facebook.com/documentation/development/create-an-app/app-dashboard
- Configurações básicas: https://developers.facebook.com/docs/development/create-an-app/app-dashboard/basic-settings
- Modos do app: https://developers.facebook.com/docs/development/build-and-test/app-modes
- Callback de exclusão de dados: https://developers.facebook.com/docs/development/create-an-app/app-dashboard/data-deletion-callback
- Verificação da empresa: https://developers.facebook.com/docs/development/release/business-verification
- Data Use Checkup: https://developers.facebook.com/docs/development/maintaining-data-access/data-use-checkup
- Perguntas de tratamento de dados: https://developers.facebook.com/docs/development/release/data-handling-questions/questions-preview
- Facebook Login for Business: https://developers.facebook.com/docs/facebook-login/facebook-login-for-business
- Marketing API, acesso e Access Tier: https://developers.facebook.com/docs/marketing-api/overview/authorization
- WhatsApp, App Review: https://developers.facebook.com/docs/whatsapp/solution-providers/app-review
- WhatsApp, Tech Provider: https://developers.facebook.com/documentation/business-messaging/whatsapp/solution-providers/get-started-for-tech-providers
- Instagram, visão geral: https://developers.facebook.com/docs/instagram-platform/overview
- Fim da Access Verification (9/10/2026): https://developers.facebook.com/blog/post/2026/10/09/retiring-access-verification-for-tech-provider-apps
- Termos da Plataforma: https://developers.facebook.com/terms
- Políticas de Desenvolvedor: https://developers.facebook.com/devpolicy
- Índice completo da documentação (para buscar o que mudou): https://developers.facebook.com/documentation/development/llms.txt
