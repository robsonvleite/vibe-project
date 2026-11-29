# Roteiros dos vídeos . vp-app-approval

O analista da Meta e o do Google tentam **reproduzir** o que o vídeo mostra. Vídeo que não mostra o login, a autorização e o uso de cada permissão (ou escopo) é a recusa mais comum depois da senha errada. Este arquivo traz as regras e o modelo do entregável `{APP} - Roteiros dos vídeos.md`: um roteiro por permissão (Meta) e um trecho por escopo (Google), com os dados reais do usuário.

## 1. Regras que valem para os dois

- **Mesmo app, mesmo nome:** o que aparece no vídeo é o app enviado, com o nome e a marca do cadastro.
- **Começa deslogado:** janela anônima, do zero até o login.
- **Mostra a autorização:** a janela da Meta ou a tela de consentimento do Google, inteira.
- **Mostra o uso:** cada permissão ou escopo em ação, com o resultado conferido na plataforma (o post na Página, o e-mail em "Enviados").
- **Inglês:** interface do sistema em inglês (ou com seletor EN) e legendas em inglês. A tela de consentimento do Google precisa estar em inglês.
- **Nada sensível na tela:** senha só em pontinhos, nenhum token, segredo ou chave. Dados de terceiros (clientes reais) borrados ou de teste.
- **Gravação contínua no fluxo:** pode cortar tempo morto entre trechos, nunca o meio de um fluxo (login, autorização, ação e resultado).
- **Nada de print:** é vídeo, sempre.
- **Rótulo na tela:** a Meta pede para anotar cada permissão onde ela é usada. O jeito mais fácil para quem não edita vídeo: o próprio sistema mostra um selo "Meta permission: {nome}" ou "Google scope: {nome}" na tela que usa o acesso (está no prompt do Claude Code).

## 2. Preparação (para o dono, antes de gravar)

- **Computador:** feche abas e programas, desligue notificações (Mac: Foco; Windows: Não perturbe), esconda a barra de favoritos.
- **Tamanho:** grave em 1080p ou mais. Deixe a janela do navegador com cerca de 1280 a 1440 pixels de largura (a Meta pede monitor com 1440 de largura ou menos), zoom do navegador em 110% a 125% se o texto ficar pequeno, e o cursor grande (Mac: Ajustes > Acessibilidade > Tela > Ponteiro; Windows: Configurações > Acessibilidade > Ponteiro do mouse).
- **Mouse, não teclado:** clique nos botões em vez de atalhos, para o analista acompanhar.
- **Gravador:**
  - **Mac:** Cmd + Shift + 5 > Gravar janela selecionada (ou QuickTime > Nova gravação de tela).
  - **Windows 11:** Ferramenta de Captura (Win + Shift + R) ou Xbox Game Bar (Win + Alt + R).
  - Também servem Loom (exporte em MP4) e OBS.
  - Legenda extra, se quiser: CapCut, Clipchamp ou iMovie.
- **Áudio:** a Meta não ouve o áudio (pode gravar sem som). No Google, narração em voz ou texto ajuda; legenda em inglês já resolve.
- **Contas e ativos prontos:** conta de teste do sistema funcionando, ativos reais conectados (Página, Instagram, conta de anúncios, WhatsApp), conteúdo de teste preparado (um comentário para responder, uma conversa com mais de 24 horas para o Human Agent, um lead de teste).
- **Para a janela de permissões aparecer inteira de novo:**
  - **Meta:** no Facebook da conta que vai gravar, Configurações > Integrações comerciais (Business integrations) > remova o app antes de gravar.
  - **Google:** em `https://myaccount.google.com/connections`, remova o acesso do app antes de gravar.

## 3. Meta: como montar cada vídeo

**Um vídeo por permissão** (e por recurso que pede vídeo). É o caminho mais seguro: o card de cada permissão recebe o vídeo dela, e a regra do WhatsApp proíbe juntar permissões de usos diferentes num vídeo só. Cada vídeo tem três partes:

1. **Abertura (login e autorização),** igual em todos:
   - **Com Facebook Login for Business:** janela anônima > tela de login do sistema > entrar com a conta de teste > ir até {CAMINHO DO BOTÃO} > clicar em "Continue with Facebook" > a janela da Meta mostra o nome **{APP}** > entrar com a conta do Facebook que tem função no app > escolher Página, Instagram e conta de anúncios > conceder as permissões > voltar ao sistema conectado, com nome, foto e ID dos ativos.
   - **Com System User:** janela anônima > login do sistema com a conta de teste > tela de ativos conectados, com nome, foto e ID. Nenhum botão de login do Facebook aparece.
2. **Uso da permissão:** a ação da tabela da seção 5, com o selo da permissão visível.
3. **Resultado na Meta:** o resultado no Facebook, no Instagram, no Messenger, no WhatsApp ou no Gerenciador de Anúncios.

- **Duração:** não há limite oficial. O alvo é de 1 a 3 minutos por vídeo, completo e sem enrolação.
- **Arquivo:** `{app}-{n}-{permissao}.mp4` (ex.: `minhaagencia-03-pages_manage_posts.mp4`).
- **Sem vídeo:** email, public_profile e Marketing API Access Tier em geral pedem só a concordância. Confira no card.
- **Como subir:** App Review > Requests > o rascunho > Requested permissions and features > card da permissão > upload do vídeo > salvar. A skill confere depois que o vídeo ficou salvo.

## 4. Google: como montar o vídeo

O pedido de verificação recebe **um link do YouTube**. Por isso o Google tem um vídeo contínuo, com **um trecho por escopo** (o roteiro tem uma ficha por escopo):

1. **Abertura:** página inicial do site (nome e marca iguais aos do cadastro) > abrir o sistema > clicar em "Sign in with Google" (ou "Connect Google").
2. **Consentimento:** escolher a conta > na tela de consentimento, trocar o idioma para **English** no seletor do canto inferior esquerdo > clicar na barra de endereço e mostrar o trecho `client_id=...apps.googleusercontent.com` (dê zoom) > mostrar o nome do app e cada escopo pedido > Allow (Continuar). Com mais de um cliente OAuth ou mais de um fluxo de consentimento, mostre cada um.
3. **Um trecho por escopo:** a função que usa aquele escopo, com o selo do escopo visível e o resultado conferido no Google (Gmail, Agenda, Drive, Google Ads, Maps).
4. **Fecho (opcional):** a tela de desconectar a conta Google no sistema.

- **Duração:** sem limite oficial; o normal é de 3 a 8 minutos.
- **Publicar:** YouTube > Criar > Enviar vídeo > visibilidade **Não listado**. Título: "{APP} . Google OAuth verification demo". Abra o link numa janela anônima para conferir.
- **Onde vai:** no campo de vídeo do pedido (Data Access ou Verification Center). Se o Google pedir outro vídeo por e-mail, responda o mesmo e-mail com o link novo.

## 5. O que mostrar, por permissão (Meta)

| Permissão ou recurso | Uso a mostrar | Resultado a mostrar |
|---|---|---|
| pages_show_list | A lista de Páginas da pessoa no sistema, com nome, foto e ID | Páginas conectadas |
| pages_read_engagement | Os posts da Página carregados no sistema | O mesmo post na Página |
| pages_manage_metadata | Ligar o recebimento em tempo real (webhooks) ou editar uma configuração da Página | Mensagem ou comentário chegando na hora, ou a configuração mudada na Página |
| pages_messaging | Responder uma conversa do Messenger pelo sistema | A resposta na caixa do Messenger |
| pages_read_user_content | Um comentário de usuário aparecendo no sistema | O comentário no post da Página |
| pages_manage_engagement | Responder (ou ocultar) o comentário pelo sistema, com confirmação | A resposta embaixo do comentário, no Facebook |
| pages_manage_posts | Criar (e editar ou apagar, se pedido) um post, com "I reviewed this post" e Publish | O post na Página |
| pages_manage_ads | A lista de formulários de lead da Página e a assinatura ligada | Formulário com status no sistema |
| read_insights | Relatório de métricas da Página | Mesmos números no Meta Business Suite |
| instagram_basic | A conta do Instagram escolhida na autorização, com @ e ID | A conta conectada |
| instagram_manage_messages | Responder uma mensagem do Direct pelo sistema | A resposta no Direct |
| instagram_manage_comments | Responder (ou ocultar) um comentário do Instagram | A resposta no post do Instagram |
| instagram_content_publish | Publicar uma foto com legenda | O post no feed do Instagram |
| instagram_manage_insights | Relatório de métricas do Instagram | Mesmos números no app do Instagram |
| business_management | Os portfólios e os ativos de cada um no sistema | Ativos com nome e ID |
| ads_read | Relatório de campanhas (gasto, impressões, alcance, cliques) | Mesmos números no Gerenciador de Anúncios |
| ads_management | Criar a campanha pausada, pausar ou mudar orçamento, com confirmação | A campanha no Gerenciador de Anúncios |
| leads_retrieval | Um lead da ferramenta de teste de leads chegando no sistema | O lead com as respostas do formulário |
| whatsapp_business_management | Criar um modelo de mensagem no sistema (ou no Gerenciador do WhatsApp) | O modelo enviado para aprovação |
| whatsapp_business_messaging | Enviar uma mensagem pelo sistema | A mensagem no aplicativo do WhatsApp |
| Human Agent | Conversa com a última mensagem do cliente entre 24 horas e 7 dias, o aviso no compositor, a pessoa digitando e enviando | A mensagem chegando no Messenger ou no Instagram |

## 6. O que mostrar, por escopo (Google)

| Escopo | Uso a mostrar | Resultado a mostrar |
|---|---|---|
| openid, e-mail e perfil | O login com Google e o nome e e-mail no sistema | Usuário logado |
| gmail.send | Escrever o e-mail no sistema, revisar e clicar em enviar | O e-mail em "Enviados" no Gmail |
| gmail.readonly | A função que usa os e-mails (ex.: histórico na ficha do cliente) | O mesmo e-mail no Gmail |
| calendar.events | Agendar no sistema e clicar em "Add to Google Calendar" | O evento no Google Agenda |
| drive.file | Escolher o arquivo no seletor do Google (Picker) e usar no sistema | O arquivo no Drive |
| drive.readonly ou drive | A função que precisa do Drive inteiro | O resultado conferido no Drive |
| adwords | Escolher a conta do Google Ads e ver o relatório (ou pausar uma campanha, com confirmação) | Mesmos números ou status no Google Ads |
| business.manage | Responder uma avaliação, com confirmação | A resposta no Perfil da Empresa no Maps |
| spreadsheets | Exportar o relatório para a planilha | A planilha atualizada no Planilhas Google |

## 7. Modelo do entregável `{APP} - Roteiros dos vídeos.md`

```
# Roteiros dos vídeos . {APP}

Leia antes: regras de gravação (resumo da seção 1), preparação (seção 2) e como subir.

Conta de teste: {TEST EMAIL} (a senha você já tem; ela aparece só em pontinhos)
Ativos: Página {PAGE NAME} · Instagram @{IG} · Conta de anúncios {AD ACCOUNT} · WhatsApp {NUMBER}

## Vídeo 1 . pages_show_list
- Card: pages_show_list · Duração alvo: 1 min · Arquivo: {app}-01-pages_show_list.mp4
- O analista precisa ver: o login completo e as suas Páginas conectadas no sistema.
- Antes de gravar: remova o app em Integrações comerciais do Facebook.

| # | Tela | O que fazer | Legenda na tela (inglês) |
|---|---|---|---|
| 1 | Janela anônima > {LOGIN URL} | Entrar com a conta de teste | Logging in to {APP} with the reviewer account |
| 2 | {PATH DO BOTÃO} | Clicar em "Continue with Facebook" | Connecting Meta assets with Facebook Login for Business |
| 3 | Janela da Meta | Mostrar o nome {APP}, escolher as Páginas e conceder | The business grants access to its Pages |
| 4 | {PATH} | Mostrar a lista com nome, foto e ID | pages_show_list: Pages the user manages, ready to connect |

- Erros a evitar: começar já logado; cortar a janela da Meta; janela mostrando outro nome de app.

## Vídeo 2 . {permissão}
...

## Vídeo do Google (um link, um trecho por escopo)
### Abertura e consentimento
| # | Tela | O que fazer | Legenda |
...
### Trecho . gmail.send
| # | Tela | O que fazer | Legenda |
...

## Como subir
- Meta: App Review > Requests > card da permissão > upload > salvar. Me avise quando subir: eu confiro.
- Google: YouTube como Não listado > me passe o link > eu coloco no pedido.
```

## 8. Erros que derrubam o vídeo

- Começar já logado no sistema ou na Meta.
- Pular a janela de autorização ou mostrar só parte dela.
- Janela de login com o nome de outro app.
- Mostrar a função sem o resultado na plataforma.
- Interface em português sem legenda em inglês.
- Tela de consentimento do Google em português, ou sem o client_id visível.
- Escopo no vídeo diferente do escopo pedido.
- Uma permissão sem vídeo, ou um vídeo misturando permissões de usos diferentes (WhatsApp).
- Senha visível, token ou segredo na tela.
- Link do YouTube privado (precisa ser Não listado) ou removido.
