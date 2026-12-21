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
  <a href="#por-onde-começar">POR ONDE COMEÇAR</a>
  &nbsp; · &nbsp;
  <a href="#07--vp-execute">VP-EXECUTE</a>
  &nbsp; · &nbsp;
  <a href="#perguntas-frequentes">PERGUNTAS</a>
</p>

<p align="center">
  <a href="README.en.md"><strong>Read in English</strong></a>
</p>

<p align="center">
  <strong>Claude Code</strong> + <strong>claude.ai</strong> · <a href="LICENSE"><strong>MIT</strong></a> · grátis
</p>

---

## O que tem aqui

| Skill | Você digita | O que ela faz |
|---|---|---|
| **vp-design-system** | `/vp-design-system` | Cria o design system do projeto numa página HTML (cores, fontes, logos, componentes, claro e escuro) ou espelha o visual de um site de referência |
| **vp-brand-engine** | `/vp-brand-engine` | Transforma o ZIP do design system numa skill de marca (`[marca]-brand`) que a IA usa em toda peça. Rode antes a vp-design-system |
| **vp-ail** | `/vp-ail` + o pedido | Frameworks de oferta, preço, leads, copy, retenção e posicionamento, em cards por missão, sem o texto dos livros |
| **vp-traffic** | `/vp-traffic` + o pedido | Tráfego pago na Meta do plano à rodada diária: diagnóstico, rodada com log e teto de verba, revisão semanal até a venda, auditoria do pixel e negócio local |
| **vp-checkup** | `/vp-checkup` | 15 perguntas e um PDF de 9 páginas: quanto valor a agência devolve para cada real que cobra |
| **vp-bootstrap** | `/vp-bootstrap` + a ideia | Começa um projeto Next.js com Supabase, Tailwind e shadcn/ui, com env validado, logger, RLS e os documentos que guiam a IA |
| **vp-execute** | `/vp-execute` + o objetivo | Vai do objetivo até a entrega testada: brainstorm curto, plano no `plan.md`, execução com subagentes, 5 revisões e relatório final |
| **vp-design-fix** | `/vp-design-fix` + a tela | Revisa e corrige o design do que mudou, testa com dados extremos e entrega prints em 1440, 390 e 360 para você aprovar |
| **vp-quality-gates** | `/vp-quality-gates` | Mede a saúde do código e instala portões de lint: limite de 350 linhas por arquivo, nada de `console` solto, tela sem acesso direto ao banco |
| **vp-security-audit** | `/vp-security-audit` | Auditoria de segurança com prova, severidade e correção mínima; checagens para Supabase e uma seção para app de saúde nos EUA (HIPAA) |
| **vp-app-approval** | `/vp-app-approval` | Leva o seu app até a aprovação na Meta e no Google: App Review, verificação OAuth, textos em inglês e roteiro dos vídeos |
| **vp-social-profile** | `/vp-social-profile` | Regras para montar e manter o perfil no Instagram e no Facebook: bio, grade em 3:4 com mock antes de publicar, legenda, destaques e manutenção |
| **vp-usage** | `/vp-usage` | Quanto custam os tokens do Claude Code: por dia, por sessão e por mês, em dólar |
| **vp-call** | `/vp-call` | As reuniões de quem orquestra um time de agentes com os Heads: daily, weekly, monthly e quarterly |

**Comandos em inglês, português também.** O padrão de todo comando é em inglês (`/vp-traffic analyze`). Quando uma skill tem comandos, ela traz o conjunto completo também em português (`/vp-traffic analisar`), sem misturar. E toda skill entende o pedido escrito em português e responde no seu idioma.

Novas skills chegam aqui com o tempo. Para recebê-las, rode os dois comandos de [Atualizar](#atualizar).

---

## Por onde começar

A ordem de uso, do começo da agência até o app no ar:

| # | Etapa | Skill |
|---|---|---|
| 1 | Estratégia da agência | vp-ops-engine · exclusiva para assinantes |
| 2 | Logo da marca | orientação: tenha o logo em PNG com fundo transparente antes de seguir |
| 3 | Visual | [vp-design-system](#01--vp-design-system) |
| 4 | Marca como skill | [vp-brand-engine](#02--vp-brand-engine) |
| 5 | Comercial | vp-sales-engine · exclusiva para assinantes |
| 6 | Estratégia do cliente | vp-business-engine · exclusiva para assinantes |
| 7 | Oferta, copy e retenção | [vp-ail](#03--vp-ail) |
| 8 | Tráfego pago | [vp-traffic](#04--vp-traffic) |
| 9 | Diagnóstico | [vp-checkup](#05--vp-checkup) |

Para quem constrói app: [vp-bootstrap](#06--vp-bootstrap), [vp-execute](#07--vp-execute),
[vp-design-fix](#08--vp-design-fix), [vp-quality-gates](#09--vp-quality-gates),
[vp-security-audit](#10--vp-security-audit), [vp-app-approval](#11--vp-app-approval) e, para gestão, [vp-usage](#12--vp-usage) e [vp-call](#14--vp-call). Para o perfil da marca nas redes: [vp-social-profile](#15--vp-social-profile).

As exclusivas não estão neste repositório: são distribuídas aos assinantes do Arsenal da
[Agência de Valor](https://agenciadevalor.com).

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
   um por skill (`vp-execute-1.0.0.zip`, `vp-design-fix-1.0.0.zip` e os outros).
2. Abra **Configurações > Skills** e envie o ZIP.
3. Repita com os outros ZIPs. Pronto: elas aparecem quando você digita `/vp-`.

Todas rendem mais no Claude Code, onde a IA lê o seu projeto, roda comandos e abre o navegador de teste.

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

## 01 / vp-design-system

<p align="center">
  <img src="docs/assets/vp-design-system.jpg" alt="Uma prancha de design system com amostras de cor, espécimes de fonte, grade de ícones e um componente, metade clara e metade escura." width="1600" loading="lazy" />
</p>

**O visual do projeto num lugar só, que você e a IA consultam antes de desenhar qualquer tela.**

Para quando cada tela sai com uma cor e uma fonte diferente. Ela monta uma página HTML com as cores pelo papel
que cumprem (fundo, texto, ação, alerta), três famílias de fonte com função definida, os logos, os componentes
e os dois temas, com contraste conferido. Ou, se você já tem uma referência, espelha o visual de um site.

### Como usar, passo a passo

1. **Abra o Claude Code na pasta do projeto** e digite `/vp-design-system`.
2. **Escolha o fluxo:** `/vp-design-system create` cria um novo; `/vp-design-system mirror` espelha um site.
   Em português: `criar` e `espelhar`.
3. **Para criar:** diga o nome do projeto, coloque os logos na pasta que ela indicar e escolha entre as fontes
   e cores que ela sugere.
4. **Abra a página gerada** e aprove. Daqui para frente, peça à IA para seguir o design system em toda tela nova.

---

## 02 / vp-brand-engine

<p align="center">
  <img src="docs/assets/vp-brand-engine.jpg" alt="Uma caixa ZIP se abre e solta amostras de cor e fontes numa esteira que passa por uma prensa e sai como um livro de marca com marcador." width="1600" loading="lazy" />
</p>

**Transforma o design system da sua marca numa skill que a IA usa em toda peça.**

**Ordem: rode antes a vp-design-system, depois a vp-brand-engine.** Ela recebe o ZIP do design system, pergunta
o nome da marca e devolve a `[marca]-brand`, uma skill de identidade visual pronta para instalar: logos
inventariados, cores, fontes e regras de uso. Daí em diante, todo PDF, carrossel ou página sai na sua marca.

### Como usar, passo a passo

1. **Gere o design system** com `/vp-design-system create` e baixe o ZIP.
2. **Digite `/vp-brand-engine`** e envie o ZIP.
3. **Diga o nome da marca.** Ela confere o arquivo, extrai os tokens e monta a skill.
4. **Instale o `[marca]-brand.zip`** em Configurações > Skills.

Comandos: `/vp-brand-engine` ou "start brand engine". Em português: "ativar brand engine".

---

## 03 / vp-ail

<p align="center">
  <img src="docs/assets/vp-ail.jpg" alt="Uma mesa com uma grade de cartões de missão; um deles se ergue aceso, ligado a uma etiqueta de preço, um ímã, um funil e um coração." width="1600" loading="lazy" />
</p>

**Os frameworks de negócio dos melhores livros, prontos para aplicar, sem o texto dos livros.**

Oferta e preço, leads, monetização, retenção, copy, posicionamento, conteúdo, venda ao vivo e IA em serviços,
em cards por missão. Ela entra sozinha quando o pedido bate com uma missão, monta a resposta com os critérios
dos cards e mostra a conta quando há número. Nomes de frameworks e obras seguem com os autores.

### Como usar, passo a passo

1. **Peça o que precisa,** com ou sem comando:
   ```text
   /vp-ail monte a oferta da minha agência para clínicas odontológicas, com garantia e bônus
   ```
2. **Audite uma peça pronta** (oferta, proposta, anúncio, página):
   ```text
   /vp-ail check <cole a peça>
   ```
3. **Sem pedido,** `/vp-ail` mostra as missões disponíveis.

Comandos: `/vp-ail`, `/vp-ail check` e `/vp-ail update`. Em português: `/vp-ail`, `/vp-ail checar` e `/vp-ail atualizar`.

---

## 04 / vp-traffic

<p align="center">
  <img src="docs/assets/vp-traffic.jpg" alt="Cartões de anúncio caem num funil de anéis âmbar que termina numa pequena loja, ao lado de um medidor de verba e um diário de bordo." width="1600" loading="lazy" />
</p>

**Tráfego pago com o Claude: do plano à rodada diária, sempre com o número que sustenta a decisão.**

Para quem cuida de anúncio na Meta (o seu ou o de clientes) e quer parar de decidir no olho. Ela conhece a
plataforma como está em 2026, lê a conta, separa onde quebrou e propõe cada mudança com o número ao lado.
Por padrão ela só propõe: mexe na conta apenas quando você libera por escrito.

### Como usar, passo a passo

1. **Conecte a conta** pelo conector da Meta no Claude, ou exporte um CSV do Gerenciador de Anúncios.
2. **Peça o que precisa depois do comando:**
   ```text
   /vp-traffic o custo por lead subiu esta semana, separe entrega, clique e conversão e me diga onde quebrou
   ```
3. **Leia a proposta.** Cada mudança vem numerada, com o motivo e o número. Aprove só as que quiser ("aprovo 1 e 3").
4. **Para operar todo dia,** peça uma rodada. Ela grava um `estado.md` e um log por rodada, que uma rotina
   agendada consegue ler sem contexto.

### Os 6 comandos

| Comando | Em português | Para quê |
|---|---|---|
| `/vp-traffic analyze` | `analisar` | Dúvida, diagnóstico, relatório, plano de campanha e copy. Só lê |
| `/vp-traffic run` | `rodada` | Lê, decide, muda, confere e registra, com teto diário de verba e no máximo 4 mudanças |
| `/vp-traffic weekly` | `semanal` | Funil do pixel até a venda, o que aprender e 3 mudanças com hipótese |
| `/vp-traffic signal` | `sinal` | Confere pixel, API de conversões, conversões personalizadas e UTM |
| `/vp-traffic takeover` | `assumir` | Fotografa a conta antes de você pegar de outro gestor, sem quebrar nada |
| `/vp-traffic update` | `atualizar` | Mantém as referências em dia e o registro dos seus criativos vencedores |

### Exemplos de pedido

```text
/vp-traffic signal audite o sinal do pixel: eventos dos últimos 14 dias e qual evento dá para otimizar
/vp-traffic run rodada completa: ontem, 7 dias por campanha e gasto do mês contra o teto, grave o log
/vp-traffic cruze os leads do CRM com a agenda pelo telefone: quantos clientes novos vieram de anúncio?
/vp-traffic analyze monte o plano de uma barbearia com US$ 30 por dia, só como proposta
```

Ela nunca apaga nada (pausa ou arquiva), nunca grava token em arquivo, nunca põe dado pessoal de lead no log
e nunca inventa número de mercado.

---

## 05 / vp-checkup

<p align="center">
  <img src="docs/assets/vp-checkup.jpg" alt="Uma prancheta com perguntas marcadas leva a uma balança que pesa moedas contra um cubo de valor, ao lado de nove páginas de relatório em leque." width="1600" loading="lazy" />
</p>

**Quanto valor a sua agência devolve para cada real que cobra.**

São 15 perguntas simples, em 4 blocos: retrato, valor devolvido, risco e demanda. Ela calcula o múltiplo entre
o valor que a operação devolve e o preço cobrado, e entrega um PDF de 9 páginas com o veredito e o custo
anual de continuar como está.

### Como usar, passo a passo

1. **Digite `/vp-checkup`** (ou "start checkup"). A primeira pergunta já vem.
2. **Responda com os números que você já vê no painel.** A conta é dela.
3. **Confirme cada bloco** e receba o PDF.

Comandos: `/vp-checkup` ou "start checkup". Em português: "ativar checkup" ou "ativar diagnóstico".

---

## 06 / vp-bootstrap

<p align="center">
  <img src="docs/assets/vp-bootstrap.jpg" alt="Fundação em blocos âmbar com chave, banco de dados e cadeado nos cantos, e a estrutura do primeiro andar pronta para começar." width="1600" loading="lazy" />
</p>

**A base que todo projeto sério precisa, desde o primeiro dia.**

Para quando você tem uma ideia e quer começar certo: sem chave faltando em produção, sem tabela aberta para a
internet, sem `console.log` espalhado. Ela monta a fundação e para, com a primeira tarefa do MVP escrita.

### Como usar, passo a passo

1. **Abra o Claude Code na pasta onde o projeto vai nascer.**
2. **Descreva o produto depois do comando:**
   ```text
   /vp-bootstrap agenda online para salões de beleza: o cliente marca o horário e o salão confirma pelo painel
   ```
3. **Responda as perguntas do começo.** No máximo 3, só as que mudam a base (tem login? vários clientes no
   mesmo sistema?).
4. **Crie o projeto no Supabase e cole as chaves no `.env.local`.** O app recusa subir enquanto faltar alguma,
   e diz qual.
5. **Rode `npm run dev`** e siga o `plan.md`: a primeira tarefa do MVP já está lá.
6. **Dê o ok para o primeiro deploy** quando quiser publicar.

### O que vem pronto

| Peça | O que é |
|---|---|
| **Stack** | Next.js (App Router), TypeScript estrito, Tailwind, shadcn/ui, Supabase, Zod, React Hook Form, Vercel |
| **Env validado** | O app não sobe com variável faltando ou errada, e a chave de admin nunca vai para o navegador |
| **Logger** | Uma linha de JSON por evento, com nível, escondendo senha, token e chave |
| **Supabase** | Clientes separados (navegador, servidor, admin), RLS desde a primeira tabela, migrações versionadas |
| **Qualidade** | Portões da vp-quality-gates, Vitest e os scripts de typecheck, lint, teste e build |
| **Documentos** | `PRODUCT.md`, `plan.md` com a primeira tarefa, `CLAUDE.md` e `README.md` |

---

## 07 / vp-execute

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

## 08 / vp-design-fix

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

## 09 / vp-quality-gates

<p align="center">
  <img src="docs/assets/vp-quality-gates.jpg" alt="Arquivos de código passam por dois portões âmbar: um mede o tamanho, o outro confere a qualidade; um arquivo fica parado no sinal." width="1600" loading="lazy" />
</p>

**Portões de qualidade: a máquina confere o que a revisão deixa passar.**

Para quando o código cresceu rápido com IA e ninguém sabe mais o tamanho do estrago: arquivo de mil linhas,
`console.log` esquecido, componente buscando dado direto no banco. Ela mede primeiro e só trava o que já está
limpo, para o portão não nascer vermelho.

### Como usar, passo a passo

1. **Comece pelo relatório, que não muda nada:**
   ```text
   /vp-quality-gates report
   ```
   Você recebe os arquivos acima do limite, do maior para o menor, e as violações de cada regra.
2. **Instale os portões:**
   ```text
   /vp-quality-gates install
   ```
   Regra sem violação entra como erro. Regra com violação entra como aviso, com a contagem anotada: essa é a
   linha de base.
3. **Divida os arquivos grandes,** 3 por vez, cortando pela responsabilidade e sem mudar o comportamento:
   ```text
   /vp-quality-gates split
   ```
4. **Zere os avisos** que sobraram, em ondas:
   ```text
   /vp-quality-gates burn
   ```
5. **Use o portão de entrega** em toda tarefa: lint, typecheck, testes, build e nenhum arquivo novo acima do
   limite.

Em português, os mesmos comandos: `relatorio`, `instalar`, `dividir` e `queimar`.

### As regras

| Regra | Padrão | Por quê |
|---|---|---|
| **Tamanho do arquivo** | 350 linhas (ajustável), erro | Arquivo grande é barato de medir e caro de deixar crescer |
| **Sem `console` direto** | Erro, menos no logger e nos testes | Log passa por um lugar só, que esconde segredo |
| **Tela sem banco direto** | Erro nas pastas de tela | Dado passa pelo servidor, onde dá para conferir permissão |
| **Complexidade** | Aviso | Função com caminhos demais vira bug escondido |

Tudo com regras nativas do ESLint 9: nada para baixar além do próprio ESLint.

---

## 10 / vp-security-audit

<p align="center">
  <img src="docs/assets/vp-security-audit.jpg" alt="Um bloco de servidores com várias portas: uma lupa inspeciona uma delas, um cadeado protege outra e um escudo flutua acima." width="1600" loading="lazy" />
</p>

**Auditoria de segurança com prova, não com achismo.**

Para antes de colocar o app na mão de clientes, ou quando você precisa saber se dá para confiar no que a IA
escreveu. Ela percorre cada porta de entrada do sistema e devolve achados com arquivo, linha, cenário de
ataque e a correção mínima.

### Como usar, passo a passo

1. **Rode a auditoria, que só lê:**
   ```text
   /vp-security-audit
   ```
2. **Leia o relatório.** Ele fica numa pasta fora do repositório, com 4 arquivos: o relatório, os achados em
   JSON, os pedidos de correção e o ponto de retomada.
3. **Escolha o que corrigir.** Cada achado tem severidade (Crítica a Informativo) e confiança (Confirmado,
   Provável ou Precisa validar).
4. **Corrija um lote por vez:**
   ```text
   /vp-security-audit fix batch 1
   ```
5. **Confira a correção:**
   ```text
   /vp-security-audit verify SEC-001 SEC-002
   ```

Comandos: `audit` (o padrão), `plan`, `fix` e `verify`. Em português: `auditar`, `planejar`, `corrigir` e `verificar`.

### O que ela olha

| Área | Exemplos |
|---|---|
| **Identidade e permissão** | Sessão, recuperação de senha, checagem de dono em toda ação, isolamento entre clientes |
| **Entradas e saídas** | Validação, injeção, upload, XSS, CSRF, redirecionamento aberto |
| **Supabase** | RLS em toda tabela, chave de admin só no servidor, server action conferindo a sessão, papel fora do `user_metadata` |
| **Segredos e dependências** | Chave no código ou no histórico do git, pacote com vulnerabilidade conhecida |
| **Saúde nos EUA (HIPAA)** | Mapa do dado de paciente, mínimo necessário, registro de acesso, BAA com cada fornecedor |

Ela nunca mostra o valor de um segredo, nunca ataca o site no ar sem autorização e nunca certifica que o
sistema é seguro. A seção HIPAA é um checklist técnico, não aconselhamento jurídico.

---

## 11 / vp-app-approval

<p align="center">
  <img src="docs/assets/vp-app-approval.jpg" alt="Um celular com o app percorre três postos: a documentação, a câmera dos vídeos e o selo de aprovação aceso no fim." width="1600" loading="lazy" />
</p>

**Do app recusado ao app aprovado na Meta e no Google, mesmo sem ser dev.**

Para quem tem um sistema que precisa de login com Facebook, acesso a Páginas, Instagram, anúncios, WhatsApp
ou escopos do Google, e trava na análise. Um briefing único, um ok no plano e ela segue tela por tela no
Claude in Chrome: configura, escreve tudo em inglês, monta o roteiro de cada vídeo e confere antes do envio.
Você só faz login, grava os vídeos e dá o ok final.

### Como usar, passo a passo

1. **Instale o Claude in Chrome** e entre na conta de desenvolvedor da Meta ou no Google Cloud.
2. **Digite `/vp-app-approval`** (ou `meta`, `google`, `both` depois do comando) ou cole a mensagem de recusa
   que você recebeu. Para continuar outro dia: `/vp-app-approval resume`. Em português: `as-duas` e `retomar`.
3. **Responda o briefing único** e aprove o plano.
4. **Acompanhe a execução.** Ela para só no que é seu: login, gravação e envio dos vídeos, e o ok do envio.

Ela nunca pede senha pessoal nem token no chat.

---

## 12 / vp-usage

<p align="center">
  <img src="docs/assets/vp-usage.jpg" alt="Um terminal solta cubos de token que caem num medidor de vidro, ao lado de um gráfico de barras por dia e uma pilha de moedas." width="1600" loading="lazy" />
</p>

**Quanto custa o seu Claude Code, em dólar, sem planilha.**

Para quem quer saber onde os tokens estão indo: por dia, pelas sessões mais caras do mês e mês a mês, com
destaque para a sessão aberta agora. O valor é o preço de API dos tokens; na assinatura, é o que sairia se
fosse pago por token, não a sua fatura.

### Como usar

```text
/vp-usage
```

Precisa de Python 3 e Node. A primeira vez baixa o ccusage e leva uns 20 segundos. Para outro recorte:
`/vp-usage --days 14`, `--sessions 10` ou `--months 6` (em português: `--dias`, `--sessoes`, `--meses`).

---

## 14 / vp-call

<p align="center">
  <img src="docs/assets/vp-call.jpg" alt="Uma mesa redonda com um agente central ligado por linhas aos Heads sentados em volta, um balão com ponto de interrogação acima e um calendário ao lado." width="1600" loading="lazy" />
</p>

**Daily, weekly, monthly e quarterly do seu time de agentes, uma pergunta por vez.**

Para quem tem um agente central (o CTO) falando com um Head por projeto. A vp-call coleta o status de cada
Head num formato fixo, separa o que é decisão sua, faz uma pergunta por vez e só anota em
`docs/decisoes-AAAA-MM-DD.md`. Depois repassa cada decisão ao Head, cobra a entrega testada no caminho real
e fecha com um relatório curto. Na segunda entra a weekly (placar por projeto, entrada x resultado e
compromissos da semana); no dia 1, o resumo do mês; no começo do trimestre, as prioridades.

Ela não traz nada do seu time escrito: lê na hora quem são os Heads, as suas regras e as fontes de dados no
`CLAUDE.md`, no `plan.md` e na memória do projeto.

### Como usar

```text
/vp-call
```

Ela escolhe a reunião pelo dia. Ou force uma: `/vp-call daily`, `weekly`, `monthly`, `quarterly` (em português: `diaria`, `semanal`,
`mensal`, `trimestral`). Um lembrete opcional no início da sessão vem como proposta dentro da skill.

---

## 15 / vp-social-profile

<p align="center">
  <img src="docs/assets/vp-social-profile.jpg" alt="Um celular sobre um pedestal mostra um perfil com foto, bio, destaques e uma grade de 3 por 3, ao lado de uma prancheta onde a mesma grade é montada antes de publicar." width="1600" loading="lazy" />
</p>

**O perfil da marca no Instagram e no Facebook, montado e mantido sempre do mesmo jeito.**

Para quem cuida de perfil de uma ou várias marcas. A skill traz as regras de identidade (@, nome, foto,
categoria), a bio em 4 linhas, a grade em 3:4 com tipos e fundos alternados, a legenda, a publicação, os
fixados, os destaques e a Página do Facebook. Ela guarda tudo num arquivo de controle por perfil e nunca
apaga, arquiva nem republica post sem a palavra do dono. Design e conteúdo continuam com a skill de marca.

### Como usar, passo a passo

1. **Digite `/vp-social-profile`** com o pedido: montar um perfil novo, reestruturar a grade, trocar a bio ou
   revisar o mês.
2. **Ela lê o perfil atual** e monta (ou atualiza) o arquivo de controle `perfil-<marca>.md`.
3. **Aprove o mock.** Toda mudança de grade vem como mock do antes e do depois antes de publicar.
4. **Publique na ordem do mock**, um post por vez, e ela atualiza o arquivo de controle depois.

---

## Perguntas frequentes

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

## Inspiração

A vp-quality-gates, a vp-security-audit e a vp-bootstrap partiram das ideias do
[Vibe Coding Toolkit](https://github.com/soumatheusgomes/vibe-coding-toolkit), de Matheus Gomes (licença MIT),
reescritas do zero como skills, em português e com a nossa stack.

## Licença

[MIT](LICENSE). Use, adapte e compartilhe à vontade.

By **[@robsonvleite](https://instagram.com/robsonvleite)** (Robson V. Leite) ·
[YouTube](https://youtube.com/@robsonvleite) ·
[LinkedIn](https://linkedin.com/in/robsonvleite)
