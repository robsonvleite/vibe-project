# 🎨 VP Design System

Skill para **Claude Code** que faz duas coisas, em poucos minutos e por conversa:

- **(A) Criar um Design System** visual completo a partir dos logos e cores do seu projeto, paleta, tipografia e componentes, tudo gerado automaticamente.
- **(B) Clonar um site** de referência como template local autossuficiente (HTML + assets), pronto para estudar e adaptar.

Você não escreve uma linha de código. É só conversar com o Claude.

---

## 📦 O que vem no pacote

```
vp-design-system/
├── SKILL.md         ← instruções que o Claude segue (não precisa abrir)
├── build.py         ← motor que gera o design system e clona sites
├── mirror.js        ← captura de sites (renderiza até SPA)
├── template.html    ← template base do design system
└── README.md        ← este guia
```

> Não edite os arquivos. A skill funciona sozinha, você só conversa.

---

## ✅ Requisitos

| Ferramenta | Para quê | Como verificar |
|------------|----------|----------------|
| **Claude Code** | rodar a skill | já instalado |
| **Python 3** | gerar o design system | `python3 --version` |
| **Pillow** | extrair cores dos logos (Fluxo A) | `pip3 install Pillow` |
| **Node.js** | clonar sites (Fluxo B) | `node --version` |

> O Chromium usado para clonar sites é baixado **automaticamente** na primeira vez (~1 min). Você não precisa instalar nada manualmente.

---

## 🚀 Instalação

1. Instale o plugin Vibe Project (veja o README do repositório) ou copie a pasta `vp-design-system/` para a pasta de skills do Claude (global ou do projeto).
2. Pronto. Abra o Claude Code e digite **`/vp-design-system`**.

---

## 🟠 Fluxo A · Criar um Design System

1. Digite **`/vp-design-system`** e escolha **Criar um novo Design System**.
2. Informe o **nome do projeto**.
3. Copie seus **logos em PNG** (fundo transparente) para a pasta que o Claude indicar.
4. O Claude pergunta se você **já tem as cores da marca** ou se ele deve **sugerir a partir do logo**.
5. Ele renomeia os logos, **sugere fontes** analisando sua logo e mostra **3 opções de paleta** (ou as suas cores) com os hex e um preview ao vivo.
6. Você escolhe fontes e paleta (pode ajustar à vontade).
7. O Design System final abre no navegador. ✨

**Resultado:** `templates/design-system/design-system.html` + logos organizados em `images/`.

**Novidades da v2:**
- 🖥️ Layout premium com **menu no topo** (vira dropdown no celular).
- 🌗 **Tema claro e escuro** no mesmo arquivo, com **botão de switch**.
- 🪶 **Leve por padrão (~100 KB)**, usando as imagens reais da pasta `images/`. Pensado para viver em um **repositório Git**.
- 🧠 Gera também um **spec em Markdown (~4 KB)** com todos os tokens e regras: é o arquivo que **outras IAs leem** (Claude chat, cowork, Projetos). Conecte o repo ao Projeto e o modelo passa a conhecer sua marca.
- 📎 Precisa mandar o HTML sozinho por chat ou e-mail? Use `--embed`: vira um arquivo único (~1 MB) com imagens e fonte embutidas, que **renderiza sem nada ao lado**.

---

## 🔵 Fluxo B · Clonar um site

1. Digite **`/vp-design-system`** e escolha **Baixar um template de referência**.
2. Informe a **URL** do site.
3. O Claude captura o site inteiro (inclusive SPAs) e salva tudo **localmente**.
4. Abre no navegador, funcionando offline. ✨

**Resultado:** `templates/{nome-do-site}/{nome-do-site}.html` + pasta `assets/` (CSS, imagens e fontes locais).

---

## 💡 Dicas

- Os arquivos são gerados na pasta `templates/` na raiz do seu projeto.
- Sites clonados devem ser abertos **via servidor local** (o Claude já sobe um pra você), não pelo `file://`.
- Quer trocar uma cor depois de pronto? É só pedir ao Claude.

---

Feito com 🧡 para acelerar a criação de interfaces.

## 3.3.0

- **Três famílias tipográficas** com papéis fixos: `--font` (display), `--font-body`
  (corpo) e `--font-mono` (número e token). As três vêm numa requisição só, e o cartão
  do hero mostra o papel de cada uma em vez de só o nome. A contagem na estatística
  passou a ser calculada, não fixa em 1.
- **Logo do hero a 80% da coluna**, em qualquer largura. O contêiner virou `block` com
  largura definida: como `inline-block`, ele encolhia para caber a imagem e um
  percentual no `img` media a si mesmo, então a marca encostava nas duas bordas.
- **Hex nas amostras da paleta do hero.** Quem abre um design system está atrás do
  valor para copiar; obrigar a usar conta-gotas na tela perde o ponto do documento.


## 3.4.0

**Paleta nomeada por papel, não por matiz.** Primária, Realce, Profunda, Fundo, Papel,
Neutra, Superfície. O gerador trocava o hex mas não o rótulo, então "Orange" e "Gold"
apareciam escritos em cima de amostras azuis. Mesmo acertando o tom, nome de matiz
envelhece: a marca troca de cor e o rótulo mente. Vale para todo texto visível, incluindo
os rótulos de gradiente, botão e animação que ainda diziam "Fire" e "laranja → dourado".

**A paleta principal passa a mostrar a cor declarada da marca.** Antes ela exibia o hex já
remapeado pelos papéis de interface, então com `--ui-accent` igual ao `--accent` saíam dois
swatches idênticos e a primária real não aparecia. O `--ui-accent` agora entra como swatch
próprio ("Interface") só quando difere da primária e do realce.

**As três famílias tipográficas aparecem de verdade.** A regra existia desde a 3.3 e o
documento continuava mostrando uma fonte só: os espécimes de Display e H1 eram `div` e
herdavam a fonte de corpo, `.shimmer-text` estava fora do seletor de display (o nome da
marca no hero, maior texto da página, saía em corpo), e nenhum token usava a mono. Agora há
um cartão por família com nome e papel, uma linha de numerais, e cada linha da tabela diz de
qual família ela é, no HTML e no `-spec.md`. O spec parou de afirmar "família única".

**Shimmer independente da paleta.** Ele usava a cor `deep` como parada do meio, o que só
funcionava com o laranja original, onde o vermelho escuro sobre preto criava variação de luz.
Numa paleta cujo `deep` é próximo do fundo (azul-marinho, verde-garrafa, grafite), a parada
sumia. Agora é uma faixa branca translúcida atravessando a cor da marca.

Novos placeholders: `{{FONT_DISPLAY_NAME}}`, `{{FONT_BODY_NAME}}`, `{{FONT_MONO_NAME}}`,
`{{P2_HEX}}`, `{{UI_SWATCH}}`.


## 3.5.0

**A etapa de cores voltou a ser uma conversa.** A skill extraía uma paleta só dos logos e
pedia confirmação. Na prática o modelo às vezes juntava essa etapa com a das fontes e mandava
um "confirma?" sem hex e sem preview. Agora:

- **Pergunta a origem das cores** antes de tudo: sugerir a partir do logo ou usar as cores que
  o usuário já tem.
- **Três opções de paleta** saindo do logo: Fiel ao logo, Realce com a 2ª cor do logo (ou
  Análoga, se o logo tiver uma cor só) e Sóbria. O preview mostra um cartão por opção, com o
  hex embaixo de cada amostra.
- **`--colors`** no `suggest`: recebe `primary[,accent[,deep]]` em hex e deriva o que faltar.
- **Bloqueio explícito**: pedir confirmação de cores sem listar os hex e o link do preview na
  mesma mensagem é proibido. A escolha da paleta usa `AskUserQuestion` própria.
- **Plano B**: logo só em preto e branco não gerava preview nenhum (o script saía sem
  `PREVIEW_URL` e a skill ficava sem paleta para mostrar). Agora sai `SEM_CORES` com exit 2 e a
  skill pede os hex ao usuário.


## 3.6.0

**O preview de cores abre antes da pergunta.** No Focus view do VS Code, o texto com os hex e
o link virava uma linha resumida e a caixa da `AskUserQuestion` cobria o resto. O link dentro
da pergunta não é clicável, então o usuário escolhia a paleta sem ter visto cor nenhuma. Agora:

- **O preview abre sozinho** no navegador (`open`, ou `xdg-open` no Linux) assim que o
  `suggest` termina.
- **Dois turnos:** o primeiro mostra os hex e o link e termina pedindo para conferir o
  preview. A pergunta "Qual paleta vamos usar?" só sai no turno seguinte, depois da resposta.
  Se o usuário já disser o número da opção, a skill segue sem perguntar de novo.


## 3.6.1

**O `rename` não apaga mais o tom do logo.** Rodar o rename de novo em logos já renomeados
(ex.: trocar o prefixo `v-` por `va-`) gerava `va-v-logo-1.png`, `va-v-logo-2.png`, e o build
perdia o par branco/preto que alterna a logo por tema. Duas causas:

- O corte do sufixo " - Nome da Marca" aceitava hífen sem espaço, então comia o último trecho
  de `logo-black`. Agora exige espaço dos dois lados do hífen.
- O prefixo antigo só era removido com 2 a 5 letras (`v-` ficava). Agora aceita de 1 a 5, só
  em nome já em slug, e nunca quando o trecho é palavra do vocabulário (`logo-white` mantém o
  `logo`).


## 3.7.0

**Fonte antes de cor, e escolha da paleta por número.**

- **Ordem fixa na A5:** primeiro a análise do logo e a pergunta de fonte, depois a origem das
  cores, o `suggest` e a paleta. Antes a pergunta "você já tem as cores?" saía junto com os
  slots de logo, antes da fonte.
- **Sem abrir o navegador sozinho:** o `open` da 3.6.0 abria o preview fora do VS Code. O link
  localhost no chat é clicável e é o caminho certo.
- **Resposta 1, 2 ou 3:** a mensagem da paleta termina pedindo o número da opção. A resposta já
  é a escolha; o `AskUserQuestion` só aparece se ela for ambígua.


## 3.8.0

**Arquivos gerados sem o prefixo `vp-`.** O design system é do projeto, não da skill. A pasta passa
de `templates/vp-design-system/` para `templates/design-system/`, e os arquivos viram
`design-system.html` e `design-system-spec.md`. O `build.py` já nomeia pelo nome da pasta, então
só a skill (caminhos e exemplos) mudou. O nome da skill continua `vp-design-system`.
