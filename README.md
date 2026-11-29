<p align="center">
  <img src="docs/assets/cover.jpg" alt="Bancada isométrica em tons de grafite e âmbar: um terminal, módulos que se encaixam e um produto pronto no fim da linha." width="1600" />
</p>

# Vibe Project

**Você diz o objetivo. A IA entrega pronto, revisado e testado.**

Um marketplace de skills para o Claude, feito para quem constrói com IA. Digite `/vp-` e todas aparecem:
cada skill é um modo de trabalho completo, com as etapas na ordem certa e as travas que evitam retrabalho.

<p align="center">
  <a href="#00--instalar"><strong>INSTALAR →</strong></a>
  &nbsp; · &nbsp;
  <a href="#01--vp-execute">VP-EXECUTE</a>
  &nbsp; · &nbsp;
  <a href="#02--vp-design-fix">VP-DESIGN-FIX</a>
  &nbsp; · &nbsp;
  <a href="#03--perguntas-frequentes">PERGUNTAS</a>
</p>

<p align="center">
  <strong>Claude Code</strong> + <strong>claude.ai</strong> · <a href="LICENSE"><strong>MIT</strong></a> · grátis
</p>

---

## O que tem aqui

| Skill | Você digita | O que ela faz |
|---|---|---|
| **vp-execute** | `/vp-execute` + o objetivo | Vai do objetivo até a entrega testada: brainstorm curto, plano no `plan.md`, execução com subagentes, 5 revisões e relatório final |
| **vp-design-fix** | `/vp-design-fix` + a tela | Revisa e corrige o design do que mudou, testa com dados extremos e entrega prints em 1440, 390 e 360 para você aprovar |

Novas skills chegam aqui com o tempo. Para recebê-las, rode os dois comandos de [Atualizar](#atualizar).

---

## 00 / Instalar

### No Claude Code (terminal ou editor)

Dentro de uma conversa do Claude Code:

```text
/plugin marketplace add robsonvleite/vibe-project
/plugin install vibe-project@vibe-project
```

Ou pelo terminal:

```bash
claude plugin marketplace add robsonvleite/vibe-project
claude plugin install vibe-project@vibe-project
```

A instalação vale para todos os seus projetos. Para instalar só no projeto aberto, acrescente
`--scope project`. Depois de instalar, digite `/vp-` e as skills aparecem na lista (o nome completo é
`/vibe-project:vp-execute`, que também funciona).

### Ou peça para a própria IA instalar

Cole numa conversa do Claude Code:

```text
Instale o marketplace Vibe Project no meu escopo de usuário:
rode "claude plugin marketplace add robsonvleite/vibe-project"
e depois "claude plugin install vibe-project@vibe-project".
Quando terminar, me mostre como chamar cada skill vp-.
```

### No claude.ai (navegador e app)

1. Baixe os ZIPs na página de [Releases](https://github.com/robsonvleite/vibe-project/releases/latest):
   `vp-execute-1.0.0.zip` e `vp-design-fix-1.0.0.zip`.
2. Abra **Configurações > Skills** e envie o ZIP.
3. Repita com o outro ZIP. Pronto: elas aparecem quando você digita `/vp-`.

As duas rendem mais no Claude Code, onde a IA lê o seu projeto, roda comandos e abre o navegador de teste.

### Atualizar

```bash
claude plugin marketplace update vibe-project
claude plugin update vibe-project@vibe-project
```

O primeiro baixa a lista nova do marketplace e o segundo instala a versão nova do plugin. Depois, reinicie o
Claude Code. Para receber as versões novas sozinho, ligue a atualização automática em `/plugin` > Marketplaces.

No claude.ai, a skill não se atualiza sozinha: baixe o ZIP novo em Releases e envie de novo em
**Configurações > Skills**.

### Turbinar (opcional)

As skills funcionam sozinhas: cada uma traz o roteiro completo dentro dela. Quando estas ferramentas
públicas estão instaladas, elas usam cada uma no passo certo:

| Ferramenta | Para quê | Como instalar |
|---|---|---|
| [Superpowers](https://github.com/obra/superpowers) | Brainstorm, plano e execução com subagentes | `/plugin install superpowers@claude-plugins-official` |
| [agent-browser](https://github.com/vercel-labs/agent-browser) | Navegador de teste para conferir as telas | `npm install -g agent-browser` e `npx skills add vercel-labs/agent-browser` |
| [Impeccable](https://github.com/pbakaus/impeccable) | Revisão principal de design | `/plugin marketplace add pbakaus/impeccable` e instalar em `/plugin` |
| [Skills do Emil Kowalski](https://github.com/emilkowalski/skills) | `break-ui` (dados extremos) e as de animação | `npx skills add emilkowalski/skills` |
| [Agent Skills da Vercel](https://github.com/vercel-labs/agent-skills) | `web-design-guidelines` (acessibilidade) | `npx skills add vercel-labs/agent-skills` |

`/code-review`, `/simplify` e `/security-review` já vêm no Claude Code.

---

## 01 / vp-execute

<p align="center">
  <img src="docs/assets/vp-execute.jpg" alt="Cinco estações em linha: ideia, plano, execução em paralelo, revisão e entrega selada." width="1600" loading="lazy" />
</p>

**Modo execução: do objetivo à entrega testada, sem parar a cada passo.**

Para quando você sabe o que quer e não quer ficar respondendo a IA a cada cinco minutos. Ela pergunta
tudo de uma vez no começo, planeja, executa, revisa e só volta com o trabalho pronto.

### Como usar, passo a passo

1. **Abra o Claude Code na pasta do projeto.**
2. **Digite o objetivo depois do comando:**
   ```text
   /vp-execute criar a tela de cadastro de clientes com busca e paginação
   ```
   Sem texto depois, ela pega as pendências do `plan.md` da raiz.
3. **Responda as perguntas do começo.** No máximo 3, todas juntas, e só se a resposta muda o que vai ser
   feito. Depois disso ela não pergunta mais nada.
4. **Acompanhe o `plan.md`.** O plano fica na raiz do projeto, com um bloco **Retomada** no topo: o que
   está feito, a prova, o que travou e o próximo passo. Se a sessão cair, um chat novo continua dali.
5. **Receba o relatório.** O que foi feito, o que as revisões acharam e corrigiram, e o checklist do que
   depende de você.
6. **Dê o ok para subir.** Commit, push, deploy e apagar dados só acontecem com a sua autorização.

### O que acontece por dentro

| Etapa | O que ela faz |
|---|---|
| **Entender** | Brainstorm respondido com o próprio projeto (`plan.md`, `CLAUDE.md`, git, código) e fechado em 5 linhas: objetivo, critério de pronto, restrições, fora do escopo e riscos |
| **Planejar** | Plano no `plan.md`, com tarefas pequenas, cada uma com arquivos, dependência e como se verifica |
| **Executar** | Subagentes em paralelo quando as tarefas não mexem nos mesmos arquivos; tarefa simples roda num modelo mais barato, para gastar menos |
| **Revisar** | 5 revisões no fim, uma vez cada: pedido, bugs, segurança, simplificação e tela |
| **Testar** | Build, typecheck e testes numa rodada; telas conferidas no navegador em 1440 e 390 |

### Exemplos de pedido

```text
/vp-execute
/vp-execute adicionar login com Google e proteger as rotas do painel
/vp-execute corrigir os 3 bugs anotados no plan.md e subir quando eu aprovar
```

---

## 02 / vp-design-fix

<p align="center">
  <img src="docs/assets/vp-design-fix.jpg" alt="Desktop e dois celulares com uma grade de alinhamento âmbar encaixando os blocos da interface." width="1600" loading="lazy" />
</p>

**Revisão de design que corrige, não só aponta.**

Para quando a tela funciona, mas não está no nível da marca: espaçamento torto, texto quebrando feio,
celular cortando, card com faixa vazia. Ela acha, corrige tudo de uma vez e te mostra os prints.

### Como usar, passo a passo

1. **Abra o Claude Code na pasta do projeto,** com o app rodando local (ou deixe que ela suba).
2. **Digite o alvo depois do comando:**
   ```text
   /vp-design-fix /dashboard/clientes
   ```
   Sem alvo, ela olha o `git diff` e revisa as telas que mudaram.
3. **Ela carrega a sua marca.** Procura uma skill de marca, o `DESIGN.md`, o `design-system.html` ou os
   tokens do projeto, e acha uma tela já aprovada para servir de padrão.
4. **Ela revisa em 4 frentes:** hierarquia e espaçamento, dados extremos (nome enorme, lista vazia, emoji),
   acessibilidade e movimento.
5. **Ela corrige e confere.** Prints em 1440x1000, 390x844 e 360x640, medindo no navegador que nada vaza
   para o lado e nenhuma palavra fica sozinha na última linha.
6. **Você aprova os prints.** Ela nunca faz commit nem push sozinha.

### O que ela confere

| Frente | Exemplos |
|---|---|
| **Revisão principal** | Hierarquia, escala de espaçamento, largura única, alinhamento, contraste, tipografia, estados |
| **Dados extremos** | Nome longo, e-mail sem quebra, campo faltando, número enorme, lista com 500 itens, outro idioma |
| **Acessibilidade** | Foco visível, rótulo em todo campo, alvo de toque de 44px, HTML semântico |
| **Movimento** | Só quando ajuda a entender, de 150 a 300 ms, respeitando `prefers-reduced-motion` |

### Exemplos de pedido

```text
/vp-design-fix
/vp-design-fix o modal de nova venda
/vp-design-fix a landing page no celular
```

---

## 03 / Perguntas frequentes

**Preciso instalar as ferramentas da tabela "Turbinar"?**
Não. Cada skill traz o roteiro completo. Com as ferramentas instaladas, a revisão fica mais funda.

**Funciona em qualquer projeto?**
Sim. As skills leem o que o projeto tem (stack, instruções, testes) e se adaptam. O melhor resultado é em
projetos web com git.

**A IA vai subir código sem eu ver?**
Não. Commit, push, deploy, envio em massa e apagar dados sempre esperam o seu ok.

**Onde reporto um problema ou sugiro uma skill?**
Abra uma [issue](https://github.com/robsonvleite/vibe-project/issues).

---

## Licença

[MIT](LICENSE). Use, adapte e compartilhe à vontade.

Criado por **Robson V. Leite** ·
[Instagram](https://instagram.com/robsonvleite) · [YouTube](https://youtube.com/@robsonvleite) ·
[LinkedIn](https://linkedin.com/in/robsonvleite)
