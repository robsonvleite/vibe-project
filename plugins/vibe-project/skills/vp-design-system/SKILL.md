---
name: vp-design-system
version: 1.1.0
author: Robson V. Leite (@robsonvleite)
license: MIT
description: "Cria um design system visual completo para um projeto, numa página HTML que serve de referência para você e para a IA: cores com papel (não com matiz), três famílias de fonte com papéis definidos, logos renomeados, componentes, ícones e os dois temas, claro e escuro, com contraste WCAG AA. Comandos: create (criar), a partir do nome, dos logos e das preferências do projeto, e mirror (espelhar), que baixa o visual de um site de referência como template. USE ESTA SKILL quando a pessoa digitar /vp-design-system, pedir \"create a design system\", \"style guide\", \"color palette and typography\", \"clone this site's look\", \"criar design system\", \"guia de estilo\" ou \"paleta e tipografia do projeto\". Funciona sozinha, com Python 3."
---

# VP Design System

> **Versionamento (obrigatório):** sempre que esta skill for editada (SKILL.md, `build.py`, `mirror.js`, `template.html` ou README), **incremente o campo `version`** na frontmatter acima seguindo SemVer (`MAJOR.MINOR.PATCH`): PATCH para correções, MINOR para novos recursos compatíveis, MAJOR para mudanças que quebram compatibilidade. Regenere o ZIP de distribuição após o bump.

Skill profissional para **(A) criar** um Design System visual completo a partir dos logos/cores de um projeto, ou **(B) baixar** um site de referência como template local autossuficiente.

Todo HTML é gerado pelo motor `build.py`, **nunca leia nem escreva HTML manualmente.** `build.py`, `mirror.js` e `template.html` ficam na Base directory desta skill (no cabeçalho). Use esse caminho como `$SKILL_DIR`.

### Novidades v2.0 (Fluxo A)

O design system gerado agora é **premium, responsivo e 100% standalone**:

- **Menu no topo** (nav fixo) com scrollspy, underline de seção ativa e dropdown no mobile (< 900px).
- **Totalmente responsivo:** o card de identidade do hero aparece em **todas** as larguras (lado a lado a partir de **960px**, empilhado e centralizado abaixo disso). Sem overflow horizontal de 360px a wide.
- **Acessibilidade (WCAG AA):** contraste de texto/labels ≥ 4.5:1 nos dois temas, **foco de teclado visível**, respeito a `prefers-reduced-motion`, alvos de toque ≥ 44px no mobile, `<h1>` semântico e labels de formulário associados. (Auditado via `/impeccable audit`.)
- **Tema claro + escuro no mesmo arquivo**, com **botão de switch** no nav (persiste em `localStorage`). O `--theme` só define qual tema abre por padrão; o usuário alterna ao vivo.
- **Leve por padrão (~100 KB):** o HTML usa as imagens reais em `./images/` e ícones em **SVG inline**. Feito para viver em um **repositório Git**, que é a melhor forma de servir o design system para outras IAs (Claude chat, cowork, Projetos).
- **Arquivo único quando precisar (`--embed`):** embute imagens em **base64 WebP** (redimensionadas, ~60% mais leves que PNG) e a **fonte** como `@font-face` base64. Gera ~1 MB e renderiza sozinho, sem a pasta `images/` e sem rede. Use para enviar o `.html` avulso por chat ou e-mail.
  - O embed da fonte é **best-effort**: precisa de rede no `build` para baixar os `.woff2`. Sem rede, o build **não quebra**, mantém o `<link>` do Google Fonts. Use `--no-embed-font` para forçar o `<link>` remoto.
- **Logo por tema (automático):** o `build.py` embute a versão **clara** (para o dark) e a **escura** (para o light) de cada logo e alterna via CSS conforme o tema. Por isso é importante fornecer **as duas versões** de cada logo (ex.: `*-white.png` e `*-black.png`). A escolha por tema é automática, sem argumento extra.

### Tipografia (v3.3) · três famílias, três papéis

O template separa **display**, **corpo** e **número**, e essa separação é regra, não
preferência. Uma geométrica que brilha em 72px costuma fechar as contraformas em 13px
numa tabela densa, e número em coluna só alinha com largura fixa de dígito.

```bash
--font "Poppins" --font-body "Manrope" --font-mono "IBM Plex Mono"
```

`--font` é o display (título, marca). `--font-body` cai no display quando omitido.
`--font-mono` cai em IBM Plex Mono quando omitido. As três vêm numa requisição só, e o
cartão do hero mostra o papel de cada uma, não apenas o nome.

**Nunca gere um design system que documente uma fonte quando o projeto usa mais.** O
`-spec.md` é lido por outra IA como verdade; se ele disser "família única", toda peça
gerada depois vai sair com a fonte errada no corpo.

**Declarar a família na variável CSS não basta (v3.4).** A regra existia desde a 3.3 e o
documento continuava mostrando uma fonte só, por três motivos que se repetem em qualquer
template:

1. **Espécime em `<div>` herda o corpo.** As amostras de Display e H1 não eram `h1`, então
   caíam na fonte de corpo enquanto o rótulo ao lado dizia "display". Todo espécime de
   display precisa de `font-family:var(--font-display)` explícito, sem depender da tag.
2. **Classe decorativa fica de fora da regra.** `.shimmer-text` não estava no seletor que
   aplica o display, e o nome da marca no hero, o maior texto da página, saía na fonte de
   corpo. Qualquer classe de destaque entra nesse seletor junto com `h1..h6`.
3. **A família só existe se algum token a usar.** Sem uma linha de numerais, a terceira
   família era carregada, declarada e nunca vista. Família sem espécime é família ausente.

Cada linha da tabela de tokens diz de qual família ela é, no HTML e no `-spec.md`. Sem
isso a regra se perde na aplicação: quem lê o token sabe o tamanho e o peso, e chuta a fonte.

### Nome de cor (v3.4) · papel, nunca matiz

Os rótulos da paleta nomeiam o **papel** (Primária, Realce, Profunda, Fundo, Papel, Neutra,
Superfície), nunca o tom. O gerador troca o hex mas não trocava o rótulo, então uma marca
azul saía com swatches escritos "Orange" e "Gold". E mesmo acertando o tom o nome envelhece:
a marca troca de cor e o rótulo passa a mentir. Papel não muda.

Vale para todo texto visível, não só para o swatch: rótulo de gradiente, de botão e de
animação também diziam "Fire", "laranja → dourado". Nome de token CSS interno
(`--grad-fire`, `shimmer-fire`) pode ficar, porque é identificador e não afirma nada ao
leitor.

**A paleta principal mostra a cor declarada da marca**, e não o hex já remapeado pelos
papéis de interface. Com `--ui-accent` igual ao `--accent`, os swatches saíam duplicados e
a primária real da marca não aparecia em lugar nenhum. Quando `--ui-accent` difere da
primária e do realce, ela entra como swatch próprio, rotulado "Interface".

### Papéis de cor (v3.1) · quando o primary da marca é escuro

O template tem **três papéis** de cor, e eles não são a mesma coisa que os nomes da marca:

| Papel | Onde aparece | Recebe por padrão |
|---|---|---|
| **claro** | glows, bordas, traço de ícone, texto de marca, `.btn-solid`, hover do `.btn-outline` | `--primary` |
| realce | paradas intermediárias, chips | `--accent` |
| **escuro** | fim do gradiente, bordas sutis, sombras | `--deep` |

O papel claro precisa de **≥ 4.5:1** contra o fundo do tema escuro, porque vira **texto**. Se o primary da marca for escuro (vermelho, vinho, azul-marinho, verde-garrafa), ele reprova nesse papel e o design inteiro escurece.

Nesse caso, **não troque o primary**: passe a cor clara em `--ui-accent` e defina o gradiente explicitamente.

```bash
--primary "#AA1818" --accent "#FFA01A" --deep "#660F0F" \
--ui-accent "#FFA01A" --grad-from "#AA1818" --grad-to "#FFA01A"
```

Assim o `-spec.md` continua documentando o primary real da marca, e a interface usa a cor clara onde precisa de contraste. Sempre confira o contraste das duas cores contra `--bg` antes do build.

### Servindo o design system para outras IAs (Git)

O objetivo principal deste projeto é **alimentar outras IAs** (Claude chat, cowork, Projetos) com a identidade e os padrões da marca. A melhor forma é **versionar a pasta em um repositório Git** e conectar esse repo ao Projeto. Assim tudo fica leve, versionado e atualiza sozinho.

Estrutura que o repo deve ter:

```
templates/design-system/
  design-system-spec.md   ← o que a IA lê (tokens e regras, ~4 KB)
  design-system.html      ← o que humanos veem (~100 KB)
  images/                    ← logos reais (PNG)
```

**O `-spec.md` continua sendo a peça central**, e num repo Git fica ainda mais importante: a IA lê texto, então um Markdown denso de 4 KB é infinitamente mais útil (e mais barato em contexto) do que 100 KB de HTML cheio de estilo inline. O HTML fica como referência visual humana; o `images/` fornece os arquivos reais para uso.

| Finalidade | Comando | Saída |
|---|---|---|
| **Repo Git / base para IA** | (padrão) `--spec` | `~100 KB` HTML + **`~4 KB` spec.md** + `images/` |
| Enviar o HTML avulso (chat, e-mail) | `--embed` | `~1 MB` · arquivo único autossuficiente |

Ajuste fino das imagens no modo `--embed`: `--img-max` (lado máximo em px, padrão 512; `0` mantém o PNG original) e `--img-quality` (padrão 86).

## Comandos

| Comando (padrão) | Em português | O que faz |
|---|---|---|
| `/vp-design-system create` | `/vp-design-system criar` | Cria um design system novo |
| `/vp-design-system mirror` | `/vp-design-system espelhar` | Baixa o visual de um site como template |

A skill entende pedidos em inglês e em português e responde no idioma de quem pediu. Os comandos têm o conjunto completo nos dois idiomas; o inglês é o padrão.

## Mapa de comandos (`build.py`)

Toda a lógica vive em 5 subcomandos. Saída sempre começa com `OK:` (ou `RENAMED:`/`CORES SUGERIDAS:`) em sucesso; erros vão para stderr.

| Comando | Função | Argumentos | Retorna |
|---------|--------|------------|---------|
| `rename`  | Padroniza logos para `{prefix}-*.png` | `--images-dir --prefix` | mapa `RENAMED:` + lista `FINAL:` |
| `suggest` | Gera 3 opções de paleta dos logos (ou 1 a partir de `--colors`) + sugere fontes; sobe preview com hex | `--images-dir --colors --out-dir` | `CORES SUGERIDAS:` + `PREVIEW_URL:`/`SERVER_PID:` (exit 2 + `SEM_CORES` se o logo for só preto/branco) |
| `build`   | Gera o `design-system.html` final (tema claro/escuro) | `--name --primary --accent --deep --deep-hover --ui-accent --grad-from --grad-to --bg --font --url --version --main-logo --icon-logo --favicon --theme --out-suffix --embed --no-embed-font --spec --img-max --img-quality --output-dir` | `OK:<arquivo>` (+ `SPEC:` com `--spec`) |
| `mirror`  | Captura um site (até SPA) como `{slug}.html` + `assets/` locais | `--url --slug --output-dir` | `OK:<arquivo>` + `ASSETS:` + `SIZE:` |
| `serve`   | Sobe um servidor HTTP local e imprime a URL | `--dir --file` | `SERVER_PID:` + `SERVE_URL:` |

**Requisitos:** Python 3 (sempre). O `mirror` usa Playwright/Chromium, instalado automaticamente em `/tmp` na primeira execução (pode levar ~1 min só na 1ª vez).

**Performance esperada:** `build` ~3 a 5s (baixa e embute os `.woff2` da fonte; ~1s com `--no-embed-font`) · `mirror` ~5 a 20s conforme o nº de assets do site.

---

## ESTRUTURA DE PASTAS

```
$ROOT/                        ← pwd do projeto do usuário
  templates/
    design-system/            ← Fluxo A: design system
      images/
      design-system.html
    {slug}/                   ← Fluxo B: site espelhado
      {slug}.html
```

- `$ROOT` = resultado de `pwd`
- Pasta sempre **`templates`** (plural), sempre na raiz
- O arquivo HTML sempre tem o **mesmo nome da pasta** (ex: pasta `{slug}` → `{slug}.html`)
- **Nunca** crie dentro de `exemplo/`, `src/` ou qualquer subpasta

---

## PASSO 0 · Escolha do modo

Pergunte com `AskUserQuestion`:
- **Criar um novo Design System**
- **Baixar um template de referência**

---

## FLUXO A · Criar novo Design System

### A1. Criar pastas

```bash
ROOT=$(pwd)
mkdir -p "$ROOT/templates/design-system/images"
```

### A2. Nome do projeto

Pergunte o nome do projeto.

### A3. Logos

Exiba o link clicável com o caminho absoluto real:

> "Copie os logos para:
> **[📁 Abrir pasta images]($ROOT/templates/design-system/images)**
>
> Arquivos esperados (PNG, fundo transparente):
> - Logo fundo escuro (versão branca/clara)
> - Logo fundo claro (versão preta/escura)
> - Logo cor primária ou degradê
> - Ícone quadrado (favicon, avatar)
> - Wordmark horizontal (opcional)
> - Outros que quiser
>
> Me avise quando terminar."

**Aguarde o aviso antes de continuar.**

### A4. Renomear logos

Derive o prefixo pegando a **primeira letra de cada palavra** do nome do projeto (lowercase):
- "Velocce Auto Sales" → `vas`
- "Agência de Valor" → `adv`
- "Sistema de Demanda" → `sdd`
- "Beyow" → `b`
- "Inter" → `i`

Use o Bash para derivar automaticamente:
```bash
PREFIX=$(echo "NOME DO PROJETO" | awk '{for(i=1;i<=NF;i++) printf tolower(substr($i,1,1))}')
```

Execute o rename com o prefixo correto:

```bash
python3 "$SKILL_DIR/build.py" rename \
  --images-dir "$ROOT/templates/design-system/images" \
  --prefix "{acronimo}"
```

Mostre o mapeamento `original → novo` e a lista FINAL ao usuário.

Em seguida, pergunte os 3 slots de logo. Liste os arquivos do FINAL e pergunte em texto:

> "Preciso definir 3 usos de logo:
>
> ```
> [arquivos disponíveis listados aqui]
> ```
>
> 1. **Logo principal**: aparece no hero, acima do badge DESIGN SYSTEM (ex: logo completo com nome)
> 2. **Logo ícone**: nav header + color palette card (ex: ícone ou badge quadrado)
> 3. **Favicon**: aba do browser (ex: ícone mínimo ou favicon dedicado)
>
> Qual arquivo para cada um?"

Guarde como `$MAIN_LOGO`, `$ICON_LOGO` e `$FAVICON`.

### A5. Sugerir fontes e cores

Ordem fixa: **fonte primeiro, depois cores.** Nunca pergunte nada de cor antes de a fonte estar escolhida.

**Passo 1 · Analisar visualmente a logo para sugerir fontes:**

Liste os arquivos em `images/` e escolha o melhor para análise visual, prefira `{prefixo}-logo-*.png` com fundo escuro ou a versão com cor primária. Leia a imagem com o `Read` tool.

Ao analisar, observe:
- **Traço**: geométrico e preciso / orgânico e humanista / condensado / expandido
- **Peso**: bold e impactante / light e elegante / equilibrado
- **Estilo**: moderno e tech / clássico e institucional / amigável e arredondado / editorial
- **Serifa**: sem serifa (sans) / com serifa / mista

Com base nesses atributos, escolha **2 combinações de fontes do Google Fonts** que reflitam o mesmo DNA visual da logo. Exemplos de pares:
- Geométrico + bold → `Figtree + Inter`, `Outfit + DM Sans`
- Humanista + elegante → `Plus Jakarta Sans + Manrope`, `DM Sans + Nunito`
- Institucional + forte → `Montserrat + Inter`, `Raleway + Manrope`
- Tech + preciso → `Inter + Inter`, `Manrope + Manrope`

**Passo 2 · Perguntar a fonte com `AskUserQuestion`:**

Monte as 2 opções com as fontes que você escolheu na análise visual:
- Opção 1: `"[Fonte1] + [Fonte2]"`, descrição: "[Fonte1] para títulos, [Fonte2] para corpo"
- Opção 2: `"[Fonte1] para tudo"`, descrição: "Mesma fonte para tudo, consistente e clean"

Pergunta: **"Escolha uma combinação de fontes, ou informe as suas:"**
(o "Other" aparece automaticamente para quem quiser digitar outra fonte)

Se o usuário escolher "Other", pergunte em texto:
> "Informe a fonte primária (títulos) e a secundária (corpo), ou só uma se quiser usar a mesma para tudo."

**Passo 3 · Perguntar a origem das cores (obrigatório, nunca pular, sempre depois da fonte):**

Use `AskUserQuestion` com a pergunta **"Você já tem as cores da marca?"**:
- Opção 1: `"Sugerir a partir do logo"`, descrição: "Extraio as cores dos logos e mostro 3 opções de paleta"
- Opção 2: `"Já tenho as cores"`, descrição: "Você informa os hex (primária, realce e profunda)"

Se escolher "Já tenho as cores", peça em texto:
> "Informe os hex da marca: primária (obrigatória), realce e profunda (opcionais, eu derivo as que faltarem)."

**Passo 4 · Gerar as opções de paleta com o script:**

Sugerir a partir do logo:
```bash
python3 "$SKILL_DIR/build.py" suggest \
  --images-dir "$ROOT/templates/design-system/images"
```

Cores informadas pelo usuário:
```bash
python3 "$SKILL_DIR/build.py" suggest \
  --images-dir "$ROOT/templates/design-system/images" \
  --colors "#PRIMARIA,#REALCE,#PROFUNDA"
```

Do logo saem **3 opções** (Fiel ao logo · Realce com a 2ª cor do logo ou Análoga · Sóbria); com `--colors` sai 1 opção ("Suas cores"). Guarde todas as linhas de CORES SUGERIDAS para usar no Passo 5 e no A6.

**Plano B (o script falhou):**
- Saída `SEM_CORES` (exit 2): o logo é só preto/branco. Diga isso ao usuário, peça os hex e rode de novo com `--colors`.
- Qualquer outro erro: mostre a mensagem de erro, peça os hex ao usuário e rode com `--colors`.
- **Nunca** siga para o Passo 5 sem `PREVIEW_URL`. Não invente paleta e não peça confirmação no escuro.

**Passo 5 · Escolher a paleta (etapa própria, depois da fonte):**

O script imprime três linhas, capture cada valor:
- `PREVIEW:/caminho` → `$PREVIEW_PATH`
- `SERVER_PID:12345` → `$SERVER_PID`
- `PREVIEW_URL:http://localhost:PORT/.color-preview.html` → `$PREVIEW_URL`

> **Bloqueio:** é proibido pedir a escolha de cores antes de o usuário ter visto o preview. A pergunta de paleta **nunca** usa `AskUserQuestion` no mesmo turno em que o preview é apresentado.

**Por que assim:** no Focus view do VS Code o texto entre ferramentas vira uma linha resumida e a caixa do `AskUserQuestion` cobre o resto, e link dentro da pergunta não é clicável. **Não abra o navegador com `open`**: ele abre fora do VS Code. O link localhost no chat é clicável e é o caminho certo.

**5a · Mostrar as opções e encerrar o turno.** Apresente **todas** as opções com os hex e o link localhost clicável, termine com a instrução abaixo e **pare aí**:

> "Montei estas opções de paleta:
>
> **1 · Fiel ao logo**
> Primária `#XXXXXX` · Realce `#XXXXXX` · Profunda `#XXXXXX` · Profunda hover `#XXXXXX` · Fundo `#000000`
>
> **2 · [nome]**
> Primária `#XXXXXX` · Realce `#XXXXXX` · Profunda `#XXXXXX` · Profunda hover `#XXXXXX` · Fundo `#000000`
>
> **3 · [nome]**
> Primária `#XXXXXX` · Realce `#XXXXXX` · Profunda `#XXXXXX` · Profunda hover `#XXXXXX` · Fundo `#000000`
>
> [🎨 Visualizar as paletas]($PREVIEW_URL)
>
> Confira as paletas no preview e me responda **1, 2 ou 3** para escolher (ou diga o ajuste que quiser)."

Com `--colors` (uma opção só), termine com: "Confira no preview e me responda **ok** para seguir (ou diga o ajuste que quiser)."

**5b · No turno seguinte**, a resposta do usuário já é a escolha: siga com a opção que ele disse, sem perguntar de novo. Só use `AskUserQuestion` se a resposta for ambígua.

Aguarde a resposta:

- **Se pedir ajuste de cor**: encerre o servidor atual (`kill $SERVER_PID`) e rode o `suggest` de novo com `--colors` nos hex ajustados; mostre o novo `$PREVIEW_URL` com os hex. Repita até confirmar.
- **Ao confirmar**: encerre o servidor e delete o arquivo:
```bash
kill $SERVER_PID 2>/dev/null; rm -f "$PREVIEW_PATH"
```

**Só avance para A6 após encerrar o servidor e deletar o preview.**

### A6. Gerar

Com nome, fontes e cores confirmados, execute:

```bash
python3 "$SKILL_DIR/build.py" build \
  --name        "NOME DO PROJETO" \
  --primary     "#HEXCOLOR" \
  --accent      "#HEXCOLOR" \
  --deep        "#HEXCOLOR" \
  --deep-hover  "#HEXCOLOR" \
  --bg          "#000000" \
  --font        "FontePrimaria" \
  --url         "site.com" \
  --version     "v1.0 · 2026" \
  --main-logo   "$MAIN_LOGO" \
  --icon-logo   "$ICON_LOGO" \
  --favicon     "$FAVICON" \
  --spec \
  --output-dir  "$ROOT/templates/design-system"
```

O `--spec` gera junto o `design-system-spec.md` (~4 KB): o mesmo sistema em Markdown, que é o arquivo que outras IAs devem ler. Informe os dois arquivos ao usuário no final e sugira versionar a pasta em Git para conectar ao Projeto do Claude.

Se o usuário pedir um arquivo único para enviar avulso, refaça com `--embed`.

Opcional: `--theme light` faz o arquivo **abrir** no tema claro (o toggle na sidebar troca ao vivo de qualquer forma; o padrão é escuro). As imagens vão embutidas em base64 e os ícones em SVG inline, então o `.html` gerado **funciona sozinho** mesmo copiado para fora da pasta.

Se a saída começar com `OK:`, suba o servidor e mostre o link, **não abra automaticamente**:

```bash
OUTPUT=$(python3 "$SKILL_DIR/build.py" serve \
  --dir  "$ROOT/templates/design-system" \
  --file "design-system.html")
SERVE_PID=$(echo "$OUTPUT" | grep '^SERVER_PID:' | cut -d: -f2)
SERVE_URL=$(echo "$OUTPUT" | grep '^SERVE_URL:' | sed 's/^SERVE_URL://')
```

Informe:
> "✓ Design System gerado: [$SERVE_URL]($SERVE_URL)
> *(Servidor ativo, feche a aba quando terminar de revisar)*"

O servidor fica rodando para o usuário navegar. **Não mate o servidor automaticamente**, deixe o usuário fechar quando quiser.

Se houver erro no build, leia a mensagem e corrija os argumentos.

---

## FLUXO B · Baixar template de referência

### B1. URL e slug

Pergunte exatamente: **"Qual url do site você quer clonar?"**

Derive o slug a partir do domínio da URL informada (remova `www.`, protocolo e TLD).

### B2. Criar pasta

```bash
ROOT=$(pwd)
mkdir -p "$ROOT/templates/{slug}"
```

### B3. Espelhar

Execute o mirror, renderiza o site (inclusive SPAs) e salva `{slug}.html` + uma pasta `assets/` com CSS, imagens e fontes **locais** (autossuficiente):

```bash
python3 "$SKILL_DIR/build.py" mirror \
  --url        "{URL}" \
  --slug       "{slug}" \
  --output-dir "$ROOT/templates/{slug}"
```

O mirror já trata reveals por blur/fade/scroll (neutraliza animações travadas) e remove scripts da SPA para o snapshot não "des-renderizar".

### B4. Servir e mostrar

Sites espelhados devem ser abertos **via HTTP** (não `file://`), pois carregam assets da pasta `assets/`. Suba o servidor e entregue a URL, **não abra automaticamente**:

```bash
OUTPUT=$(python3 "$SKILL_DIR/build.py" serve \
  --dir  "$ROOT/templates/{slug}" \
  --file "{slug}.html")
SERVE_URL=$(echo "$OUTPUT" | grep '^SERVE_URL:' | sed 's/^SERVE_URL://')
```

> "✓ Site capturado: [$SERVE_URL]($SERVE_URL)
> *(Servidor ativo, feche a aba quando terminar de revisar)*"

---

## REGRAS

- **Nunca leia nem gere HTML**, o `build.py`/`mirror.js` fazem isso
- **Nunca use caminhos relativos**, sempre `$ROOT` e `$SKILL_DIR` absolutos
- Pasta sempre **`templates`** (plural), na raiz do projeto (`$ROOT`)
- O arquivo HTML tem sempre o **mesmo nome da pasta**: Fluxo A → `design-system.html`; Fluxo B → `{slug}.html`
- **Nunca** crie dentro de `exemplo/`, `src/` ou subpastas
- Nunca pule etapas, cada passo depende do anterior
- Se um comando falhar, leia o stderr e corrija os argumentos antes de seguir

---

## Autoria

By [@robsonvleite](https://instagram.com/robsonvleite) (Robson V. Leite).

- YouTube: [@robsonvleite](https://youtube.com/@robsonvleite)
- LinkedIn: [robsonvleite](https://linkedin.com/in/robsonvleite)
- Agência de Valor: [agenciadevalor.com](https://agenciadevalor.com)

Parte do [Vibe Project](https://github.com/robsonvleite/vibe-project), by [@robsonvleite](https://instagram.com/robsonvleite). Licença MIT.
