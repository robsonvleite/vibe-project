# Briefing único . vp-app-approval

Um checklist só, preenchido uma vez. É ele que deixa a execução correr sem parar no meio. Leia este arquivo inteiro antes de mandar o briefing.

## 1. Como mandar

1. Uma linha antes do checklist: "Responda só o que souber. O que ficar em branco eu resolvo, te entrego modelo pronto ou pergunto depois, uma coisa por vez. A senha da conta de teste NÃO vem agora."
2. Mande o checklist da seção 2 em code block, só com os blocos do módulo escolhido:
   - **Meta:** A, B, C, D (D1 e D3), E (E1 a E14 e E24), F, H (H1 a H4 e H6), I e J (J1 e J2).
   - **Google:** A, B, C (C1 a C3 e C5), D (D2 e D3), E (E15 a E24), G, H (H1, H2, H5 e H6), I e J (J3 e J4).
   - **As duas:** todos os blocos.
3. Logo abaixo do checklist, mostre a explicação das autorizações (seção 3).
4. A mensagem termina aí (regra da parada).

Aceite resposta em qualquer formato: lista, texto corrido, áudio transcrito, print. Se vier link, abra. Se vier arquivo, confira.

## 2. O checklist

```
BRIEFING ÚNICO . APP APPROVAL
Responda só o que souber. Em branco, eu resolvo ou pergunto depois.

A. EMPRESA
A1. Razão social (igual ao CNPJ) e nome fantasia:
A2. CNPJ (ou documento da empresa no país), cidade e país:
A3. Endereço e telefone comercial (iguais aos do documento):
A4. E-mail de contato do app (alguém lê todo dia; de preferência no domínio da empresa):
A5. E-mail de suporte ao usuário (pode ser o mesmo):

B. O SISTEMA
B1. Nome do app (o cliente vê esse nome na janela de login; sem Facebook, Insta, Meta, WhatsApp, Google):
B2. Em uma frase: o que o sistema faz e para quem:
B3. Endereço do sistema (painel) e da tela de login:
B4. O sistema já está no ar?  ( ) sim  ( ) em parte  ( ) ainda não
B5. Quem desenvolve:  ( ) eu  ( ) um dev  ( ) o Claude Code  ( ) uma empresa
B6. Tecnologia, se souber (ex.: Next.js, WordPress, Bubble, Lovable):
B7. Quem vai usar:  ( ) só a minha equipe  ( ) meus clientes (outras empresas)  ( ) público em geral
B8. Onde roda:  ( ) navegador (web)  ( ) app de iPhone  ( ) app de Android

C. SITE E PÁGINAS PÚBLICAS (precisam abrir sem login)
C1. Domínio próprio e página inicial (ex.: suaagencia.com.br):
C2. Política de privacidade:  ( ) tenho, link: ____  ( ) não tenho
C3. Termos de uso:  ( ) tenho, link: ____  ( ) não tenho
C4. Exclusão de dados (página de instruções):  ( ) tenho, link: ____  ( ) não tenho
C5. Onde o site é feito (ex.: WordPress, Wix, Webflow, Framer, código próprio):

D. ARQUIVOS DE MARCA
D1. Ícone quadrado 1024x1024 (PNG ou JPG, até 5 MB) para a Meta:  ( ) tenho, está em: ____  ( ) não tenho
D2. Logo quadrado 120x120 (PNG ou JPG, até 1 MB) para o Google:  ( ) tenho, está em: ____  ( ) não tenho
D3. Categoria do app:  ( ) escolha por mim  ( ) prefiro: ____

E. O QUE O SISTEMA FAZ (marque o que ele faz HOJE, na versão que será avaliada)
Meta
E1.  ( ) Conectar a Página do Facebook e o Instagram do cliente ao sistema
E2.  ( ) Responder mensagens do Messenger
E3.  ( ) Responder mensagens do Direct do Instagram
E4.  ( ) Ler e responder ou ocultar comentários da Página
E5.  ( ) Ler e responder ou ocultar comentários do Instagram
E6.  ( ) Publicar ou agendar posts na Página
E7.  ( ) Publicar ou agendar posts no Instagram
E8.  ( ) Mostrar relatório de anúncios (gasto, cliques, leads)
E9.  ( ) Criar, pausar ou editar campanhas
E10. ( ) Receber no sistema os leads dos formulários de anúncio
E11. ( ) Enviar e receber mensagens de WhatsApp pelo sistema
E12. ( ) Uma pessoa da equipe responder mensagem depois de 24 horas
E13. ( ) Mostrar métricas orgânicas da Página ou do Instagram (alcance, seguidores)
E14. ( ) Entrar no sistema com o Facebook (só login)
Google
E15. ( ) Entrar no sistema com o Google (só login)
E16. ( ) Enviar e-mail pelo Gmail do usuário
E17. ( ) Ler e-mails do Gmail do usuário
E18. ( ) Criar ou ler eventos na Agenda do Google
E19. ( ) Abrir ou salvar arquivos do Drive (só os que o usuário escolher)
E20. ( ) Acessar o Drive inteiro do usuário
E21. ( ) Relatórios ou gestão de campanhas do Google Ads
E22. ( ) Responder avaliações ou publicar no Perfil da Empresa (Google Maps)
E23. ( ) Ler ou escrever em Planilhas Google
E24. ( ) Outra coisa (descreva):

F. CONTAS E ATIVOS DE TESTE (META)
F1. Portfólio empresarial (antigo Business Manager): nome e se a empresa já é verificada:
F2. Página do Facebook real para o teste:
F3. Instagram profissional ligado a essa Página (@):
F4. Conta de anúncios para o teste (nome ou ID):
F5. Número de WhatsApp Business para o teste (se usar):
F6. Quem conecta as contas:  ( ) cada cliente conecta a dele pelo botão "Continuar com o Facebook"  ( ) minha agência já tem acesso aos ativos dos clientes no portfólio dela
F7. Se marcou E12: existe conversa real de cliente com mais de 24 horas e menos de 7 dias para mostrar?

G. GOOGLE
G1. Conta Google que será dona do projeto (de preferência no domínio da empresa):
G2. A empresa usa Google Workspace?  ( ) sim  ( ) não
G3. O domínio já está no Google Search Console?  ( ) sim  ( ) não  ( ) não sei
G4. Onde o domínio é administrado:  ( ) Registro.br  ( ) Cloudflare  ( ) Hostinger  ( ) GoDaddy  ( ) outro: ____  ( ) não sei
G5. Já existe projeto no Google Cloud para este sistema?  ( ) sim, ID: ____  ( ) não
G6. Se marcou E22: o Perfil da Empresa é verificado há mais de 60 dias e tem o site na ficha?  ( ) sim  ( ) não

H. DADOS E PRIVACIDADE
H1. Onde os dados ficam guardados (provedor e país; ex.: Vercel/EUA, Supabase/EUA, AWS/Brasil):  ( ) não sei, o dev responde
H2. Empresa responsável pelos dados (controladora) e país:
H3. Nos últimos 12 meses, a empresa entregou dados de usuários a autoridades por pedido de segurança nacional?  ( ) não  ( ) sim
H4. A empresa adota a política de pedidos de autoridades do modelo pronto da skill?  ( ) sim  ( ) não  ( ) quero ver antes
H5. Os dados do Google vão treinar algum modelo de IA?  ( ) não  ( ) sim
H6. Por quanto tempo guarda os dados e como a pessoa pede exclusão (se souber):

I. CONTA DE TESTE DO ANALISTA (a senha NÃO vem agora)
I1. Já existe no seu sistema uma conta só para o analista?  ( ) sim, e-mail: ____  ( ) não
I2. Ela entra direto no painel, sem cadastro, código por e-mail, 2FA, captcha ou plano pago?  ( ) sim  ( ) não  ( ) não sei

J. AUTORIZAÇÕES (marque com X o que você autoriza eu fazer em nome da empresa)
J1. ( ) Marcar as declarações de uso permitido e as certificações da Meta
J2. ( ) Aceitar os Termos da Plataforma e as Políticas de Desenvolvedor da Meta
J3. ( ) Aceitar os termos do Google Cloud e a política de dados de usuário das APIs do Google
J4. ( ) Criar o registro TXT no seu domínio para provar ao Google que ele é seu
```

## 3. Explicação das autorizações (mostre junto do bloco J)

- **J1:** em cada permissão, a Meta pede uma caixa do tipo "I agree" dizendo que o app vai usar aquele acesso só do jeito descrito, pede a confirmação das respostas sobre tratamento de dados (com o que você respondeu no bloco H) e pede certificações na renovação e na Verificação de Uso de Dados. Marcar é a empresa assumir esse compromisso. Eu só marco o que for verdade.
- **J2:** ao virar desenvolvedor e ao criar o app, a Meta pede para aceitar os Termos da Plataforma: usar os dados só para o que foi declarado, não vender nem repassar, proteger, apagar quando pedirem e aceitar auditoria.
- **J3:** no primeiro uso do Google Cloud e na tela de consentimento, o Google pede para aceitar os termos de serviço e a Política de Dados do Usuário das APIs do Google, que inclui o Uso Limitado (usar os dados só para a função que a pessoa vê).
- **J4:** criar um registro TXT no seu domínio não mexe no site nem no e-mail. Só prova ao Google que o domínio é seu. Eu só faço se você estiver logado no painel do domínio.

Sem a marcação, eu deixo cada tela pronta e você clica. Nada disso autoriza enviar ou publicar: o envio sempre pede o seu OK na hora.

## 4. Depois que o usuário responder

### 4.1 Conferir sem perguntar

- **Links:** abra cada um (WebFetch ou uma aba do Chrome). Confira: abre sem login, usa HTTPS, fala do app ou da empresa, está no domínio da empresa. Link que não abre é pendência, não suposição.
- **Arquivos:** confira formato, dimensão e tamanho. No Claude Code: `sips -g pixelWidth -g pixelHeight arquivo.png` (Mac) ou `file arquivo.png`. Ícone da Meta: quadrado, de 512x512 a 1024x1024 (use 1024x1024), até 5 MB, PNG, JPG ou GIF. Logo do Google: quadrado, 120x120 para melhor exibição, até 1 MB, PNG, JPG ou BMP. Nenhum dos dois pode usar logo ou nome da Meta ou do Google.
- **Nome do app:** sem "Facebook", "FB", "Face", "Book", "Insta", "Meta", "WhatsApp", "Zap", "Google", "Gmail" ou parecidos, e igual em todo lugar (site, app, painel).
- **Domínio e DNS:** no Claude Code, `dig +short NS dominio.com.br` mostra quem administra o DNS (útil quando G4 = não sei) e `dig +short TXT dominio.com.br` mostra os registros TXT.
- **Coerência:** o que foi marcado em E bate com a frase de B2? Se E9 (campanhas) foi marcado e B2 só fala de relatório, pergunte.

### 4.2 Triagem: precisa mesmo de análise?

**Meta**

- Só a equipe da própria empresa usa, todos com função no app, e só com ativos da própria empresa: não precisa de App Review. O acesso padrão (Standard Access) basta. A skill configura o app, explica por que não há envio e encerra.
- Acessa Página, Instagram, conta de anúncios ou WhatsApp de clientes (outras empresas): precisa de acesso avançado (Advanced Access), que pede App Review e a verificação da empresa.
- Só usa o WhatsApp do próprio número da empresa: em geral não precisa de análise. Veja `manual-meta.md`, seção WhatsApp.

**Google**

- Só pessoas do Google Workspace da própria empresa: público Interno, sem verificação.
- Só login (openid, e-mail e perfil): sem verificação de escopo. A verificação de marca só é necessária se quiser mostrar nome e logo na tela de consentimento.
- Escopo sensível ou restrito usado por gente de fora: verificação obrigatória (e CASA no restrito).
- Uso pessoal, com menos de 100 usuários: pode ficar em Teste, com aviso de app não verificado.

Diga a conclusão da triagem em uma linha no Mapa do briefing.

### 4.3 Mapa do briefing

Mostre um quadro curto, um item por linha:

```
Mapa do briefing . {APP}

✔ Empresa e contatos
✔ Nome do app
⚙ Categoria: escolhi "Business and Pages" (Negócios e Páginas)
✘ Política de privacidade: não existe. Te entrego pronta e digo onde publicar
⏳ Onde os dados ficam: o dev responde (vai no prompt do Claude Code)
? Conta de anúncios de teste: pergunta abaixo

Triagem: precisa de App Review (o sistema acessa ativos de clientes)
```

Legenda: ✔ ok · ⚙ resolvi com um padrão · ✘ falta, com modelo pronto · ⏳ pendência de outra pessoa · ? pergunta

### 4.4 Perguntas que bloqueiam (uma por vez)

Só pergunte o que impede a execução e não tem padrão seguro:

- **B1, nome do app:** sem ele não dá para criar nada.
- **A1 e A2, empresa:** sem ela não há verificação da empresa nem página legal.
- **C1, domínio:** o Google exige domínio próprio verificado; a Meta precisa de site. Sem domínio, explique que custa poucas dezenas de reais por ano (Registro.br, para .com.br) e que a skill segue o resto enquanto ele compra.
- **E, funções:** se nada foi marcado.
- **F6, quem conecta as contas:** se marcou alguma função da Meta.
- **G1, conta Google dona do projeto:** no módulo Google.
- **H3:** nunca presuma a resposta sobre pedidos de autoridades.

Todo o resto tem padrão (seção 4.5) ou vira pendência na Ficha.

### 4.5 Padrões que a skill aplica sozinha (e anota na Ficha)

| Item | Padrão |
|---|---|
| Categoria na Meta | "Business and Pages" (Negócios e Páginas) para gestão de Página, Instagram e anúncios; "Messaging" (Mensagens) para atendimento; "Productivity" (Produtividade) para o resto |
| Finalidade do app (App purpose) | "Clients" quando outras empresas usam; "Yourself or your own business" quando só a equipe usa |
| Modo de conexão na Meta | Facebook Login for Business quando cada cliente conecta as contas dele. System User do portfólio da agência quando F6 = a agência já tem acesso aos ativos |
| Tipo de token do login | Token de acesso do usuário. Token do usuário do sistema só se o sistema trabalha sozinho, sem a pessoa logada (leads, inbox, agendamentos), e o cliente tem portfólio empresarial |
| Caminho do Instagram | Pelo Facebook Login for Business (permissões instagram_*). Se o sistema é só de Instagram, sem Página nem anúncios, apresente no plano a opção do Login do Instagram (instagram_business_*) e use a escolhida |
| Endereços do sistema | O contrato de rotas de `prompt-claude-code.md`, com o domínio do usuário |
| Exclusão de dados na Meta | Link de instruções (página pública). O callback entra quando o dev publicar |
| Público no Google | Externo quando há gente de fora; Interno quando é só o Workspace da empresa |
| Nome da configuração do login | "{APP} Login" |
| E-mail de suporte | O mesmo do contato, se não informado |
| Idioma dos textos para as plataformas | Inglês |
| Plataforma do app (B8) | Website. iPhone e Android só se marcados, com os dados que o dev passar |

### 4.6 Quando falta algo, o que a skill entrega

| Falta | A skill entrega | Onde publicar |
|---|---|---|
| Política de privacidade | Texto pronto, bilíngue, com os dados da empresa (`paginas-legais.md`) | No site, no mesmo domínio da página inicial (ex.: suaagencia.com.br/privacidade) |
| Termos de uso | Texto pronto | Mesmo domínio (ex.: /termos) |
| Exclusão de dados | Página de instruções pronta | Mesmo domínio (ex.: /exclusao-de-dados) |
| Página inicial que explica o produto | Texto da página, com os links obrigatórios | Raiz do domínio ou página do produto |
| Política de pedidos de autoridades | Modelo curto, para a empresa adotar antes de responder H4 | Arquivo interno da empresa (não precisa publicar) |
| Ícone ou logo | Medidas exatas e orientação (Canva, designer). Se houver Python com Pillow, a skill pode gerar um provisório simples (inicial do nome na cor da marca), para trocar antes do envio | Upload no painel |
| Conta de teste | Instrução para o dev criar, no prompt do Claude Code | No sistema |
| Documentos da verificação da empresa | Lista do que separar: Comprovante de Inscrição do CNPJ (cartão CNPJ), contrato social e um comprovante com endereço ou telefone no nome da empresa. A lista oficial aparece na tela e muda por país | Upload no Security Center (humano) |
| Domínio verificado no Google | A skill faz na Rodada 1 (Search Console e registro TXT) | Painel do domínio |

## 5. A Ficha (crie ao fim da Etapa 1)

Arquivo `{APP} - Ficha.md`, atualizado ao fim de cada etapa. Nunca leva senha, segredo ou token.

```
# Ficha . {APP} . App Approval

Atualizada em: {data} · Etapa atual: {n} · Módulos: {Meta / Google}

## Empresa
- Razão social, CNPJ, cidade e país:
- Contato do app e suporte:
- Domínio e páginas públicas (status de cada link):

## Meta
- App ID:
- Portfólio empresarial e status da verificação:
- Modo de conexão e tipo de token:
- config_id do Facebook Login for Business:
- Permissões e recursos do plano:
- Rodada 1 (tela por tela, ✔ ou ✘):
- Rodada 2 (chamadas de API por permissão, textos, vídeos):
- Envio (data, status, ID da submissão):

## Google
- Project ID e Project Number:
- Client ID (o segredo fica com o dev):
- Escopos do plano e classificação vista no console:
- Domínio verificado no Search Console:
- Marca (rascunho, verificada, publicada):
- Status de publicação (Teste ou Em produção) e usuários de teste:
- Verificação (data, status, pedidos de Google Ads e Perfil da Empresa):

## Decisões e padrões aplicados

## Autorizações (J1 a J4)

## Pendências (de quem, o quê, até quando)

## Histórico de envios e respostas
```

## 6. O Checklist do dono (gere na Etapa 4)

Arquivo `{APP} - Checklist do dono.md`: só o que é do humano, na ordem certa, em português simples. Cada item diz onde, o que fazer e como saber que deu certo. Tire os itens que não se aplicam e acrescente as pendências da Ficha.

```
# Checklist do dono . {APP}

Eu cuido de todo o resto. Estes passos são seus, nesta ordem.

META
1. Entrar na Meta no Chrome quando eu pedir (com o seu 2FA).
   Deu certo quando: eu aviso que entrei no painel.
2. Anexar os documentos da verificação da empresa e clicar em enviar (se ainda não for verificada).
   Deu certo quando: o status muda para "Em análise" e depois "Verificada".
3. Publicar as páginas legais que eu te entreguei (se faltavam).
   Deu certo quando: cada link abre numa janela anônima.
4. Colar o arquivo "{APP} - Prompt Claude Code.md" no Claude Code, na pasta do sistema (ou mandar ao seu dev), e me trazer o relatório de volta.
   Deu certo quando: o relatório chega no formato pedido.
5. Copiar o App Secret (Configurações do app > Básico > Mostrar) direto para a variável META_APP_SECRET na hospedagem do sistema. Nunca no chat.
   Deu certo quando: o login "Continue with Facebook" funciona no sistema.
6. Definir a senha da conta do analista ({TEST EMAIL}) no sistema.
   Deu certo quando: você entra com ela numa janela anônima e cai direto no painel.
7. Usar cada função uma vez com as suas contas conectadas (gera as chamadas que a Meta exige).
   Deu certo quando: eu confirmo na página Testing.
8. Colar o token de verificação do webhook no painel, quando eu pedir.
   Deu certo quando: a Meta mostra o webhook verificado.
9. Me passar a senha da conta do analista (só dela), quando eu pedir.
10. Gravar os vídeos pelo arquivo "{APP} - Roteiros dos vídeos.md".
11. Subir cada vídeo no card da permissão certa.
    Deu certo quando: eu confiro que todos ficaram salvos.
12. Dar o OK do envio ("pode enviar").
13. Depois da aprovação, dar o OK para publicar ("pode publicar").

GOOGLE
1. Entrar no Google Cloud no Chrome quando eu pedir.
2. Arrastar o logo 120x120 no campo que eu deixar aberto (se eu não conseguir subir).
3. Criar o registro TXT no seu domínio (se não me autorizou a fazer).
   Deu certo quando: o Search Console mostra o domínio verificado.
4. Na criação do cliente OAuth, baixar o arquivo JSON com o segredo e entregar ao dev (variável GOOGLE_CLIENT_SECRET). Nunca no chat.
5. Colar o prompt no Claude Code e me trazer o relatório.
6. Gravar o vídeo pelo roteiro, subir no YouTube como Não listado e me passar o link.
   Deu certo quando: o link abre numa janela anônima.
7. Se houver escopo restrito: contratar o laboratório do CASA quando o Google pedir.
8. Dar o OK do lote final ("pode enviar").
9. Ler os e-mails do Google no contato do projeto e me mostrar qualquer pedido de informação.
```
