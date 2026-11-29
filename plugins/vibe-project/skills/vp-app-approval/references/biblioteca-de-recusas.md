# Biblioteca de recusas . vp-app-approval

Quando chega uma recusa, a skill não adivinha: lê o motivo inteiro, acha a linha aqui, explica em português e corrige só o apontado. As mensagens aparecem em inglês no painel (às vezes traduzidas); procure pelo sentido, não pela frase exata.

## Como tratar uma recusa

1. **Leia o feedback inteiro, na tela.** Meta: App Review > Requests > envio > o link de feedback (abre em aba nova; leia as abas depois do clique). Google: o e-mail da equipe de verificação (Trust and Safety) e a Verification Center.
2. **Ache a linha** nas tabelas abaixo.
3. **Explique ao usuário em até 3 frases:** o que a plataforma disse, a causa real e a correção.
4. **Corrija só o apontado.** O que foi aprovado não se mexe.
5. **Reenvio:** Meta, "Request again" cria rascunho com o texto antigo (apague e reescreva tudo, procure senha e links velhos). Google, responda o mesmo e-mail quando pedirem e envie de novo depois de editar.
6. **Rode o portão de envio** antes de reenviar, e peça o OK.

## Meta

| Recusa (o que aparece) | Causa real mais comum | Correção | Portão |
|---|---|---|---|
| App inacessível, "unable to load the app", "we couldn't access your app" (envio inteiro recusado) | URL errada, sistema fora do ar, bloqueio por país, login que exige convite, app ainda em construção | Sistema no ar, URL copiada da barra de endereço, sem restrição de país, conta de teste pronta | C1, C3, M14 |
| Faltou informação para concluir a análise, "provide instructions for accessing the app" (citam o item 7.a dos Termos da Plataforma) | Instruções incompletas, sem caminho de cada função, sem credenciais | Instruções pelo modelo de `manual-meta.md` (12.5), com login e passo a passo por permissão | C5, M7 |
| Credenciais inválidas ou insuficientes, "restrito por exigência de cadastro" | Senha errada no texto, senha diferente em dois campos, conta pedindo cadastro, código por e-mail, 2FA ou plano pago, conta sem ativos conectados | Senha num campo só, conferida depois de digitada; conta que entra direto e já vê os ativos | C1, C2, C4, C6 |
| Facebook Login não encontrado ou quebrado (envio inteiro recusado) | Caminho do botão errado, botão atrás de plano pago, botão de outro app, login dando erro | Caminho do relatório do dev, botão visível para a conta do analista, teste do login na janela anônima | M5, M7 |
| Screencast faltando ou desalinhado com o uso descrito | Vídeo sem login completo, sem a janela de autorização, sem o uso ou sem o resultado na Meta, ou mostrando outra função | Regravar pelo roteiro (`roteiros-de-video.md`): login, autorização, uso e resultado | M9 |
| Permissão não necessária, uso não demonstrado, pedida para depois | Permissão sem tela, sem chamada recente ou pedida "para o futuro" | Tire do envio ou construa a função, faça a chamada e mostre no vídeo | M3, M4, C10 |
| Descrição genérica ou repetida | Mesmo texto em vários cards, ou texto que não diz onde e como a função é usada | Descrição única por permissão, com tela e passo de teste (`permissoes-meta.md`) | M8 |
| Conta falsa (envio inteiro recusado) | Perfil criado só para o teste, com dados inventados | Conta real com função no app; a conta do analista é do sistema, não do Facebook | C10 |
| Empresa não verificada, acesso avançado indisponível | Verificação não feita, recusada ou com dados diferentes dos documentos | Concluir a verificação com razão social, endereço e telefone iguais aos documentos | M2 |
| Human Agent recusado | Sem conversa real entre 24 horas e 7 dias, envio automático, mensagem promocional, conta que não consegue enviar | Caso real, envio manual com a etiqueta HUMAN_AGENT, bloqueio acima de 7 dias, vídeo mostrando a data | M9, C2 |
| Botão de envio não libera com o Access Tier | Menos de 500 chamadas à Marketing API em 15 dias, ou erro acima de 15% | Tire o Access Tier (e o leads_retrieval) deste envio e peça quando o contador encher | M13 |
| Card de uso permitido pendente sem motivo aparente | Caixa "I agree" desmarcada ou vídeo que não salvou | Reabrir o card, marcar, subir de novo, salvar e conferir | M9, M10, C8 |
| Uso não permitido, violação de política (vigilância, raspagem, venda de dados, mensagem sem consentimento) | Função que a política proíbe | Mudar ou remover a função. Não reenvie igual | C10 |
| Privacidade ou exclusão de dados inválida | Link que não abre, página genérica sem o nome do app, sem instruções de exclusão | Publicar as páginas de `paginas-legais.md` e conferir sem login | C7, M1 |
| Nome ou ícone com marca da Meta | "Insta", "Face", "FB", "Zap" no nome, ou logo da Meta no ícone | Trocar nome e ícone (`manual-meta.md`, seção 19) | M1 |
| WhatsApp: vídeo inválido | Print no lugar de gravação, um vídeo para as duas permissões, mensagem não aparece no WhatsApp | Dois vídeos: envio de mensagem chegando no WhatsApp; criação de modelo | M9 |
| Janela de login com o nome de outro app | O sistema usa o app de outra empresa | Um app por sistema (regra 9) | M7 |

## Google

| Recusa (o que aparece) | Causa real mais comum | Correção | Portão |
|---|---|---|---|
| Página inicial inválida | Só tela de login, fora do domínio verificado, sem link de privacidade, página de loja de apps ou do Facebook | Página pública que explica o produto, no domínio verificado, com links (`paginas-legais.md`, seção 6) | G3 |
| Política de privacidade inválida | Outro domínio, link diferente do da tela de consentimento, sem falar dos dados do Google, sem Uso Limitado | Mesmo domínio, mesmo link, seções da Meta e do Google, declaração de Uso Limitado | G4 |
| Domínio não verificado ou não autorizado | Domínio fora do Search Console, verificado por conta que não é Proprietária ou Editora, domínio da URI de retorno fora da lista | Verificar no Search Console com a conta certa; cadastrar todos os domínios em Authorized domains | G2, G8 |
| Nome ou logo do app | Nome que lembra o Google ou outra marca, nome diferente do site, logo com marca do Google | Nome próprio e igual em todo lugar; logo próprio 120x120 | G1 |
| Escopos excessivos, existe escopo mais estreito | Escopo largo para pouca função (ex.: gmail.modify só para enviar) | Trocar pelo mais estreito (`escopos-google.md`, seção 3) ou tirar | G5, G6 |
| Justificativa insuficiente | Texto genérico, sem função, sem tela ou sem o motivo de o estreito não servir | Reescrever pelo modelo do escopo | G6 |
| Vídeo: link inacessível | Vídeo privado ou removido | Tornar Não listado e responder o e-mail com o link | G7 |
| Vídeo: outro app ou outra marca | Vídeo de outro ambiente, nome diferente na tela | Gravar o app enviado, com o mesmo nome e marca | G7 |
| Vídeo: sem a tela de consentimento | Pulou a autorização, ou mostrou só parte | Mostrar a tela inteira, em inglês, com o client_id na barra de endereço | G7 |
| Vídeo: função não demonstrada | Não mostrou o uso de cada escopo ou o resultado | Um trecho por escopo, com o resultado no produto do Google | G7 |
| Escopos divergentes | Data Access, tela de consentimento, vídeo e código pedem coisas diferentes | Igualar os quatro | G5 |
| Aviso de app não verificado continua | O código pede escopo não cadastrado em Data Access, ou escopo ainda não verificado | Igualar código e Data Access; esperar a verificação | G5 |
| Pedido parado | Editou e não reenviou, não respondeu o e-mail da equipe, contato que ninguém lê, marca verificada e não publicada em 7 dias | Reenviar, responder o e-mail, atualizar contatos, refazer Verify branding e publicar | G1, G11 |
| Uso proibido | Dados do Google para anúncios, crédito, venda, ou treino de IA sem permissão | Remover o uso ou o escopo | G10 |
| CASA com achados | Vulnerabilidade alta ou média aberta | O dev corrige e o laboratório revalida | G9 |
| Marca: "Need to fix issues" | Problema apontado em "View issues" | Corrigir o item e rodar Verify branding de novo, ou pedir revisão manual | G1 |
| Google Ads: `CLOUD_PROJECT_NOT_APPROVED_FOR_PRODUCTION` | Projeto no nível Test chamando conta real | Pedir o Explorer na Google Ads API Overview | G12 |
| Google Ads: Basic negado | Marca do projeto não verificada | Verificar e publicar a marca, depois pedir de novo | G12 |
| Google Ads: Standard negado | Ferramenta sem a funcionalidade mínima para o uso declarado, descrição que não bate, sem acesso de demonstração | Ajustar a ferramenta e a descrição; dar acesso de demonstração | G12 |
| Business Profile: cota em 0 | Perfil com menos de 60 dias, sem site, ou e-mail que não administra o perfil | Cumprir os requisitos e reenviar o formulário | G13 |
| Business Profile: "Error 403: access_denied" | Cota não liberada ou app ainda em Testing | Conferir 300 QPM e publicar o app; persistindo, fórum de desenvolvedores com o Project Number | G13 |
| Usuário de teste perde o acesso toda semana | Em Testing, a autorização do usuário de teste expira em 7 dias | Normal em teste; some quando o app vai para produção | G11 |
| Limite de 100 usuários atingido | App não verificado mostrando o aviso; o contador não zera | Concluir a verificação | G11 |

## Casos reais (anonimizados)

- **App de atendimento, recusa por credenciais (Meta, 2026):** o envio tinha uma senha antiga em dois campos (instruções e credenciais opcionais), e a conta real usava outra senha. O analista não entrou e registrou como "exigência de cadastro". Correção: rascunho novo, texto substituído por inteiro, senha num campo só, o campo opcional apontando para as instruções e a linha da senha conferida depois de digitada. Virou os itens C4 e C6 do portão.
- **App de relatórios, Access Tier travando o envio (Meta, 2026):** o card exigia 500 chamadas e o app tinha 484. O botão de envio não liberava. Correção: Access Tier fora do envio, o resto enviado sozinho e o Tier no envio seguinte. Virou o item M13.
- **Dois produtos, um app só (Meta, 2026):** a ideia de aprovar o sistema de uma marca usando o app de outra foi descartada antes do envio, porque a janela de login mostraria o nome do outro app. Correção: telas e app próprios para cada sistema. Virou a regra 9.

Toda recusa nova vira linha nesta biblioteca na versão seguinte da skill, com a causa real e a correção que funcionou, sem nome de empresa ou de pessoa.
