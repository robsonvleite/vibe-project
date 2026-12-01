# Extração: como ler o zip e virar skill

O script faz o trabalho bruto. Este documento é para quando ele não conseguir e você precisar
resolver à mão, e para você saber o que revisar antes de entregar.

## 1. Localizar as peças dentro do zip

A pessoa sobe o zip do jeito que o Claude Code cuspiu. Aceite as três formas:

```
zip/                    zip/pacote/              zip/
  design-system-spec.md       design-system-spec.md      acme-design-system-spec.md
  design-system.html          design-system.html         acme-design-system.html
  images/                     images/                    assets/
```

Regra de busca, em ordem:

1. Qualquer `*.md` cujo nome contenha `spec` ou `design-system` vira a spec.
2. Qualquer `*.html` cujo nome contenha `design-system` vira o HTML. Se houver mais de um, use o maior.
3. A pasta de imagens é a que tiver mais `.png`. Nome dela pode ser `images`, `assets`, `logos`.
4. Ignore `__MACOSX`, arquivos que começam com `._` e `.DS_Store`.

Se algum dos três não aparecer, aborte e diga exatamente qual faltou.

## 2. Tokens de cor

Vêm da tabela da seção "Cores" da spec, no formato:

```
| `--brand` (primary) | `#FFA01A` | Cor primária, CTAs, destaques, ícones |
```

Capture token, hex e papel. Se a spec não tiver tabela, caia para o HTML e leia o bloco `:root`.

O gradiente de marca aparece na spec como linha em negrito:

```
**Gradiente de marca (CTA):** `linear-gradient(90deg, #FFA01A, #AA1818)`.
```

Se não existir, procure `--grad`, `--grad-fire` ou similar no HTML.

## 3. Tokens de tema

Ficam no HTML, em dois blocos:

```css
:root { --bg:#000000; --card:rgba(17,17,17,0.82); ... }
[data-theme="light"] { --bg:#f4f4f1; ... }
```

Monte a tabela de duas colunas com todo token que aparecer nos dois. Token que só existe num tema
entra mesmo assim, com o outro lado vazio e uma nota.

Tokens fixos (raio, container, largura de sidebar) saem numa linha de texto abaixo da tabela, não na
tabela de tema.

## 4. Tipografia, layout e movimento

Da spec, nesta ordem de tentativa:

- Família: linha "Família única: **X**" ou o primeiro `font-family` do HTML.
- Escala: a tabela de papéis (Display, H1, H2, H3, H4, Body L, Body M, Overline). Condense numa
  linha corrida por papel (ex.: "H1 48px/1.1 800").
- Layout: container, padding lateral, raio, breakpoints, alvo de toque.
- Movimento: a tabela de tokens de duração e curva.

Se a spec não tiver movimento, use o bloco padrão: micro 100 a 150ms linear, ui 250 a 350ms
ease-back, enter 500 a 700ms `cubic-bezier(0.16,1,0.3,1)`, cinematic 900 a 1400ms
`cubic-bezier(0.19,1,0.22,1)`, ambient 3 a 8s loop, sempre respeitando `prefers-reduced-motion`.

## 5. Inventário de assets

Para cada PNG, o script mede:

| Medida | Como | Para quê |
|---|---|---|
| dimensão | `Image.size` | vai na tabela de índice |
| alpha | `'A' in mode` e canal com valor abaixo de 250 | confirma recorte limpo |
| luminância | média ponderada dos pixels com alpha acima de 128 | classifica clara ou escura |
| cores | número de matizes distintos acima de 2% da área opaca | detecta gradiente e duas cores |

Classificação:

- luminância acima de 170 e uma cor só: **clara**, usar em fundo escuro
- luminância abaixo de 85 e uma cor só: **escura**, usar em fundo claro
- duas ou mais cores relevantes: **colorida**, serve nos dois fundos

A regra base que vai no texto da skill: logo clara no tema escuro, logo escura no tema claro, versão
colorida ou em gradiente serve nos dois porque não depende do fundo.

## 6. Agrupamento por família

Agrupe os assets pelo prefixo antes do primeiro hífen depois do slug, e pela palavra-chave no nome:

| Palavra no nome | Família |
|---|---|
| `logo` | Logo principal |
| `wordmark` | Wordmark, só o texto |
| `badge`, `selo` | Badge |
| `icon`, `mark`, `symbol` | Icon mark |
| qualquer outra | agrupe pelo prefixo comum |

Uma família com um asset só não vira tabela separada. Junte na tabela geral.

## 7. Coluna "Conteúdo" da tabela de índice

O script preenche com o que consegue deduzir: "tudo branco, mono", "símbolo em gradiente",
"símbolo + wordmark ao lado". Onde não conseguir, escreve `[VERIFICAR]`.

**Todo `[VERIFICAR]` tem que sumir antes de entregar.** Abra a imagem, olhe, escreva a descrição em
até 6 palavras. Descrição de asset é o que impede a IA de escolher o logo errado depois.

## 8. Contraste, o cálculo que decide o texto da seção 5

Luminância relativa de um hex, padrão WCAG:

```python
def lum(hex_):
    c = [int(hex_[i:i+2], 16) / 255 for i in (1, 3, 5)]
    c = [v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4 for v in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]

def ratio(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)
```

Rode a primária contra `#000000` e contra o fundo claro da marca. Abaixo de 4.5:1 em algum dos dois,
o parágrafo dos dois papéis da cor é obrigatório e precisa nomear qual cor assume a leitura naquele
fundo.

## 9. Ícones

Só existe seção de ícones se o HTML tiver `<symbol id="...">`. O script conta e lista os ids sem o
prefixo. Se não houver symbol nenhum, a seção não entra na skill. Não invente biblioteca de ícone.

## 10. Versão

Pegue da spec, no formato "Versão v1.2 · 2026". Se não houver, use `v1.0` e a data corrente.
