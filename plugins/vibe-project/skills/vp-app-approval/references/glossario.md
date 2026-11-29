# Glossário . vp-app-approval

Use estas frases na primeira vez que o termo aparecer na conversa. Uma frase, sem aula. Depois, use o termo normalmente.

## Gerais

- **App (Meta) e projeto (Google):** o cadastro do seu sistema dentro da plataforma. É ele que pede acesso aos dados e que passa pela aprovação.
- **API:** a porta pela qual o seu sistema conversa com a Meta ou com o Google (ler mensagens, publicar, puxar relatório).
- **Chamada de API:** cada vez que o sistema usa essa porta. A Meta quer ver pelo menos uma chamada de cada permissão antes do envio.
- **Dev:** quem programa o seu sistema (você, um desenvolvedor contratado ou o Claude Code).
- **Claude Code:** o assistente de programação que monta as telas a partir do prompt que eu te entrego.
- **Claude in Chrome:** a extensão que me deixa clicar e preencher no seu navegador, nas suas contas, enquanto você acompanha.
- **Conta de teste:** um login do seu sistema criado só para o analista entrar e testar tudo. Nunca a sua conta pessoal.
- **Analista:** a pessoa da Meta ou do Google que testa o seu sistema antes de aprovar.
- **Token:** uma chave digital que o sistema usa para acessar a conta de alguém sem a senha. Vale como senha: nunca vai para o chat.
- **Segredo (App Secret, client secret):** a senha do próprio app. Fica só com o dev, guardada no servidor.
- **Webhook:** um aviso automático que a plataforma manda ao seu sistema quando algo acontece (mensagem nova, comentário, lead).
- **Token de verificação do webhook:** uma palavra-chave combinada entre o painel e o servidor para provar que o endereço do webhook é seu. O dev cria e você cola no painel.
- **Callback ou URL de retorno:** o endereço do seu sistema para onde a plataforma devolve a pessoa depois do login.
- **Contrato de rotas:** a lista de endereços que eu cadastro nos painéis e que o Claude Code usa no sistema, para tudo bater sem combinar nada.
- **Domínio verificado:** prova de que o site é seu, feita uma vez na ferramenta da plataforma.
- **Registro TXT:** uma linha de texto que você (ou eu, com a sua autorização) coloca nas configurações do domínio para provar que ele é seu. Não mexe no site nem no e-mail.
- **Screencast:** o vídeo de tela que mostra o analista como testar cada acesso.
- **Ficha:** o arquivo que guarda o estado do processo (IDs, decisões, pendências) para continuarmos em outra conversa.

## Meta

- **Portfólio empresarial (antigo Business Manager):** o painel onde a empresa reúne Páginas, Instagram, contas de anúncios, WhatsApp e apps.
- **Verificação da empresa:** a Meta confere documentos para confirmar que a empresa existe. Sem ela, o app não atende clientes.
- **Permissão:** cada tipo de acesso que o app pede (ex.: responder o Direct do Instagram). Só se pede o que o sistema usa.
- **Recurso (feature):** um acesso especial que não é permissão, como o Human Agent ou o Marketing API Access Tier.
- **Acesso padrão (Standard Access):** o acesso que todo app já tem, que só vale para quem tem função no app e para os ativos da própria empresa.
- **Acesso avançado (Advanced Access):** o acesso que vale para qualquer cliente. Precisa de análise e da verificação da empresa.
- **Análise do app (App Review):** o envio em que a Meta testa o sistema e aprova ou recusa cada permissão.
- **Caso de uso:** o grupo de funções do app (Páginas, Instagram, anúncios, WhatsApp). A Meta organiza as permissões por ele.
- **Testing (Teste):** a página do painel que mostra se cada permissão já teve chamada de API.
- **Publish (Publicar):** a página que coloca o app no ar para todos, depois da aprovação.
- **Facebook Login for Business:** o botão "Continue with Facebook" no seu sistema, em que cada cliente escolhe quais Páginas e contas libera.
- **config_id:** o código que liga o botão de login do seu sistema à configuração de login do seu app na Meta.
- **Token do usuário do sistema (System User):** um "usuário robô" do portfólio, usado quando o sistema trabalha sozinho no servidor ou acessa ativos que os clientes já compartilharam com a sua empresa.
- **Human Agent:** autorização para uma pessoa da equipe responder uma mensagem depois de 24 horas, até 7 dias depois da última mensagem do cliente.
- **Marketing API Access Tier:** o nível de uso da API de anúncios. O nível completo pede 500 chamadas em 15 dias com poucos erros.
- **Data Use Checkup (Verificação de Uso de Dados):** a revisão anual em que a empresa confirma que ainda usa cada permissão do jeito aprovado.
- **Perguntas de tratamento de dados:** o questionário sobre quem processa e quem controla os dados e sobre pedidos de autoridades.
- **Funções do app (App roles):** administrador, desenvolvedor e testador; quem tem função usa o app antes da aprovação.
- **Tech Provider:** app que atende outras empresas, como o sistema de uma agência para os clientes dela.
- **Embedded Signup (cadastro incorporado):** a janela em que o cliente conecta o WhatsApp dele ao seu sistema.
- **WABA:** a conta do WhatsApp Business na Meta, onde ficam o número e os modelos de mensagem.
- **Card:** cada bloco do envio da análise, um por permissão, com descrição, concordância e vídeo.

## Google

- **OAuth:** o padrão do "Login com Google": a pessoa autoriza o seu sistema a acessar parte da conta dela sem entregar a senha.
- **Google Cloud:** a plataforma onde fica o projeto do seu sistema no Google.
- **Google Auth Platform:** a área do projeto onde ficam a marca, o público, os clientes, os escopos e a verificação (antes chamada "Tela de consentimento OAuth").
- **Tela de consentimento:** a janela do Google que mostra o nome do seu app e o que ele quer acessar, com o botão de permitir.
- **Branding (marca):** nome, logo, página inicial, privacidade, termos e domínios que aparecem para quem autoriza.
- **Verify branding e Publish branding:** conferir a marca (o Google checa em minutos ou em poucos dias) e depois colocar no ar, em até 7 dias.
- **Audience (público):** quem pode autorizar o app: Interno (só a sua empresa) ou Externo (qualquer conta Google).
- **Testing e In production:** em teste, só os usuários de teste entram (até 100); em produção, qualquer pessoa.
- **Usuário de teste:** conta Google liberada para usar o app antes da verificação. Cada uma gasta uma vaga das 100 do projeto, para sempre.
- **Cliente OAuth (Client ID):** a identidade do seu sistema no login com Google. O ID não é segredo; o segredo do cliente é.
- **Escopo:** cada pedaço da conta Google que o app quer acessar (ex.: só enviar e-mail, ou ler todos os e-mails). Quanto mais estreito, mais fácil aprovar.
- **Escopo sensível:** acessa dado pessoal. Exige justificativa e vídeo.
- **Escopo restrito:** acessa dado muito sensível (e-mails, Drive inteiro). Exige tudo do sensível e mais o CASA.
- **Verification Center (Central de verificação):** onde se envia e se acompanha a verificação.
- **CASA:** avaliação de segurança anual, feita por um laboratório credenciado e paga pela empresa, obrigatória para escopo restrito.
- **Uso Limitado (Limited Use):** a regra do Google de usar os dados só para a função que o usuário vê, sem vender e sem usar para anúncios.
- **App não verificado:** o aviso que o Google mostra antes da tela de consentimento quando o app pede escopo sensível ou restrito sem verificação.
- **Google Search Console:** ferramenta gratuita do Google onde você prova que o domínio é seu.
- **Google Picker:** a janela do Google em que a pessoa escolhe um arquivo do Drive, para o app ver só aquele arquivo.
- **Nível de acesso da Google Ads API:** quanto o projeto pode usar a API de anúncios (Test, Explorer, Basic, Standard). Desde setembro de 2026 fica no projeto, não mais no developer token.
- **Cota (QPM):** quantas chamadas por minuto a API deixa o seu projeto fazer. Zero quer dizer que ainda não foi liberado.
