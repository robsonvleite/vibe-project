# Páginas legais . vp-app-approval

Modelos prontos para quando o usuário não tem política de privacidade, termos, instruções de exclusão de dados ou página inicial que explique o produto. A skill preenche com os dados do briefing, entrega no arquivo `{APP} - Páginas legais.md` e diz exatamente onde publicar. Os modelos cobrem o que a Meta e o Google conferem e o básico da LGPD. Não substituem a revisão de um advogado: diga isso em uma linha, sem travar o fluxo.

## 1. Regras que as plataformas conferem

- **Pública:** abre sem login, com HTTPS, sem bloqueio por país.
- **No domínio da empresa:** o Google exige a privacidade no **mesmo domínio** da página inicial, com link na página inicial igual ao da tela de consentimento. Página no Notion, no Google Docs ou em outro domínio não serve para o Google.
- **Fala do app pelo nome** e explica quais dados vêm da Meta e do Google, como são usados, guardados, compartilhados e apagados.
- **Exclusão de dados:** a Meta exige instruções de exclusão (ou um callback). A política também precisa dizer como pedir a exclusão.
- **Uso Limitado:** com escopo sensível ou restrito do Google, a política traz a declaração de Uso Limitado.
- **Bilíngue numa página só:** português para os usuários (LGPD) e inglês para os analistas, no mesmo endereço. Evita link diferente entre página inicial, painel e tela de consentimento.
- **Rodapé do site:** links para Privacidade, Termos e Exclusão de dados em todas as páginas.

## 2. Onde publicar (o caminho mais curto por plataforma)

| Site feito em | Como publicar |
|---|---|
| WordPress | Páginas > Adicionar nova > título > cole o texto > em "Link permanente" use privacy (ou terms, data-deletion) > Publicar. Menu do rodapé: Aparência > Menus |
| Wix | Menu de páginas > + Adicionar página > página em branco > caixa de texto > cole > Configurações da página > SEO > URL > Publicar |
| Webflow | Pages > + New page > slug > cole num Rich Text > Publish |
| Framer | Pages > + > nome e caminho > cole o texto > Publish |
| Código próprio (Next.js e outros) | Rotas /privacy, /terms e /data-deletion. Está na seção 7 do prompt do Claude Code |
| Lovable, Bubble e similares | Nova página com a rota /privacy (e as outras), publicada no domínio próprio |
| Sem site | Comece pelo domínio e por uma página inicial simples (seção 6). Sem domínio próprio não há verificação no Google |

Depois de publicar, a skill abre cada link, confere que abre sem login e grava o status na Ficha.

## 3. Política de privacidade (modelo bilíngue)

Troque as chaves. Apague as seções da plataforma que o sistema não usa (Meta ou Google) e as linhas de permissões ou escopos fora do plano. Nunca descreva um uso que o sistema não faz. Se o briefing disse que os dados do Google treinam IA (H5), não use a frase de IA do item 11: descreva o uso real e o consentimento do usuário, e confira antes se a política permite esse uso para o escopo (`manual-google.md`, seção 8).

```
POLÍTICA DE PRIVACIDADE . {APP}
Última atualização: {DATA}

1. Quem somos
O {APP} é um sistema da {RAZÃO SOCIAL}, CNPJ {CNPJ}, com sede em {ENDEREÇO}, {CIDADE}, {PAÍS} ("nós"). Somos os controladores dos dados tratados no {APP}. Contato do encarregado de dados: {EMAIL DE PRIVACIDADE}.

2. Quais dados tratamos
- Dados da sua conta: nome, e-mail, telefone e dados de acesso.
- Dados das plataformas que você conecta, só quando você conecta e só os necessários para as funções que você usa:
  - Meta (Facebook, Instagram, WhatsApp): {LISTA EM LINGUAGEM SIMPLES, ex.: nome, ID e foto das Páginas e contas que você escolhe; posts e comentários das suas Páginas; mensagens recebidas pela sua Página e pelo seu Instagram; métricas das suas campanhas de anúncio; leads dos seus formulários}.
  - Google: {LISTA, ex.: seu nome, e-mail e foto da conta Google; os e-mails que você envia pelo {APP}; os eventos que o {APP} cria na sua agenda}.
- Dados de uso: registros de acesso, endereço IP, navegador e cookies necessários ao funcionamento.

3. Para que usamos
Usamos os dados só para prestar as funções do {APP} que você pede: {FUNÇÕES, ex.: responder mensagens e comentários, publicar e agendar posts, mostrar relatórios de anúncios, receber leads, enviar e-mails e criar eventos}. Também para segurança, suporte e cumprimento de obrigações legais. Bases legais (LGPD): execução de contrato, legítimo interesse, cumprimento de obrigação legal e, quando aplicável, consentimento.

4. Com quem compartilhamos
Não vendemos dados. Compartilhamos só com fornecedores que operam o {APP} por nossa conta, sob contrato: {PROVEDORES E PAÍSES, ex.: Vercel (hospedagem, EUA), Supabase (banco de dados, EUA)}. Também quando a lei ou uma autoridade competente exigir.

5. Transferência internacional
Alguns fornecedores ficam fora do Brasil ({PAÍSES}). A transferência segue a LGPD, com cláusulas contratuais e medidas de segurança adequadas.

6. Por quanto tempo guardamos
Enquanto sua conta estiver ativa e pelo tempo necessário às funções. Quando você desconecta uma plataforma, apagamos os tokens de acesso e os dados vindos dela em até {PRAZO, ex.: 30} dias, salvo obrigação legal de guarda.

7. Segurança
Usamos conexão criptografada, tokens de acesso guardados com criptografia, controle de acesso por função e registro de acessos.

8. Seus direitos
Você pode pedir confirmação, acesso, correção, portabilidade, anonimização ou exclusão dos seus dados, e revogar consentimentos, pelo e-mail {EMAIL DE PRIVACIDADE}. Respondemos em até 15 dias.

9. Exclusão de dados
Veja como pedir a exclusão em {SITE_URL}/data-deletion. Você também pode remover o {APP} das suas contas: no Facebook, em Configurações > Integrações comerciais (ou Apps e sites) > Remover; no Google, em https://myaccount.google.com/permissions.

10. Dados recebidos da Meta
Os dados recebidos das plataformas da Meta são usados só para as funções descritas nesta política, nunca são vendidos, e são apagados quando você remove o {APP} ou pede a exclusão.

11. Dados recebidos das APIs do Google
O uso e a transferência, para qualquer outro app, de informações recebidas das APIs do Google seguem a Política de Dados do Usuário dos Serviços de API do Google (Google API Services User Data Policy), incluindo os requisitos de Uso Limitado. Não usamos dados do Google para anúncios, não os vendemos, não os usamos para criar, treinar ou melhorar modelos de inteligência artificial e pessoas da nossa equipe não leem esses dados, salvo com o seu consentimento explícito, por segurança ou por exigência legal.

12. Crianças
O {APP} não é destinado a menores de 18 anos.

13. Mudanças
Avisaremos mudanças relevantes por e-mail ou dentro do {APP}.

14. Contato
{RAZÃO SOCIAL} · {EMAIL DE PRIVACIDADE} · {ENDEREÇO}

-----

PRIVACY POLICY . {APP}
Last updated: {DATE}

1. Who we are
{APP} is a software service of {LEGAL NAME}, registered under CNPJ {CNPJ}, located at {ADDRESS}, {CITY}, {COUNTRY} ("we"). We are the data controller. Privacy contact: {PRIVACY EMAIL}.

2. Data we process
- Account data: name, email, phone and login data.
- Data from the platforms you connect, only when you connect them and only what the features you use need:
  - Meta (Facebook, Instagram, WhatsApp): {LIST, e.g. name, ID and picture of the Pages and accounts you select; posts and comments of your Pages; messages sent to your Page and Instagram account; performance of your ad campaigns; leads from your lead forms}.
  - Google: {LIST, e.g. your Google account name, email and picture; the emails you send through {APP}; the events {APP} creates in your calendar}.
- Usage data: access logs, IP address, browser and cookies required for the service to work.

3. How we use data
Only to provide the {APP} features you request: {FEATURES}. Also for security, support and legal obligations.

4. Sharing
We do not sell data. We share it only with service providers that run {APP} on our behalf, under contract: {PROVIDERS AND COUNTRIES}, and when required by law.

5. International transfers
Some providers are located outside Brazil ({COUNTRIES}). Transfers follow the Brazilian General Data Protection Law (LGPD) with appropriate safeguards.

6. Retention
While your account is active and as long as the features need it. When you disconnect a platform, we delete its access tokens and the data received from it within {DAYS} days, unless the law requires us to keep it.

7. Security
Encrypted connections, encrypted access tokens, role based access control and access logs.

8. Your rights
You can request access, correction, portability, anonymization or deletion of your data, and withdraw consent, at {PRIVACY EMAIL}. We answer within 15 days.

9. Data deletion
Instructions at {SITE_URL}/data-deletion. You can also remove {APP} from your accounts: on Facebook, Settings > Business integrations (or Apps and websites) > Remove; on Google, https://myaccount.google.com/permissions.

10. Data received from Meta
Data received from Meta Platforms is used only for the features described in this policy, is never sold, and is deleted when you remove {APP} or request deletion.

11. Data received from Google APIs
{APP}'s use and transfer to any other app of information received from Google APIs will adhere to the Google API Services User Data Policy, including the Limited Use requirements. {IF WORKSPACE SCOPES: The use of information received from Google Workspace scopes will adhere to the Google User Data Policy, including the Limited Use requirements.} We do not use Google user data for advertising, we do not sell it, we do not use it to create, train or improve artificial intelligence or machine learning models, and our staff does not read it except with your explicit consent, for security purposes or to comply with the law.

12. Children
{APP} is not intended for people under 18.

13. Changes
We will notify relevant changes by email or inside {APP}.

14. Contact
{LEGAL NAME} · {PRIVACY EMAIL} · {ADDRESS}
```

## 4. Termos de uso (modelo curto, bilíngue)

```
TERMOS DE USO . {APP}
Última atualização: {DATA}

1. O serviço: o {APP}, da {RAZÃO SOCIAL} (CNPJ {CNPJ}), {FRASE DO QUE O SISTEMA FAZ}.
2. Conta: você é responsável pelos dados de acesso e pelo uso da sua conta e da sua equipe.
3. Plataformas de terceiros: ao conectar Facebook, Instagram, WhatsApp ou Google, você também segue os termos dessas plataformas e autoriza o {APP} a agir só nas funções que você usar e confirmar.
4. Uso permitido: é proibido usar o {APP} para spam, conteúdo ilegal, violação de direitos ou de regras das plataformas conectadas.
5. Conteúdo: o conteúdo que você publica ou envia é seu e de sua responsabilidade.
6. Planos e pagamento: {CONDIÇÕES, ou "o uso segue o contrato comercial assinado com a {RAZÃO SOCIAL}"}.
7. Disponibilidade: trabalhamos para manter o serviço no ar, sem garantia de funcionamento ininterrupto.
8. Responsabilidade: não respondemos por falhas das plataformas de terceiros nem por danos indiretos, dentro do que a lei permite.
9. Encerramento: você pode encerrar a conta a qualquer momento; podemos suspender contas que violem estes termos.
10. Privacidade: veja {SITE_URL}/privacy.
11. Lei e foro: lei brasileira, foro da comarca de {CIDADE}/{UF}.
12. Contato: {EMAIL}.

-----

TERMS OF SERVICE . {APP}
Last updated: {DATE}

1. Service: {APP}, provided by {LEGAL NAME} (CNPJ {CNPJ}), {ONE SENTENCE ABOUT WHAT IT DOES}.
2. Account: you are responsible for your login data and for the use of your account and team.
3. Third party platforms: when you connect Facebook, Instagram, WhatsApp or Google, you also agree to their terms and authorize {APP} to act only in the features you use and confirm.
4. Acceptable use: no spam, illegal content, rights violations or breaches of the connected platforms' rules.
5. Content: the content you publish or send is yours and under your responsibility.
6. Plans and payment: {CONDITIONS}.
7. Availability: we work to keep the service available, without a guarantee of uninterrupted operation.
8. Liability: we are not liable for third party platform failures or indirect damages, to the extent permitted by law.
9. Termination: you can close your account at any time; we may suspend accounts that breach these terms.
10. Privacy: see {SITE_URL}/privacy.
11. Law: Brazilian law, courts of {CITY}/{STATE}.
12. Contact: {EMAIL}.
```

## 5. Instruções de exclusão de dados (modelo bilíngue)

```
EXCLUSÃO DE DADOS . {APP}

Como pedir a exclusão dos seus dados
1. Dentro do {APP}: Configurações > Conta > "Excluir meus dados" (ou desconecte cada plataforma em Integrações).
2. Por e-mail: escreva para {EMAIL DE PRIVACIDADE} com o assunto "Exclusão de dados" a partir do e-mail da sua conta.
3. Pelo Facebook: Configurações > Integrações comerciais (ou Apps e sites) > {APP} > Remover. Recebemos o pedido automaticamente.
4. Pelo Google: https://myaccount.google.com/permissions > {APP} > Remover acesso.

O que acontece
Apagamos os dados da sua conta e os dados recebidos da Meta e do Google em até {PRAZO} dias, salvo o que a lei obriga a guardar. Você recebe um código de confirmação e pode acompanhar o pedido em {APP_URL}/data-deletion/status.

-----

DATA DELETION . {APP}

How to request deletion of your data
1. Inside {APP}: Settings > Account > "Delete my data" (or disconnect each platform in Integrations).
2. By email: write to {PRIVACY EMAIL} with the subject "Data deletion" from your account email.
3. On Facebook: Settings > Business integrations (or Apps and websites) > {APP} > Remove. We receive the request automatically.
4. On Google: https://myaccount.google.com/permissions > {APP} > Remove access.

What happens next
We delete your account data and the data received from Meta and Google within {DAYS} days, except what the law requires us to keep. You receive a confirmation code and can follow the request at {APP_URL}/data-deletion/status.
```

Se o sistema ainda não tiver o botão "Excluir meus dados" ou o status por código, deixe só os caminhos que existem (regra da verdade) e registre a pendência no prompt do Claude Code.

## 6. Página inicial (texto mínimo que passa no Google)

A página inicial não pode ser só a tela de login. Precisa dizer o que o produto faz, para quem, e ter os links.

```
{APP}
{PROMESSA EM UMA FRASE, ex.: Atendimento, publicações e relatórios das redes dos seus clientes num lugar só.}

Para quem: {PÚBLICO, ex.: agências de marketing e seus clientes}.

O que o {APP} faz
- {FUNÇÃO 1, ex.: Responde mensagens do Messenger, do Instagram e do WhatsApp numa caixa única}
- {FUNÇÃO 2, ex.: Publica e agenda posts no Facebook e no Instagram, sempre com aprovação da equipe}
- {FUNÇÃO 3, ex.: Mostra os resultados dos anúncios do Meta e do Google Ads}

Funciona com Facebook, Instagram, WhatsApp e Google. {APP} não é afiliado à Meta nem ao Google.

[Entrar] [Fale conosco]

Rodapé: {RAZÃO SOCIAL} · CNPJ {CNPJ} · {EMAIL} · Privacidade ({SITE_URL}/privacy) · Termos ({SITE_URL}/terms) · Exclusão de dados ({SITE_URL}/data-deletion)
```

Repita o conteúdo em inglês na mesma página (ou com seletor de idioma) para os analistas.

## 7. Política de pedidos de autoridades (interna, para a pergunta de tratamento de dados da Meta)

A Meta pergunta quais políticas a empresa tem para pedidos de dados feitos por autoridades. Só marque o que a empresa adotou. Este modelo é curto, interno (não precisa publicar) e permite responder com verdade.

```
POLÍTICA DE PEDIDOS DE AUTORIDADES . {RAZÃO SOCIAL}
Aprovada em {DATA} por {NOME E CARGO}

1. Revisão de legalidade: todo pedido de dados pessoais feito por autoridade pública é analisado quanto à base legal e à competência de quem pede antes de qualquer resposta.
2. Contestação: pedidos considerados ilegais, abusivos ou sem base legal são contestados pelos meios cabíveis.
3. Minimização: quando o pedido é legítimo, entregamos só o mínimo necessário para cumpri-lo.
4. Registro: cada pedido é documentado com a data, a autoridade, o fundamento legal, a análise feita e a resposta dada.
5. Responsável: {NOME}, {EMAIL}.
```

Adotada a política, as respostas verdadeiras na Meta são: revisão obrigatória da legalidade, previsão de contestar pedidos ilegais, política de minimização de dados e documentação dos pedidos.
