---
name: vp-execute
version: 1.1.0
description: "Modo execução para o Claude Code. Você diz o objetivo e a IA entrega pronto, testado e revisado, sem parar a cada passo. Entende a tarefa com um brainstorm curto (no máximo 3 perguntas, todas no começo), escreve o plano no plan.md da raiz, executa com subagentes quando as tarefas são independentes, passa 5 revisões no fim (pedido, bugs, segurança, simplificação e tela), testa uma rodada e termina com um relatório curtíssimo do que fez e do que depende de você. USE ESTA SKILL quando a pessoa digitar /vp-execute (com ou sem texto depois), pedir \"execution mode\", \"just ship it\", \"finish what's pending\", \"modo execução\", \"executa tudo\", \"entrega pronto\" ou quiser ir do objetivo até a entrega testada. Funciona sozinha; usa Superpowers, agent-browser e vp-design-fix quando estiverem instalados."
---

# vp-execute

Modo execução, valendo até o fim do trabalho. O que a pessoa escreveu depois de `/vp-execute` é o foco.
Sem texto, o foco são as pendências do `plan.md` da raiz do projeto.

Princípio: **qualidade máxima com o mínimo de gasto.** Cada etapa existe para evitar retrabalho, nunca para
gerar texto. Ler pouco e certo, decidir rápido, verificar em lote.

## Comandos

| Comando | O que faz |
|---|---|
| `/vp-execute <objetivo>` | Ver abaixo. Sem texto depois, a skill pergunta. |

Um comando só, igual nos dois idiomas. A skill entende pedidos em inglês e em português e responde no idioma de quem pediu.

## Antes de tudo: o que está instalado

Esta skill funciona sozinha. Quando uma skill de apoio estiver instalada, use-a no passo indicado; quando
não estiver, siga o roteiro escrito aqui mesmo, que cobre o essencial.

| Passo | Use, se tiver | Sem ela |
|---|---|---|
| Entender | `brainstorming` (Superpowers) | Seção 1 |
| Planejar | `writing-plans` (Superpowers) | Seção 2 |
| Executar | `subagent-driven-development` e `dispatching-parallel-agents` (Superpowers) | Seção 3 |
| Revisar | `/code-review`, `/simplify`, `/security-review` (Claude Code) e `vp-design-fix` | Seção 4 |
| Testar tela | `agent-browser` ou Playwright | Seção 5 |

Nenhuma skill de apoio muda as travas desta: plano só no `plan.md`, perguntas só no começo, nada destrutivo
ou externo sem o ok da pessoa.

## 1. Entender (brainstorm enxuto)

- Responda você mesmo as perguntas do brainstorm, com o `plan.md`, o `CLAUDE.md` ou `AGENTS.md`, o histórico
  do git e o código (`grep` antes de abrir arquivo inteiro).
- Pergunte à pessoa **no máximo 3 coisas, todas juntas, só no começo**, e só se a resposta muda o que vai ser
  feito. Depois disso, nenhuma pergunta até o fim.
- Feche em 5 linhas: objetivo, critério de pronto (um comando ou uma tela conferida), restrições, fora do
  escopo e riscos.

## 2. Planejar (no plan.md)

- O plano vai **no `plan.md` da raiz** do projeto, nunca em outra pasta (se uma skill de apoio sugerir outro
  caminho, como `docs/superpowers/`, ignore e use o `plan.md`). Crie o arquivo se não existir.
- No topo, um bloco **Retomada** de 4 linhas, atualizado ao parar: feito e conferido, prova (commit, teste,
  print), travado e por quê, próximo passo.
- Cada tarefa diz os arquivos que toca, do que depende e como se verifica. Tarefa pequena, sem passo vago.
- O `plan.md` guarda só o que falta: o que terminou sai (o git guarda a história).

## 3. Executar

- Tarefas que não dividem arquivo podem rodar em paralelo, com subagentes. Na dúvida, em série.
- Cada subagente recebe só o que precisa: a tarefa, os arquivos, o critério de pronto e as armadilhas.
  Trabalho mecânico (renomear, traduzir, formatar) vai num modelo menor.
- Subagente não faz commit. Quem orquestra integra o resultado e apaga worktree de subagente no mesmo bloco.
- Mais de 3 subagentes ao mesmo tempo: uma linha de aviso antes, com o motivo e a opção mais barata.
- Sem subagentes disponíveis, execute você mesmo, tarefa por tarefa, na ordem do plano.

## 4. Revisar (5 revisões, no fim, de uma vez)

Rode as 5 sobre o diff inteiro, cada uma uma vez só, e junte os achados numa lista:

1. **Pedido:** o que foi feito bate com o objetivo e o critério de pronto? Nada a mais, nada a menos.
2. **Bugs:** `/code-review`. Sem ele, releia o diff procurando erro de lógica, caso vazio, nulo, limite,
   corrida e erro engolido.
3. **Segurança:** `/security-review` quando tocar login, banco, webhook ou pagamento. Sem ele, confira:
   segredo fora do código e do git, permissão checada no servidor, filtro por conta ou cliente em toda
   consulta, entrada do usuário validada.
4. **Simplificação:** `/simplify`. Sem ele, procure código repetido, abstração sem uso e arquivo grande demais.
5. **Tela:** `vp-design-fix` quando houver frontend. Sem ela, confira em 1440 e 390 de largura: nada
   cortado, nada vazando para o lado, texto legível, estados de vazio, erro e carregando.

Corrija tudo de uma vez e confira uma vez só. Sem loop de revisão.

## 5. Testar e entregar

- Build, typecheck e testes do projeto, uma rodada no fim.
- Frontend: abra a tela mexida no navegador de teste (`agent-browser` ou Playwright), em 1440 e 390 de
  largura, escutando erros de JavaScript. Uma rodada de prints.
- Commit só dos arquivos que você mexeu, por caminho explícito. Commit, push, deploy, envio em massa e
  apagar dados **só com o ok da pessoa**. Sem ok, vira passo final dela no relatório.
- Atualize o `plan.md` no mesmo turno.

Relatório final, curtíssimo:
- o que foi feito (uma linha por item);
- o que as 5 revisões acharam e foi corrigido;
- checklist do que depende da pessoa.

---

Parte do [Vibe Project](https://github.com/robsonvleite/vibe-project), by [@robsonvleite](https://instagram.com/robsonvleite). Licença MIT.
