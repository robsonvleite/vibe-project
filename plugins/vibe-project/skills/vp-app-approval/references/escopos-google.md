# Escopos do Google . vp-app-approval

Catálogo para montar o plano de escopos (Etapa 2) e escrever as justificativas da verificação. Escopo é cada pedaço da conta Google que o app pede (ex.: "enviar e-mail em seu nome"). Quanto mais estreito, mais simples e rápida a aprovação. Fonte: lista de escopos, página de escopos restritos e guias de verificação do Google, conferidos em 30/10/2026.

**A classificação que vale é a que a tela Data Access mostra** ao adicionar o escopo (não sensível, sensível ou restrito). A tabela abaixo traz a classificação típica; se o console mostrar outra, use a do console, atualize a Ficha e avise o usuário.

## 1. O que cada classe exige

| Classe | O que exige | Prazo que o Google informa |
|---|---|---|
| Não sensível | Nada além da marca (e a verificação de marca só se quiser mostrar nome e logo na tela de consentimento) | Marca: minutos (automática) ou 2 a 3 dias úteis (manual) |
| Sensível | Marca publicada, justificativa por escopo e vídeo de demonstração | Cerca de 10 dias úteis |
| Restrito | Tudo do sensível, mais a avaliação de segurança anual (CASA) feita por laboratório credenciado e paga pela empresa | Algumas semanas (o Google fala em cerca de 6), mais o tempo do laboratório |

Os prazos são estimativas do próprio Google, sem garantia.

## 2. Funções do briefing e o escopo mais estreito

| Função (briefing) | Escopo recomendado | Classe típica | Evite (mais largo) |
|---|---|---|---|
| E15. Login com Google | `openid`, `https://www.googleapis.com/auth/userinfo.email`, `https://www.googleapis.com/auth/userinfo.profile` | Não sensível | |
| E16. Enviar e-mail | `https://www.googleapis.com/auth/gmail.send` | Sensível | gmail.compose, gmail.modify e mail.google.com (restritos) |
| E17. Ler e-mails | `https://www.googleapis.com/auth/gmail.readonly` | Restrito (CASA) | gmail.modify e mail.google.com |
| E18. Agenda | `https://www.googleapis.com/auth/calendar.events` (ou os mais estreitos: `calendar.events.owned`, `calendar.app.created`, `calendar.events.readonly`) | Sensível (confirme os estreitos no console) | `https://www.googleapis.com/auth/calendar` (todas as agendas, inclusive compartilhar e apagar) |
| E19. Drive, só arquivos escolhidos | `https://www.googleapis.com/auth/drive.file` com o seletor de arquivos do Google (Picker) | Não sensível | drive e drive.readonly (restritos) |
| E20. Drive inteiro | `https://www.googleapis.com/auth/drive.readonly` (só ler) ou `https://www.googleapis.com/auth/drive` | Restrito (CASA) | Primeiro veja se drive.file resolve |
| E21. Google Ads | `https://www.googleapis.com/auth/adwords` | Sensível | |
| E22. Perfil da Empresa | `https://www.googleapis.com/auth/business.manage` | Aparece como não sensível; o acesso depende da aprovação da Business Profile API (`manual-google.md`) | |
| E23. Planilhas | `drive.file` quando o app cria a planilha ou o usuário escolhe a planilha | Não sensível | `https://www.googleapis.com/auth/spreadsheets` (todas as planilhas, sensível) |

**Escopos restritos oficiais que mais aparecem** (a lista completa, que inclui Google Fit, Chat, Data Portability e Health, está na página oficial de escopos restritos, link em `manual-google.md`, seção 14): Gmail (`mail.google.com`, gmail.readonly, gmail.metadata, gmail.modify, gmail.insert, gmail.compose, gmail.settings.basic, gmail.settings.sharing) e Drive (drive, drive.readonly, drive.activity, drive.activity.readonly, drive.metadata, drive.metadata.readonly, drive.scripts, drive.meet.readonly).

## 3. Quando o plano tem escopo restrito (CASA)

Antes de seguir, a skill avisa em português simples e propõe a alternativa mais estreita:

```
Atenção: o escopo {ESCOPO} é restrito.
Para usar, além da verificação, o Google exige uma avaliação de segurança anual (CASA) feita por um laboratório credenciado, paga pela empresa.
Custo: de algumas centenas a alguns milhares de dólares por ano, conforme o nível e o laboratório (confira o preço atual na lista oficial de laboratórios).
Prazo: algumas semanas a mais, e repete todo ano.

Alternativa mais estreita: {ALTERNATIVA}, que {O QUE ELA FAZ}. Ela {não precisa de CASA / só precisa de justificativa e vídeo}.

1 - Fico com a alternativa (recomendado)
2 - Quero o escopo restrito mesmo assim
```

Alternativas que mais resolvem:

- **Enviar e-mail sem ler a caixa:** gmail.send (sensível) no lugar de gmail.compose ou gmail.modify (restritos).
- **Trabalhar com arquivos do Drive:** drive.file com o Picker (não sensível) no lugar de drive ou drive.readonly (restritos). O usuário escolhe o arquivo, o app só vê o que ele escolheu ou o que o próprio app criou.
- **Planilha de relatório:** o app cria a planilha com drive.file, no lugar de spreadsheets.
- **Agenda:** calendar.events (ou um escopo de eventos ainda mais estreito) no lugar de calendar.
- **Ler e-mails de verdade é o produto** (ex.: CRM que importa e-mails): não há alternativa. Siga com CASA e deixe custo e prazo na Ficha.

## 4. Fichas dos escopos

Cada ficha: o que é em português (use no plano), a classe típica, o que o vídeo precisa mostrar e um modelo de justificativa em inglês. Troque as chaves e reescreva o que não bater com o sistema real. Cada justificativa diz: a função que o usuário vê, onde ela fica, como ele inicia a ação, como os dados são usados e guardados, e por que um escopo mais estreito não serve.

### openid, userinfo.email e userinfo.profile (login)

- **Em português:** identifica a pessoa (nome, e-mail e foto) para ela entrar no sistema com a conta Google.
- **Classe:** não sensível. Não pede justificativa nem vídeo. A tela de consentimento mostra o nome e o logo do app só depois da verificação de marca.
- **No vídeo (se houver outros escopos):** o clique em "Sign in with Google" e a pessoa entrando.

### gmail.send

- **Em português:** envia e-mail pela conta Gmail da pessoa, sem ler a caixa de entrada.
- **Classe:** sensível.
- **No vídeo:** o usuário escrevendo o e-mail no sistema, clicando em enviar e o e-mail aparecendo em "Enviados" no Gmail.
- **Modelo:** "{APP} lets {USER TYPE} send {TYPE OF EMAIL, e.g. proposals and follow up emails} to their own clients from {PATH}, using their Gmail address so replies come back to their inbox. The user writes or edits the message, reviews it and clicks "Send"; {APP} then calls the Gmail API with gmail.send to send that one message. We do not read, store or modify any other email. A narrower scope does not exist for sending: gmail.send is already the send only scope, and we do not request gmail.compose or gmail.modify because {APP} never needs to read the mailbox or manage drafts."

### gmail.readonly

- **Em português:** lê os e-mails e as configurações do Gmail da pessoa. É restrito: exige CASA.
- **Classe:** restrito.
- **No vídeo:** o usuário conectando o Gmail e a função que usa os e-mails (ex.: e-mails do cliente aparecendo na ficha do cliente no CRM), com o mesmo e-mail visível no Gmail.
- **Modelo:** "{APP} is a CRM for {USER TYPE}. On the client page ({PATH}) we show the email conversation between the user and that client, so the whole history is in one place. To build this view we read the messages exchanged with the client's address using gmail.readonly, only after the user connects Gmail and only for addresses saved as clients. We store {WHAT, e.g. subject, date and snippet} encrypted and delete it when the user disconnects Gmail or deletes the client. gmail.metadata is not enough because the user needs to read the content of the message in {APP}, and gmail.send does not give read access. Data is never used for advertising or to train AI models, and people at {COMPANY} do not read it except with the user's explicit consent for support."

### calendar.events

- **Em português:** cria, edita e lê eventos nas agendas da pessoa (sem mexer no compartilhamento das agendas).
- **Classe:** sensível.
- **No vídeo:** o usuário agendando no sistema e o evento aparecendo no Google Agenda.
- **Modelo:** "When a lead books a meeting in {APP} ({PATH}), the user clicks "Add to Google Calendar" and {APP} creates the event, with the guest and the video link, in the calendar the user chose. If the meeting is moved in {APP}, we update the same event. We use calendar.events only for the events {APP} creates or that the user selects, and we store only the event ID. The full calendar scope is not needed because we never manage calendar sharing or delete calendars{IF APPLICABLE: and calendar.app.created does not work because users want the meetings in their main calendar, where they already see their day}."

### drive.file (com o Picker)

- **Em português:** dá acesso só aos arquivos que a pessoa escolhe no seletor do Google ou que o próprio app cria. O resto do Drive fica invisível para o app.
- **Classe:** não sensível. Não pede vídeo de escopo, mas mostre o uso se o vídeo existir por outro escopo.
- **Dica para o dev:** usar o Google Picker para o usuário escolher o arquivo.

### drive.readonly e drive

- **Em português:** leem (ou leem e alteram) todos os arquivos do Drive da pessoa. Restritos: exigem CASA.
- **No vídeo:** a função que precisa do Drive inteiro (ex.: busca em todas as pastas), com o resultado conferido no Drive.
- **Modelo:** "{APP} {FEATURE THAT TRULY NEEDS THE WHOLE DRIVE, e.g. indexes every contract in the user's Drive so they can search all of them from {PATH}}. The user starts it by clicking "{BUTTON}". drive.file does not work because {CONCRETE REASON, e.g. the contracts already exist in many folders and the user would have to pick hundreds of files one by one}. We read only {WHAT}, store {WHAT/HOW}, and delete it when the user disconnects. Data is never used for advertising or AI training."

### adwords

- **Em português:** lê e gerencia as campanhas do Google Ads das contas que a pessoa autorizar.
- **Classe:** sensível. Além da verificação OAuth, o projeto precisa do nível de acesso da Google Ads API (`manual-google.md`).
- **No vídeo:** o login, a escolha da conta do Google Ads e o relatório (ou a ação na campanha) aparecendo no sistema, conferido no Google Ads.
- **Modelo:** "Agencies use {APP} to report and manage their clients' Google Ads accounts. After the user connects Google Ads in {PATH}, they choose the accounts to bring in and {APP} shows campaign performance (cost, clicks, conversions, cost per conversion) by day and by campaign{IF MANAGEMENT: and lets a team member pause a campaign or change its budget after confirming}. The adwords scope is the only scope that gives access to the Google Ads API, so there is no narrower option. Data is used only for these reports and actions for the same agency."

### business.manage

- **Em português:** gerencia o Perfil da Empresa no Google (avaliações, posts, dados da ficha).
- **Classe:** aparece como não sensível no console, mas o projeto só chama a API depois de aprovado no formulário da Business Profile API.
- **No vídeo (se pedido):** a lista de locais, a resposta a uma avaliação confirmada pelo usuário e a resposta aparecendo no Google Maps.
- **Modelo:** "{APP} shows the reviews of the business locations the user manages in {PATH}. A team member writes a reply, reviews it and clicks "Publish reply"; {APP} posts it to the Business Profile with business.manage. We only access the locations the user authorizes and nothing is posted automatically."

### spreadsheets

- **Em português:** lê e altera todas as planilhas da pessoa. Prefira drive.file quando o app cria a planilha.
- **Classe:** sensível.
- **Modelo:** "{APP} exports the monthly report to a Google Sheet the user already uses in {PATH} and keeps it updated every day. The user selects the spreadsheet once{IF: and we cannot use drive.file because the sheet is shared by the client and must keep its original ID and formulas}. We only write to the tab named "{TAB}"."

## 5. Como apresentar o plano (Etapa 2)

```
Plano de escopos . {APP} . Google

Público: Externo (clientes de fora usam)

Escopos ({N})
- openid, e-mail e perfil: identificam a pessoa no login com Google. Não sensíveis.
- gmail.send: envia o e-mail que o usuário escreveu no sistema, sem ler a caixa dele. Sensível: pede justificativa e vídeo. Por quê: E16.
- ...

O que isso significa
- Verificação de marca: sim (nome e logo na tela de consentimento)
- Verificação de escopos sensíveis: sim, cerca de 10 dias úteis depois do envio
- CASA: não

Autorizações marcadas: J3, J4

1 - Aprovo o plano
2 - Quero mudar (diga o que tirar ou incluir)
```
