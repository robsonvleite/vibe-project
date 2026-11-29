# Portão de envio . vp-app-approval

Pré-checagem que trava o envio. Rode item por item, na tela, logo antes de pedir o OK do envio (Etapa 5). Se um item falhar, o envio não acontece: vira pendência, com o dono da correção. Só com tudo ✔ a skill pergunta "Posso enviar?".

Cada item diz como conferir. Conferir é ler na tela ou abrir o link, nunca supor.

## Parte comum (as duas plataformas)

- **C1. Conta de teste testada pelo humano.** O dono abriu uma janela anônima, entrou com o e-mail e a senha da conta de teste e caiu direto no painel, sem cadastro, código por e-mail, 2FA, captcha, onboarding ou pagamento. Sem o "entrei direto" dele, o portão para. (A skill não digita a senha de teste em lugar nenhum além do campo do analista.)
- **C2. A conta faz tudo.** Na mesma janela, o dono viu os ativos conectados e executou cada função do plano (inclusive enviar no Human Agent, se houver).
- **C3. URL de login exata.** Copiada da barra de endereço da tela de login, abrindo agora.
- **C4. Senha uma vez só.** A senha aparece num único campo de todo o envio, confere com a que o dono passou (comparação feita pela skill, sem repetir no chat), sem espaço antes ou depois e sem quebra de linha.
- **C5. Nenhum marcador sobrando.** Nenhum [PASSWORD] sem senha, {APP}, [PATH], chave ou colchete em nenhum campo.
- **C6. Nada antigo.** Nenhuma senha antiga, URL antiga ou nome de outro app (reenvio herda o texto velho).
- **C7. Páginas públicas.** Página inicial, privacidade, termos e exclusão de dados abrindo sem login, com HTTPS, citando o app, no domínio da empresa.
- **C8. Persistência.** Recarregue cada tela do envio e leia de novo. O texto salvo é o novo.
- **C9. Nada sensível.** Nenhum token, segredo ou credencial pessoal da Meta ou do Google em descrição, instrução, justificativa ou vídeo.
- **C10. Verdade.** Toda função descrita existe no sistema hoje e aparece no vídeo.

## Parte Meta

- **M1. Configurações básicas completas.** Ícone 1024x1024 salvo, nome de exibição sem marca da Meta, e-mail de contato, privacidade, termos, exclusão de dados, categoria, finalidade e plataforma Website salvos. Nenhum aviso de "não qualificado" no painel.
- **M2. Empresa verificada.** Status "verificada" no portfólio ligado ao app.
- **M3. Permissões certas.** O rascunho tem exatamente as permissões e recursos do plano, com as dependências. Nada a mais.
- **M4. Chamadas registradas.** Cada permissão do envio tem chamada de API com sucesso nos últimos 30 dias (página Testing).
- **M5. Login configurado** (modo com login). Configuração do Facebook Login for Business com as permissões e os ativos do plano; URIs de redirecionamento, domínio do SDK, desautorização e exclusão de dados salvos.
- **M6. Modo coerente.** "Is Facebook Login integrated" bate com o modo de conexão, com todas as descrições e com as instruções. No modo System User, nenhum botão de login do Facebook no sistema.
- **M7. Um app, um sistema.** A janela de login mostra o nome deste app, e o caminho do botão nas instruções é o do relatório do dev.
- **M8. Descrições únicas.** Cada card com descrição própria, em inglês, específica, com tela e passo de teste. Nenhum texto repetido entre cards.
- **M9. Vídeos salvos.** Cada card que pede vídeo tem o vídeo salvo, mostrando login, autorização, uso e resultado (`roteiros-de-video.md`). WhatsApp: um vídeo por permissão.
- **M10. Declarações marcadas.** Caixas de uso permitido marcadas (pela skill com J1, ou pelo dono).
- **M11. Tratamento de dados concluído** e coerente com o briefing (provedores, países, controlador, pedidos de autoridades, políticas adotadas).
- **M12. Renovação e Data Use Checkup** concluídos, se a tela pedir.
- **M13. Contadores.** Marketing API Access Tier com 500 chamadas em 15 dias e erro abaixo de 15%, ou fora deste envio (com leads_retrieval junto, se for o caso).
- **M14. Sem restrição de país ou idade** que impeça o analista de entrar.
- **M15. Etapas verdes.** Todas as partes do rascunho completas e o botão de envio habilitado.

## Parte Google

- **G1. Marca pronta.** Nome sem marca do Google e igual ao do site, logo 120x120 até 1 MB, e-mail de suporte, página inicial, privacidade e termos certos, domínios autorizados cadastrados, contatos do desenvolvedor atuais.
- **G2. Domínio verificado** no Search Console pela conta Proprietária ou Editora do projeto (registro TXT ainda no DNS).
- **G3. Página inicial válida.** Pública, explica o produto, não é só login, tem link para a privacidade, está no domínio verificado.
- **G4. Privacidade válida.** No mesmo domínio da página inicial, mesmo link na página inicial e na tela de consentimento, explica acesso, uso, guarda e compartilhamento dos dados do Google, com a declaração de Uso Limitado.
- **G5. Escopos iguais nos quatro lugares.** Data Access = tela de consentimento = vídeo = código (relatório do dev). Nenhum escopo a mais.
- **G6. Justificativas.** Uma por escopo sensível ou restrito, com a função visível, o caminho da tela, a ação do usuário e o motivo de o escopo mais estreito não servir.
- **G7. Vídeo.** Não listado no YouTube e abrindo numa janela anônima; tela de consentimento inteira em inglês; client_id visível na barra de endereço; nome do app certo; uso de cada escopo com resultado; todos os clientes OAuth do projeto.
- **G8. Clientes OAuth.** Só clientes de produção no projeto; URIs de redirecionamento nos domínios autorizados; nada de localhost no cliente de produção.
- **G9. Restrito com CASA assumido.** Se houver escopo restrito, o dono sabe do custo e do prazo e aceitou (registro na Ficha), ou o escopo foi trocado.
- **G10. Uso Limitado e IA.** Nenhum uso para anúncios; uso para IA só com consentimento mostrado no vídeo e permitido pela política.
- **G11. Público e publicação.** Público Externo e app pronto para sair de Testing (a publicação entra no lote final, com OK).
- **G12. Google Ads** (se houver). Marca verificada antes do pedido Basic; descrição verdadeira da ferramenta; acesso de demonstração pronto para o Standard.
- **G13. Business Profile** (se houver). Perfil verificado há mais de 60 dias, com site; e-mail do pedido é proprietário ou administrador do perfil.

## Como mostrar

```
Portão de envio . {APP} . {Meta ou Google}

C1  Conta de teste testada .......... ✔
C4  Senha uma vez só ................ ✔
C7  Páginas públicas ................ ✔
M4  Chamadas registradas ............ ✘ instagram_content_publish sem chamada nos últimos 30 dias
M9  Vídeos salvos ................... ✘ falta o vídeo de pages_manage_engagement
M13 Access Tier ..................... fora deste envio (484 de 500 chamadas)
...

Resultado: 2 pendências. O envio fica para depois delas.
```

Para cada ✘: o item em uma frase, de quem é a correção (skill, dono ou dev) e o próximo passo. Corrigido, rode o portão de novo (só os itens que mudaram e os da parte comum).
