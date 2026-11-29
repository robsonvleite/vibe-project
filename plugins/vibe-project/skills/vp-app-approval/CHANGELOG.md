# Changelog . vp-app-approval

Formato SemVer. PATCH para correções, MINOR para recursos compatíveis, MAJOR para mudanças que quebram compatibilidade.

## 1.0.0 . 2026-11-29

Primeira versão no Vibe Project (baseada no fluxo 2.0.0 da skill de origem), com marca neutra e licença MIT.

## 2.0.0 . 2026-10-30 (origem)

Mudança que quebra compatibilidade: o fluxo de 10 fases com uma confirmação por fase vira 6 etapas com execução autônoma. A skill passa a coletar tudo de uma vez, configurar os painéis sozinha no Claude in Chrome e chamar o usuário só para o que é dele. Conteúdo conferido nas páginas oficiais da Meta e do Google em 30/10/2026.

### Alterado

- **Fluxo:** 6 etapas (Briefing único, Plano de acessos, Rodada 1 no navegador, Entregáveis, Rodada 2 e portão, Envio e resultado) no lugar das 10 fases por módulo. As 2 regras do jogo viram 3: um briefing, um OK no plano e execução autônoma.
- **Paradas:** a execução só fala com o usuário em pontos definidos (login, arquivos, credenciais de teste, vídeos, OK do envio e bloqueio real). O resto é decidido por padrões documentados e registrado na Ficha.
- **Declarações e termos:** a skill marca as caixas de concordância, certificações e termos só com autorização explícita no briefing (bloco J) e só quando for verdade. Sem autorização, deixa a tela pronta para o dono.
- **Senha da conta de teste:** pedida só na Etapa 5, digitada uma única vez no campo do analista, confirmada sem repetir no chat e nunca gravada em arquivo.
- **Descrições da Meta:** uma descrição única por permissão, como pede a Meta, no lugar de um bloco padrão repetido em todos os cards.
- **Vídeos:** um vídeo por permissão na Meta (regra do WhatsApp contra misturar usos) e um vídeo com um trecho por escopo no Google.
- **Prazos:** atualizados pelas páginas oficiais (análise da Meta normalmente em menos de uma semana; verificação de escopo sensível do Google em cerca de 10 dias úteis; restrito em algumas semanas).

### Adicionado

- `references/briefing-unico.md`: checklist único, conferência das respostas, triagem (precisa mesmo de análise?), padrões automáticos, o que a skill entrega quando falta algo e a estrutura da Ficha.
- `references/manual-meta.md` e `references/manual-google.md`: manuais completos, com cada tela e campo, regras, prazos e as páginas oficiais para conferir na hora.
- `references/permissoes-meta.md`: catálogo de permissões e recursos em português simples, com pacotes por função, dependências oficiais, o que o analista quer ver e modelo de descrição em inglês.
- `references/escopos-google.md`: catálogo de escopos com classificação, alternativas mais estreitas, aviso de CASA e modelo de justificativa em inglês.
- `references/execucao-chrome.md`: regras do Claude in Chrome (uma busca de ferramentas, aba nova, permissão por site, nada de alerta do navegador, parar depois de 2 ou 3 falhas) e o passo a passo tela por tela das duas plataformas, nas Rodadas 1 e 2.
- `references/roteiros-de-video.md`: regras de gravação para quem não é técnico e o modelo de roteiro por permissão e por escopo.
- `references/prompt-claude-code.md`: o prompt pronto para o Claude Code montar as telas de demonstração, com o contrato de rotas que a skill já cadastra nos painéis.
- `references/paginas-legais.md`: política de privacidade bilíngue (com Uso Limitado), termos, instruções de exclusão de dados, página inicial, política de pedidos de autoridades e onde publicar cada uma.
- `references/glossario.md`: termos técnicos explicados em uma frase.
- Triagem que evita envio desnecessário (apps só da própria equipe, público Interno no Google, só login com Google).
- Verificação do domínio no Search Console com registro TXT, feita pela skill quando autorizada.
- Mudanças recentes das plataformas: fim da Access Verification da Meta (9/10/2026), níveis da Google Ads API no projeto do Cloud (developer token encerrado em 9/9/2026), fluxo Verify branding e Publish branding do Google.

### Removido

- `references/modulo-meta.md`, `references/modulo-google.md`, `references/entregaveis.md` e `references/execucao-navegador.md`: o conteúdo foi revisado e redistribuído nos arquivos novos.

## 1.0.0 . 2026-10-28

Primeira versão: Módulo Meta e Módulo Google em 10 fases cada, uma confirmação por fase, portão de envio (P1 a P7), biblioteca de recusas, execução no navegador e três arquivos entregues por módulo (prompt do dev, roteiro dos vídeos e checklist).
