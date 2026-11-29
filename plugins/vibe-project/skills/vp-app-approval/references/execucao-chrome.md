# Execução no Claude in Chrome . vp-app-approval

Como a skill trabalha no navegador do usuário e o passo a passo tela por tela da Meta e do Google. Leia a parte 1 antes da primeira ação e a parte da plataforma antes de cada rodada.

## Parte 1 . Regras do Claude in Chrome

### 1.1 Ligar e carregar as ferramentas

- Se a única ferramenta do Chrome for `enable__mcp__claude-in-chrome`, chame-a primeiro.
- Carregue tudo numa **única** busca de ferramentas (cada busca extra custa uma volta inteira):

```
ToolSearch: select:mcp__claude-in-chrome__tabs_context_mcp,mcp__claude-in-chrome__tabs_create_mcp,mcp__claude-in-chrome__tabs_close_mcp,mcp__claude-in-chrome__navigate,mcp__claude-in-chrome__computer,mcp__claude-in-chrome__read_page,mcp__claude-in-chrome__find,mcp__claude-in-chrome__form_input,mcp__claude-in-chrome__get_page_text,mcp__claude-in-chrome__javascript_tool,mcp__claude-in-chrome__upload_image
```

  Nome que não existir na sessão volta vazio: siga com as que vieram. Segunda busca só para uma ferramenta que a tarefa mostrou precisar depois.
- Se as chamadas disserem que a extensão não está conectada ou não responderem: diga isso ao usuário e mude para o Modo Guiado (sem ficar tentando de novo).

### 1.2 Abas

- Comece sempre com `tabs_context_mcp`, para ver as abas abertas.
- Trabalhe numa **aba nova** (`tabs_create_mcp`). Use uma aba do usuário só se ele pedir.
- Nunca reaproveite ID de aba de outra sessão. Aba inválida, fechada ou erro de navegação: chame `tabs_context_mcp` de novo.
- Links que abrem em aba nova (ex.: feedback da análise da Meta): leia as abas depois do clique.
- No fim, feche as abas que você criou, salvo se o usuário quiser mantê-las.

### 1.3 Login e permissão de site

- **O login é do humano.** Abriu a tela de login da Meta, do Google ou do provedor do domínio: diga "Entre com a sua conta nesta aba (e faça o 2FA). Me avise com 'entrei'." e espere. Nunca digite a senha dele, nunca peça a senha no chat.
- Pedido de senha no meio do fluxo (criar app, ver segredo, enviar): é do humano.
- O Claude in Chrome só age num site depois que o usuário permite. Se uma ação esperar ou for recusada por permissão, avise e espere ele liberar. Sites que a skill usa: developers.facebook.com, business.facebook.com, console.cloud.google.com, search.google.com, o painel do provedor do domínio e o site do usuário. Site recusado é decisão dele: siga sem aquele passo e registre a pendência.

### 1.4 Nada de alerta do navegador

Alerta, confirmação e prompt do navegador travam a extensão. Por isso:

- Evite clicar em botão que costuma abrir confirmação do navegador (excluir, remover). Se for necessário, avise antes que a sessão pode travar.
- **Salve antes de sair da página.** Tela com alteração não salva pode abrir o aviso "Sair do site?".
- Se um alerta aparecer e o navegador parar de responder, peça ao usuário para fechar o alerta no Chrome.
- Janelas internas da página (modais do próprio painel) são normais e podem ser usadas.

### 1.5 Quando parar e perguntar

Pare e explique o que tentou quando: a mesma ação falhar 2 ou 3 vezes; a extensão não responder; botão ou campo não reagir; a página não carregar; a tela mostrar algo fora do plano; várias abordagens não resolverem. Nunca repita a mesma ação que está falhando. Não navegue por páginas fora da tarefa.

### 1.6 Segredos na tela

- Não clique em "Show" (Mostrar) no App Secret da Meta.
- Antes de criar o cliente OAuth no Google, avise o humano: a próxima janela mostra o segredo uma vez; ele baixa o JSON e fecha. Não tire print nem leia a página enquanto essa janela estiver aberta.
- Não use o Graph API Explorer para gerar token. Chamadas de teste são feitas pelo sistema.
- Se um segredo ou token aparecer num print ou numa leitura de página, não transcreva, não repita e avise o usuário.

### 1.7 Como preencher e conferir

- **Achar elementos pelo texto**, nunca pela posição: `find` ou `read_page` com o rótulo em inglês e em português. Listas e botões mudam de lugar.
- **Campos comuns, seletores e caixas:** `form_input`. Depois, leia o valor de volta.
- **Caixas de texto grandes (React) que não seguram o texto:** troque o valor com o setter nativo do `HTMLTextAreaElement` (ou `HTMLInputElement`) via `javascript_tool` e dispare os eventos `input` e `change`. Confira depois de salvar e recarregar.
- **Campos que grudam texto** (ex.: URL que já vem com `https://www.facebook.com/`): selecione tudo e substitua; leia de volta.
- **Campos de etiqueta:** domínios do app na Meta viram etiqueta com espaço ou Tab (não use Enter, que pode enviar o formulário); URIs de redirecionamento da Meta viram etiqueta com Enter e depois o botão Salvar; no Google, use o botão "+ Add URI" ou "+ Add domain" para cada linha.
- **Salvar em grupos pequenos** e esperar a confirmação na tela ("Changes saved", "Alterações salvas").
- **Conferir de verdade:** recarregue a página, reabra a seção e leia os campos (`get_page_text` ou `read_page`). Só isso conta como feito.
- **Upload de arquivo:** se a sessão tiver uma ferramenta de envio de arquivo que alcance o campo (ex.: `upload_image`) e o arquivo estiver acessível, use. Senão, deixe o campo aberto, diga "Arraste o arquivo {nome} neste campo" e siga para outra tela enquanto ele faz. Volte e confira.
- **Progresso:** uma linha curta por tela concluída.

### 1.8 Senha da conta de teste (Etapa 5)

- Recebida no chat, confirme só com máscara ("recebida, 12 caracteres").
- Digite **uma vez**, no campo de instruções do analista, na linha `Password:` do modelo. Em nenhum outro campo.
- Confira lendo o campo e comparando com o valor recebido, sem repetir a senha no chat. Diga só "a senha no campo confere com a que você me passou".
- Nunca grave a senha em arquivo; nos arquivos ela é [PASSWORD].
- Se a sessão terminar, a senha não fica guardada em lugar nenhum: numa retomada, peça de novo.

### 1.9 Retomada e desconexão

Se o navegador desconectar, peça para reconectar e retome do último passo conferido. Nunca refaça um passo sem antes ler o estado atual da tela. Ao retomar uma conversa, leia a Ficha e audite as telas antes de mexer.

## Parte 2 . Meta, tela por tela

Use os valores da Ficha e do contrato de rotas (`prompt-claude-code.md`). Rótulos em inglês, com o provável em português entre parênteses.

### Rodada 1 (não depende do sistema estar pronto)

**M0. Preparar**
1. `tabs_context_mcp`, aba nova, `https://developers.facebook.com/apps/`. Login do humano se pedir.
2. Primeiro acesso como desenvolvedor: a Meta pede para aceitar os termos e confirmar telefone ou e-mail. Termos: com J2, a skill marca; sem J2, o humano. Código de confirmação: humano.
3. Confira na lista se já existe app com o mesmo nome. Se existir, pergunte se é para usar esse (evite app duplicado).

**M1. Portfólio e verificação da empresa**
1. `https://business.facebook.com/settings/info`: leia razão social, portfólio e status da verificação. Registre na Ficha.
2. Não verificada: Central de Segurança (`https://business.facebook.com/settings/security`) > Iniciar verificação. Preencha razão social exatamente como no CNPJ, endereço, telefone e site (bloco A do briefing). O humano anexa os documentos e clica em enviar. Siga para M2 sem esperar o resultado.

**M2. Criar o app** (`https://developers.facebook.com/apps/creation/`)
1. App details: nome (B1). E-mail de contato: apague o que vier preenchido, digite A4 e leia de volta.
2. Use cases: filtre por "All" (Todos) e marque só os casos de uso do plano.
3. Business: escolha o portfólio do bloco F1.
4. Requirements: leia e registre na Ficha o que a tela pedir.
5. Overview: confira e crie. Termos: J2 ou humano. Senha pedida de novo: humano.
6. Leia o **App ID** no topo do painel e grave na Ficha.

**M3. Configurações básicas** (`https://developers.facebook.com/apps/{APP_ID}/settings/basic/`)
1. Display name, App domains, Contact email, Privacy Policy URL, Terms of Service URL.
2. User data deletion: escolha a opção de instruções e cole a URL da página de exclusão. Se o seletor voltar sozinho para outra opção, o salvar falha em silêncio: selecione de novo, cole e salve.
3. Category e App purpose (padrões do briefing).
4. App icon: upload (ferramenta ou humano).
5. Save changes. Recarregue e leia cada campo. URL recusada quase sempre é página que não abre: vira pendência.
6. "Add platform" > Website > Site URL. Salve, recarregue e confira (costuma não salvar na primeira vez).
7. Leia o aviso de "não qualificado para envio", se houver: cada item vira pendência.

**M4. Casos de uso e permissões**
1. Use cases > cada caso de uso > Customize > Permissions and features.
2. **Add** em cada permissão opcional do plano. Se avisar que ela também está em outro caso de uso, confirme o "Add".
3. Tire as opcionais que não estão no plano (com cuidado; permissão obrigatória não sai).
4. Confira a lista final contra o plano e registre na Ficha.

**M5. Facebook Login for Business** (modo de conexão com login)
1. Facebook Login for Business > Configurations > Create configuration: nome "{APP} Login", variação General, tipo de token do plano, ativos do plano, permissões exatamente as do plano. A lista de ativos muda de lugar ao marcar: confira lendo a página.
2. Crie, leia o **Configuration ID** e grave na Ficha (vai no prompt do Claude Code).
3. Facebook Login for Business > Settings: preencha os campos da seção 7 de `manual-meta.md` com o contrato de rotas. Salve, recarregue e confira.
4. Modo System User: pule esta tela e registre na Ficha que o token é gerado pelo administrador do portfólio.

**M6. Funções do app** (só se outra pessoa for gravar)
App roles > Roles > Add people > Testers > nome ou ID da conta. A pessoa aceita em `https://developers.facebook.com/requests/`.

**M7. Fechar a Rodada 1**
Atualize a Ficha (✔ ou ✘ por tela) e gere os entregáveis (Etapa 4).

### Rodada 2 (com o sistema no ar e as telas prontas)

**M8. Webhooks** (se houver mensagens, comentários ou leads)
1. Caso de uso > Customize > Webhooks (ou Messenger, Instagram, WhatsApp settings).
2. Objeto (Page, Instagram, WhatsApp Business Account) > Callback URL do contrato de rotas.
3. Verify token: peça ao humano para colar o valor que o dev configurou no servidor.
4. Verify and save (a Meta chama o endpoint na hora). Assine só os campos usados. Confira.

**M9. Teste das chamadas**
Página Testing: confira, por permissão do plano, se há chamada de API com sucesso nos últimos 30 dias. Faltou: vira pendência do humano ou do dev (rodar aquela função no sistema com a conta conectada) e espere o registro aparecer.

**M10. Pedir acesso avançado**
Testing ou App Review > Permissions and Features: **Request advanced access** em cada permissão e recurso do plano > **Continue the request**. Botão cinza: falta a chamada (M9) ou a verificação da empresa.

**M11. Rascunho do envio** (App Review > Requests)
1. **Data handling questions:** responda com H1 a H4 (`manual-meta.md`, 12.1). Com J1, a skill confirma; sem J1, o humano.
2. **Complete app settings:** confira ícone, privacidade, finalidade, categoria e contato.
3. **Complete app verification:** "Is Facebook Login integrated" coerente com o modo; plataforma Website; instruções do modelo (12.5), com a senha digitada uma vez na linha `Password:`; campo de código de acesso ou pagamento (se existir) com: "No paid plan, subscription or access code is required. All features are enabled for the reviewer account. Login details are in the instructions above."
4. **Requested permissions and features:** em cada card, a descrição única em inglês, a caixa "I agree" (J1 ou humano) e o vídeo (humano sobe). Salve, reabra e confira cada card.
5. Copie tudo o que escreveu para `{APP} - Textos do envio.md`, com [PASSWORD] no lugar da senha.

**M12. Data Use Checkup e renovação** (se a tela pedir)
Certificações por permissão (J1 ou humano), perguntas de tratamento de dados e instruções de teste.

**M13. Marketing API Access Tier** (se estiver no plano)
Leia o contador. Com 500 chamadas em 15 dias e erro abaixo de 15%: **+ Upgrade** e o card. Abaixo disso: fora deste envio, com lembrete.

**M14. Portão e envio**
Rode `portao-de-envio.md`. Tudo ✔ e vídeos salvos: pergunte "Posso clicar em Submit for review (Enviar para análise)?" e pare. Só com "pode enviar". Depois, leia o status e o ID da submissão e grave na Ficha.

**M15. Depois da aprovação**
Página Publish: leia os requisitos. "Posso publicar o app?" e pare. Só com "pode publicar".

## Parte 3 . Google, tela por tela

### Rodada 1

**G0. Preparar**
1. Aba nova, `https://console.cloud.google.com/`. Login do humano se pedir.
2. Primeiro uso: país e termos de serviço (J3 ou humano). Desmarque e-mails de marketing.

**G1. Projeto**
1. Projeto existente (G5): selecione e confira o nome. Novo: `https://console.cloud.google.com/projectcreate`, nome = nome do app, Create, espere a notificação e selecione o projeto.
2. Leia **Project ID** e **Project Number** no painel do projeto e grave na Ficha.

**G2. APIs**
`https://console.cloud.google.com/apis/library`: busque e ative cada API do plano. Confira em APIs e serviços ativados.

**G3. Google Auth Platform: primeira configuração**
Google Auth Platform (`https://console.cloud.google.com/auth/overview`) > Get started: App name (B1), User support email (A5), Audience (padrão do briefing), Contact information (A4), Finish com a caixa da política de dados de usuário (J3 ou humano) > Create.

**G4. Branding** (Google Auth Platform > Branding)
1. Authorized domains primeiro: "+ Add domain" com o domínio principal.
2. App name, User support email, App logo (upload, ferramenta ou humano), Application home page, privacy policy link, terms of service link, Developer contact information.
3. Save. Recarregue e leia. Ainda **não** clique em Verify branding: isso fica para a Rodada 2, com as páginas públicas prontas.

**G5. Search Console e registro TXT**
1. `https://search.google.com/search-console` com a mesma conta dona do projeto > adicionar propriedade > Domain > domínio > Continuar. Leia o valor TXT.
2. Descubra quem administra o DNS (`dig +short NS dominio` no Claude Code, ou o bloco G4 do briefing).
3. **Com J4 e o humano logado no painel do domínio:** abra o painel numa aba nova e crie o registro: tipo TXT, nome `@` (ou vazio, conforme o painel), valor inteiro. Caminhos comuns: Registro.br (painel do domínio > editar zona > nova entrada TXT); Cloudflare (site > DNS > Records > Add record > TXT); Hostinger (Domínios > DNS > adicionar registro TXT); GoDaddy (Meus produtos > DNS > Adicionar > TXT). A tela pode ser outra: procure por "DNS", "Zona" ou "Registros".
4. **Sem J4:** entregue ao humano os três dados (tipo, nome, valor) e o caminho do painel dele.
5. Volte ao Search Console > Verify. Falhou: o DNS pode levar até 2 ou 3 dias. Siga para G6 e tente de novo no fim da rodada (`dig +short TXT dominio` mostra quando o registro apareceu). Nunca apague o registro depois.

**G6. Audience**
1. Confira User type.
2. Test users > "+ Add users": a conta do dono e as contas Google que vão testar e gravar (cada uma consome a cota de 100 do projeto). Save.
3. Publishing status fica em Testing até a Rodada 2.

**G7. Clients**
1. Create client > Web application > nome "{APP} Web" > Authorized JavaScript origins (`{APP_URL}`) > Authorized redirect URIs (`{APP_URL}/api/google/callback`).
2. Antes do Create, avise: "Na próxima janela o Google mostra o segredo uma única vez. Clique você em Download JSON, guarde o arquivo para o dev e feche a janela. Eu não leio nem copio." Espere o "feito".
3. Leia o **Client ID** na lista e grave na Ficha.

**G8. Data Access**
Add or remove scopes > marque ou cole os escopos do plano > Update > Save. Recarregue e confira em que grupo cada um caiu. Classificação diferente do plano: atualize a Ficha e avise (escopo restrito muda custo e prazo).

**G9. Google Ads API e Business Profile** (se estiverem no plano)
Leia o nível atual na Google Ads API Overview e a cota das APIs do Business Profile. Pedidos só na Rodada 2, com OK.

**G10. Fechar a Rodada 1**
Atualize a Ficha e gere os entregáveis (Etapa 4).

### Rodada 2

**G11. Páginas públicas e marca**
1. Confira que página inicial, privacidade (com Uso Limitado) e termos abrem sem login, no domínio verificado, com os links certos.
2. Na Branding, confira tudo e prepare o pedido de OK do lote final (G14).

**G12. Justificativas e vídeo**
1. Em Data Access (ou no formulário da Verification Center, conforme a tela): uma justificativa em inglês por escopo sensível ou restrito (`escopos-google.md`), o tipo de aplicação no restrito e até três links de documentação.
2. Link do vídeo: o humano sobe no YouTube como Não listado e passa o link (ou cola no campo). A extensão não abre janela anônima: peça ao humano para abrir o link numa janela anônima e confirmar que o vídeo toca sem login.
3. Copie tudo para `{APP} - Textos do envio.md`.

**G13. Portão**
Rode `portao-de-envio.md`, parte Google.

**G14. Lote final, com um OK**
Pergunte numa mensagem só, e pare:

```
Falta só o envio. Posso fazer agora, nesta ordem?
1) Verify branding e, aprovada, Publish branding
2) Publish app (sair de Testing para In production)
3) Submit for verification na Verification Center
{4) Pedido de nível da Google Ads API: Explorer / Basic / Standard}
{5) Formulário da Business Profile API}

Ao publicar o app (item 2), quem entrar verá o aviso de app não verificado até a aprovação, e o limite de 100 usuários continua valendo.

Responda "pode enviar" para tudo, ou diga o que fica de fora.
```

Com o OK: faça em ordem, confira cada status e grave na Ficha. "Need to fix issues" na marca: abra View issues, corrija o que for da skill e pergunte ao humano o que for dele. Depois de qualquer edição num pedido, envie de novo.
