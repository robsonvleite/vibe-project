# Manual Google . vp-app-approval

Tudo o que a skill precisa saber para verificar um app OAuth no Google e, quando o sistema usa, liberar a Google Ads API e a Business Profile API. Conferido em 30/10/2026 nas páginas oficiais da seção 14. O Google muda esses processos com frequência (a Google Ads API, por exemplo, trocou o developer token pelo nível de acesso do projeto em setembro de 2026): em dúvida, abra a página oficial e use o que estiver lá.

## 1. Como funciona (em linguagem de dono)

- **Projeto do Google Cloud:** o cadastro do sistema no Google. Nele ficam a marca, a tela de consentimento, as credenciais e as aprovações. Um projeto por sistema (e, na Google Ads API, um projeto por integração).
- **Google Auth Platform:** a área do projeto onde se configura o login e o acesso a dados (antes chamada "Tela de consentimento OAuth"). Menus: Overview, Branding, Audience, Clients, Data Access, Verification Center.
- **Tela de consentimento:** a janela do Google que aparece quando alguém clica em "Sign in with Google" ou conecta a conta: mostra o nome do app e o que ele quer acessar.
- **Escopo:** cada pedaço da conta Google que o app pede. Classes: não sensível, sensível e restrito (`escopos-google.md`).
- **Verificação de marca (brand verification):** o Google confere se o nome, o logo, a página inicial, a privacidade e os domínios representam o app. Necessária para mostrar nome e logo na tela de consentimento de um app externo em produção, e pré-requisito da verificação de escopos.
- **Verificação de escopos (data access verification):** obrigatória para escopo sensível ou restrito usado por gente de fora. Pede justificativa por escopo e vídeo.
- **CASA:** avaliação de segurança anual, feita por laboratório credenciado, obrigatória para escopo restrito.
- **Sem verificação:** tela "Google hasn't verified this app" (app não verificado) e limite de 100 usuários novos na vida do projeto.

## 2. Quando não precisa de verificação

Casos oficiais: uso pessoal (menos de 100 usuários, que podem passar pelo aviso); projeto em desenvolvimento, teste ou homologação (com limite de 100 usuários e aviso); app que só acessa os próprios dados com conta de serviço; uso interno (só pessoas do Google Workspace ou Cloud Identity da empresa, com público Interno); app confiado pelo administrador do Workspace ou instalado pelo administrador via Marketplace. Todo app, verificado ou não, segue a política de dados de usuário das APIs do Google.

## 3. Requisitos antes de começar

- Conta Google dona do projeto, de preferência no domínio da empresa, com 2FA.
- Domínio próprio, com página inicial pública que explica o produto e com link para a privacidade.
- Política de privacidade no **mesmo domínio** da página inicial, explicando como o app acessa, usa, guarda e compartilha dados do Google (e, com escopo sensível ou restrito, a declaração de Uso Limitado).
- Termos de uso (obrigatórios para app externo em produção).
- Domínio verificado no Google Search Console pela mesma conta que é Proprietária ou Editora do projeto.
- Logo quadrado 120x120, até 1 MB (PNG, JPG ou BMP), sem marca do Google.
- Sistema com o botão "Sign in with Google" e as telas que usam cada escopo, e um canal de YouTube para o vídeo.

## 4. Projeto e APIs

- **Criar projeto:** `https://console.cloud.google.com/projectcreate`. Nome igual ao do app. Anote o **Project ID** e o **Project Number** (o número vai no formulário da Business Profile API).
- **Equipe (IAM):** Proprietários e Editores precisam ser pessoas que leem e-mail. Todo aviso do Google vai para eles e para os contatos do projeto; perder um aviso pode custar o acesso às APIs.
- **APIs:** em APIs e serviços > Biblioteca, ative só as usadas (Gmail API, Google Calendar API, Google Drive API, Google Picker API, Google Sheets API, Google Ads API). As APIs da Business Profile só aparecem depois da aprovação do formulário.
- **Primeiro uso do Google Cloud:** a conta aceita os termos de serviço do Google Cloud (autorização J3).

## 5. Google Auth Platform, tela por tela

### 5.1 Get started (primeira configuração)

Overview > **Get started**: App information (nome do app e e-mail de suporte), Audience (Internal ou External), Contact information (e-mails do desenvolvedor) e Finish, com a caixa de concordância com a Google API Services User Data Policy (autorização J3). Depois, **Create**.

### 5.2 Branding

| Campo | Regra |
|---|---|
| App name | Nome próprio, que não lembre o Google nem outra marca. Proibido juntar nome de produto do Google com termo genérico. Mesmo nome do site e do app |
| User support email | O e-mail da conta logada ou um Grupo do Google que ela administra. Alguém lê |
| App logo | Quadrado, 120x120 para melhor exibição, até 1 MB, JPG, PNG ou BMP. Em app externo em produção, o logo só aparece depois da verificação, e trocar o logo pede nova verificação |
| Application home page | No domínio verificado, descrevendo o produto e com link para a privacidade. **Não pode ser só a tela de login.** Página da loja de apps ou do Facebook não vale |
| Application privacy policy link | No mesmo domínio da página inicial, com link na página inicial e o mesmo link na tela de consentimento |
| Application terms of service link | Obrigatório para app externo em produção |
| Authorized domains | Todo domínio usado no projeto (página inicial, privacidade, termos, URIs de redirecionamento e origens JavaScript). Cadastre o domínio principal (ex.: `suaagencia.com.br` cobre `app.suaagencia.com.br`) antes de cadastrar as URLs |
| Developer contact information | E-mails que recebem os avisos do Google. Mantenha atualizados |

**Fluxo da marca:** mudanças ficam como rascunho (Draft Branding) > **Verify branding** (a checagem automática costuma levar minutos) > status **Ready to publish** ou **Need to fix issues** (com **View issues** para ver o problema e corrigir, ou pedir revisão manual de 2 a 3 dias úteis) > **Publish branding**. O resultado aprovado vale 7 dias: se não publicar nesse prazo, o status vira "Need to re-verify". Enquanto a verificação corre, a marca não pode ser editada (é preciso cancelar). Trocar nome, logo, página inicial, privacidade ou domínios cria um rascunho novo, que precisa ser verificado e publicado de novo.

### 5.3 Audience

- **User type:** Internal (só a organização do Workspace; sem verificação) ou External (qualquer conta Google).
- **Publishing status:** Testing ou In production. Em **Testing**, só usuários de teste (até 100) entram; a autorização de um usuário de teste expira em 7 dias (exceto quando o app só pede openid, e-mail e perfil). O botão **Publish app** coloca em produção. A verificação só é aceita para app em produção: publicar exige OK explícito (regra 6).
- **Test users:** "+ Add users". Cada usuário adicionado consome a cota de 100 do projeto.
- **User cap (limite de usuários):** app não verificado que mostra a tela de app não verificado fica limitado a 100 usuários novos na vida do projeto. O contador não zera.

### 5.4 Clients

- **Create client** > Application type: **Web application** > nome ("{APP} Web") > **Authorized JavaScript origins** (`{APP_URL}`) > **Authorized redirect URIs** (`{APP_URL}/api/google/callback`, do contrato de rotas) > Create.
- O segredo do cliente aparece **uma vez** na janela de criação, com a opção de baixar o arquivo JSON. Quem baixa é o humano, que entrega ao dev. A skill não lê nem copia.
- O **Client ID** não é segredo: vai na Ficha e no prompt do Claude Code.
- App de iPhone ou Android: crie também um cliente do tipo iOS ou Android, com o bundle ID ou o nome do pacote e a impressão digital SHA-1 que o dev passar. O vídeo mostra cada cliente.
- Remova (com OK) clientes que não são de produção antes de pedir verificação, e não use `localhost` no cliente de produção (crie outro cliente para desenvolvimento).

### 5.5 Data Access

- **Add or remove scopes:** a tabela lista os escopos das APIs ativadas; dá para colar o escopo em "Manually add scopes". **Update** e depois **Save**.
- O console separa em não sensíveis, sensíveis e restritos. Essa classificação manda.
- Não ponha escopo sensível ou restrito no código antes de verificado, e não peça no código escopo que não está cadastrado aqui (os dois casos fazem aparecer a tela de app não verificado).
- **Justificativa (Scope justification):** explique como o app usa cada escopo, como trata os dados e por que um escopo mais estreito não serve. No restrito, descreva as funções que o escopo habilita.
- **Vídeo:** link do YouTube (não listado) cobrindo todos os clientes OAuth do projeto.

### 5.6 Verification Center

Central de verificação: mostra o status da marca e do acesso a dados ("Data access status"). Só aceita o pedido de acesso a dados com a marca publicada. Até três links de documentação podem ser informados. **Submit for verification** (enviar) só com OK explícito. Depois de editar qualquer item do pedido, é preciso enviar de novo.

## 6. Página inicial, privacidade e domínios

- **Página inicial:** pública (não só para logados), claramente ligada ao app, descreve a função do app e tem link para a privacidade (e para os termos).
- **Privacidade:** visível, no domínio da página inicial, com link na tela de consentimento igual ao da página inicial, explicando como o app acessa, usa, guarda e compartilha dados do Google. O uso real precisa ficar dentro do que a política diz. Quando der, trate separado os dados de escopos sensíveis e restritos.
- **Declaração de Uso Limitado** (coloque na política e, se possível, na página inicial). Modelo usado no mercado: "{APP}'s use and transfer to any other app of information received from Google APIs will adhere to the Google API Services User Data Policy, including the Limited Use requirements." Para escopos do Workspace (Gmail, Drive, Agenda), o modelo oficial: "The use of information received from Google Workspace scopes will adhere to the Google User Data Policy, including the Limited Use requirements." Os dois estão nos modelos de `paginas-legais.md`.
- **Domínios:** verifique o domínio principal (top private domain) no Search Console, com a conta Proprietária ou Editora do projeto.

## 7. Verificar o domínio no Search Console

- Endereço: `https://search.google.com/search-console`. Adicionar propriedade > **Domain** (Domínio) > digitar o domínio sem "https" e sem "www".
- A propriedade de domínio só se verifica por **registro TXT no DNS**. O Search Console mostra o valor (`google-site-verification=...`). Esse valor não é segredo: fica público no DNS.
- O registro entra no painel de quem administra o DNS (veja com `dig +short NS dominio`). Nome ou host: `@` (raiz). Tipo: TXT. Valor: o texto inteiro.
- O provedor pode levar até 2 ou 3 dias para publicar o registro. Se falhar, espere e tente de novo. **Nunca apague o registro** depois de verificado.
- Alternativa (propriedade de prefixo de URL): arquivo HTML, meta tag, Google Analytics ou Tag Manager. Para o OAuth, prefira a propriedade de domínio.
- A conta que verificou precisa ser a mesma (ou uma das) Proprietárias ou Editoras do projeto.

## 8. Uso Limitado e IA

- Dados do Google só para oferecer ou melhorar funções que o usuário vê e que estão em destaque no app.
- Transferência proibida, exceto: função consentida pelo usuário, segurança, cumprimento de lei, ou fusão e venda da empresa com consentimento prévio.
- Proibido usar para anúncios (inclusive remarketing e anúncio personalizado) e para análise de crédito ou empréstimo.
- Pessoas não leem os dados, exceto com consentimento explícito do usuário, por segurança, por lei, ou com dados agregados e anonimizados para operação interna.
- **IA:** para escopos do Workspace, é proibido usar os dados para criar, treinar ou melhorar modelo de IA além do modelo personalizado daquele usuário, para a função dele. Se o app usa dados para treinar IA, o vídeo precisa mostrar o consentimento explícito do usuário para isso. Na dúvida, não use.

## 9. Verificação de escopos sensíveis, passo a passo (oficial)

1. Confirmar que o app não está numa exceção (seção 2).
2. Seguir as regras de marca das APIs usadas (botão "Sign in with Google" oficial).
3. Verificar os domínios autorizados no Search Console com conta Proprietária ou Editora.
4. Conferir nome, e-mail de suporte, página inicial e privacidade na Branding.
5. Manter atualizados Proprietários, Editores, e-mail de suporte e contatos do desenvolvedor.
6. Verify branding e Publish branding.
7. Declarar todos os escopos em Data Access.
8. Informar até três links de documentação, se houver.
9. Enviar o pedido de acesso a dados na Verification Center.

O Google pode mandar e-mail pedindo mais informação. A análise fica parada até a resposta. Responda sempre pelo mesmo e-mail.

## 10. Escopos restritos e CASA

- Além do passo a passo da seção 9: escolher o tipo de aplicação e justificar cada escopo restrito, dizendo por que um mais estreito não serve.
- **CASA (Cloud Application Security Assessment):** avaliação de segurança da App Defense Alliance, baseada no OWASP ASVS, feita por laboratório credenciado. O Google decide o nível (AL1 ou AL2), conforme o tipo de dado, o número de usuários e outros sinais. Ao passar, o app recebe a Letter of Validation (LOV).
- **Quando começa:** a equipe de Trust and Safety do Google entra em contato quando chegar a hora; é a última etapa da verificação restrita.
- **Renovação:** todo ano, contado da aprovação do laboratório. Novo escopo restrito pode pedir nova avaliação.
- **Custo:** pago pela empresa ao laboratório. Relatos de mercado (sem tabela oficial): de algumas centenas a alguns milhares de dólares por ano, conforme o nível e o laboratório. Antes de citar valores, confira na lista oficial de laboratórios.
- **Prazo:** o Google fala em algumas semanas para a verificação restrita (estimativa de cerca de 6), mais o tempo do laboratório.

## 11. O vídeo de demonstração (regras oficiais)

- Mostrar o fluxo de ponta a ponta, incluindo a autorização OAuth, e todos os pontos em que o app usa a API do Google.
- Mostrar o **mesmo app** enviado para verificação, com o mesmo nome e a mesma marca.
- Mostrar a **tela de consentimento inteira**, com exatamente os escopos pedidos, em **inglês** (seletor de idioma no canto inferior esquerdo da tela de consentimento).
- Mostrar na **barra de endereço** da tela de consentimento o **client_id** do app. Com mais de um cliente OAuth, mostrar cada um.
- Demonstrar a função de cada escopo sensível e restrito.
- Se houver mais de um fluxo de consentimento, mostrar todos.
- Narração em voz ou texto ajuda a análise.
- Publicar no YouTube como **Não listado** e colar o link no pedido. Link inacessível atrasa tudo.
- Roteiro completo em `roteiros-de-video.md`.

## 12. Google Ads API (só se o sistema usa Google Ads)

- **Modelo atual:** os níveis de acesso agora ficam no **projeto do Google Cloud**. O developer token foi encerrado em 9/9/2026. A tela é a **Google Ads API Overview** no Cloud Console, com a seção para subir de nível.

| Nível | Contas | Limite diário | Como chega |
|---|---|---|---|
| Test | Só contas de teste | 15.000 operações | Automático ao ativar a API |
| Explorer | Teste e produção | 2.880 em produção (15.000 em teste) | Pedido na Overview, revisão automática na maioria dos casos |
| Basic | Teste e produção | 15.000 | Pedido a partir do Explorer. Exige a verificação de marca do projeto |
| Standard | Teste e produção | Sem limite diário (há limites por serviço) | Pedido a partir do Basic. Auditoria manual, cerca de 10 dias úteis |

- O limite conta numa janela móvel de 24 horas.
- **Standard:** a ferramenta precisa cumprir a Funcionalidade Mínima Exigida (Required Minimum Functionality) para o uso declarado. Se clientes externos usam, o Google pode pedir acesso de demonstração (conta de teste do sistema). Responda rápido os e-mails da equipe de Compliance.
- **Erro `CLOUD_PROJECT_NOT_APPROVED_FOR_PRODUCTION`:** o projeto está no nível Test e chamou uma conta real. Peça o Explorer.
- O escopo `adwords` é sensível: app externo também passa pela verificação OAuth.
- Projeto dedicado por integração; nada de intermediar o acesso de terceiros pelo seu projeto.
- Cada pedido de nível é um envio: só com OK explícito.

## 13. Business Profile API (só se o sistema usa o Perfil da Empresa)

- **Requisitos:** gerenciar um Perfil da Empresa verificado e ativo há mais de 60 dias, com o site da empresa na ficha. O perfil deve estar completo e atualizado.
- **Pedido:** formulário de contato da GBP API, opção "Application for Basic API Access", com o Project Number e um e-mail que seja proprietário ou administrador do perfil. O link está na página oficial de pré-requisitos (costuma ser `https://support.google.com/business/contact/api_default`). Envio só com OK explícito.
- **Como saber se aprovou:** cotas das APIs do Business Profile no Cloud Console. 0 QPM (consultas por minuto) = ainda não; 300 QPM = aprovado.
- **Depois da aprovação, ative as 7 APIs:** Google My Business API, My Business Account Management API, My Business Lodging API, My Business Place Actions API, My Business Notifications API, My Business Verifications API e My Business Business Information API.
- **Problema relatado por desenvolvedores:** business.manage aparece como não sensível, sem botão de verificação, e mesmo assim usuários externos podem receber "Error 403: access_denied". Confira se a cota está em 300 QPM e se o app saiu de Testing. Persistindo, oriente a relatar no fórum de desenvolvedores do Google com o Project Number. Sem promessa de prazo.

## 14. Páginas oficiais (conferidas em 30/10/2026)

- Central de verificação de apps OAuth: https://support.google.com/cloud/answer/13463073
- Enviar o app para verificação: https://support.google.com/cloud/answer/13461325
- Requisitos da verificação: https://support.google.com/cloud/answer/13464321
- Quando não precisa de verificação: https://support.google.com/cloud/answer/13464323
- Escopos restritos (lista): https://support.google.com/cloud/answer/13464325
- Avaliação de segurança (CASA): https://support.google.com/cloud/answer/13465431
- Perguntas frequentes (prazos, limite de usuários): https://support.google.com/cloud/answer/13463817
- Vídeo de demonstração: https://support.google.com/cloud/answer/13804565
- App não verificado e limite de usuários: https://support.google.com/cloud/answer/7454865
- Primeiros passos no Google Auth Platform: https://support.google.com/cloud/answer/15544987
- Branding: https://support.google.com/cloud/answer/15549049
- Audience: https://support.google.com/cloud/answer/15549945
- Data Access: https://support.google.com/cloud/answer/15549135
- Verificação de marca: https://developers.google.com/identity/protocols/oauth2/production-readiness/brand-verification
- Verificação de escopos sensíveis: https://developers.google.com/identity/protocols/oauth2/production-readiness/sensitive-scope-verification
- Verificação de escopos restritos: https://developers.google.com/identity/protocols/oauth2/production-readiness/restricted-scope-verification
- Lista de escopos: https://developers.google.com/identity/protocols/oauth2/scopes
- Política de dados de usuário das APIs do Google: https://developers.google.com/terms/api-services-user-data-policy
- Política de dados das APIs do Workspace (IA e Uso Limitado): https://developers.google.com/workspace/workspace-api-user-data-developer-policy
- Diretrizes da marca do botão de login: https://developers.google.com/identity/branding-guidelines
- Verificar propriedade no Search Console: https://support.google.com/webmasters/answer/9008080
- CASA (App Defense Alliance): https://appdefensealliance.dev/casa
- Níveis do CASA: https://appdefensealliance.dev/casa/casa-tiering
- Laboratórios credenciados: https://appdefensealliance.dev/casa/casa-assessors
- Google Ads API, níveis de acesso: https://developers.google.com/google-ads/api/docs/api-policy/access-levels
- Business Profile API, pré-requisitos: https://developers.google.com/my-business/content/prereqs
- Business Profile API, configuração básica: https://developers.google.com/my-business/content/basic-setup
