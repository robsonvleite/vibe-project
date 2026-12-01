---
name: {{SLUG}}-brand
description: Identidade visual oficial da {{NOME}}{{SITE_PAREN}}. {{RESUMO_TOKENS}}, tipografia {{FONTE}}, temas dark e light, componentes, movimento{{ICONES_DESC}} e os {{N_ASSETS}} assets de logo em PNG com alpha. USE ESTA SKILL sempre que for gerar qualquer peça com aparência para a {{NOME}}, mesmo sem o usuário pedir a marca explicitamente: PDF, carrossel de Instagram, deck, slide, landing page, dashboard, artifact HTML, SVG, e-mail, capa, thumbnail, one-pager, proposta, certificado, relatório ou anúncio. Também usar quando o usuário perguntar sobre cor, fonte, logo, paleta, ícone ou design system da {{NOME}}. Contém as regras invioláveis de render em PDF no Chromium e as regras de composição de carrossel.
---

# {{NOME}} · Design System {{VERSAO}}

Fonte única da verdade visual da {{NOME}}. Nunca improvisar cor, fonte ou logo. Se algo não estiver
aqui, perguntar antes de inventar.

## Ordem de leitura

1. Este arquivo resolve a maioria dos casos.
2. `design-system-spec.md` é a spec oficial ({{VERSAO}}). Autoridade máxima em caso de dúvida.
3. `design-system.html` só quando precisar de markup de exemplo, valor exato de token de tema,
   symbol de ícone ou detalhe fino de componente.

## Caminhos dos assets

Os PNGs ficam em `images/` **dentro desta pasta de skill**. Sempre montar o caminho absoluto a partir
do diretório da skill e passar esse caminho para o Playwright, o PIL ou o `src` do HTML. Nunca
referenciar por nome solto. Nunca usar caminho relativo em render de PDF, ele falha em silêncio.
{{BLOCO_CONFLITO}}
## Tokens essenciais

**Cores.** {{LINHA_CORES}}
{{BLOCO_PAPEIS}}
**Gradiente de marca.** {{GRADIENTE}}

**Texto por opacidade.** t1 100% títulos. t2 72% corpo forte. t3 50 a 58% corpo. t4 35 a 46% labels.
t5 22 a 42% meta. t6 divisores. Contraste mínimo 4.5:1 no corpo, 3:1 em texto grande. Nunca cinza
claro em corpo de texto.

**Superfícies.** Fills de 1.5% a 5% sobre o fundo. Linhas de 4% a 10%. O tema claro espelha os mesmos
papéis com preto translúcido.

**Tipografia.** {{TIPOGRAFIA}}

**Layout.** {{LAYOUT}}

**Componentes.** {{COMPONENTES}}

**Movimento.** {{MOVIMENTO}}

## Tokens de tema, valores exatos

Copiar daqui quando montar HTML novo. Trocar via `data-theme` no elemento raiz.

{{TABELA_TEMA}}

{{FIXOS_TEMA}}

## Índice dos {{N_ASSETS}} assets

Regra base: logo **clara** no tema escuro, logo **escura** no tema claro. Todos com canal alpha.

{{TABELAS_ASSETS}}

## Qual usar

{{TABELA_QUAL_USAR}}

{{PARAGRAFO_COLORIDA}}

Só existem {{N_ASSETS}} assets. {{NAO_EXISTE}}

**Nunca:** recolorir fora da paleta, aplicar sombra ou efeito extra, esticar, distorcer, girar, ou
colocar sobre fundo barulhento. Espaço livre mínimo em volta do lockup igual à altura do símbolo.
{{BLOCO_ICONES}}
## Regras invioláveis de PDF

Quebram o render no Chromium. Não negociar.

- Nunca `background-clip: text` com gradiente. Usar sólido: {{COR_FUNDO_ESCURO}} em fundo escuro,
  {{COR_FUNDO_CLARO}} em fundo claro.
- Nunca CSS gradient no background de página. Usar cor sólida mais textura em SVG ou PNG.
- Nunca `box-shadow` com blur. Usar border e fill rgba flat.
- Sempre `height: 295mm` fixo. Nunca `min-height: 297mm`.
- Rodar o render sempre com paths absolutos. Path relativo falha em silêncio.
- Carregar a fonte por arquivo local ou base64. Fonte remota não resolve a tempo no headless.
- Validar com `pdfinfo arquivo.pdf | grep Pages` antes de entregar.

## Regras de carrossel

- `.content` sempre `display:flex; flex-direction:column; justify-content:space-between` com gap
  generoso.
- Nunca `margin-top:auto`. Cria zona morta.
- Kicker no topo, conteúdo distribuído, takeaway encostado no fundo.
- Headline 80px ou mais. Card com padding 24px ou mais.
- Gaps entre 20 e 48px, preenchidos com tipografia maior ou mais dado real. Nunca inflar padding
  como conserto.
- Render 1080×1350 com deviceScaleFactor 2. Medir bounding boxes via Playwright antes de entregar.
- Zona morta no fundo do slide é erro. Validar uso de 100% do canvas vertical.

## Checagem antes de entregar

1. {{FONTE}} e só ela?
2. Toda cor saiu da paleta oficial, com cada tom no papel certo para o fundo?
3. O logo certo, na variante certa para o fundo, referenciado por caminho absoluto?
4. Se é PDF, passei pelas 7 regras invioláveis e conferi o page count?
5. Se é carrossel, o slide usa 100% do canvas vertical?

Qualquer "não" acima, corrigir antes de entregar.
