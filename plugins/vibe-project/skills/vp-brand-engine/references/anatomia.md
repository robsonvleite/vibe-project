# Anatomia da skill de marca gerada

Toda skill produzida pela brand engine tem a mesma espinha. Isso não é estilo, é contrato: outras
skills (carrossel, deck, PDF, dashboard) leem essas seções esperando encontrá-las nesta ordem.

## Estrutura de arquivos

```
[slug]-brand/
  SKILL.md
  design-system-spec.md      renomeado do que veio no zip
  design-system.html         renomeado do que veio no zip
  images/                    todos os PNGs, nome original preservado
```

Nunca renomear os PNGs. Outras peças já podem estar referenciando esses nomes.

## Front-matter

```yaml
---
name: [slug]-brand
description: Identidade visual oficial da [Nome] ([site]). [Resumo dos tokens], tipografia [Fonte],
  temas dark e light, componentes, movimento e os [N] assets de logo em PNG com alpha. USE ESTA SKILL
  sempre que for gerar qualquer peça com aparência para a [Nome], mesmo sem o usuário pedir a marca
  explicitamente: PDF, carrossel de Instagram, deck, slide, landing page, dashboard, artifact HTML,
  SVG, e-mail, capa, thumbnail, one-pager, proposta, certificado, relatório ou anúncio. Também usar
  quando o usuário perguntar sobre cor, fonte, logo, paleta, ícone ou design system da [Nome].
  Contém as regras invioláveis de render em PDF no Chromium e as regras de composição de carrossel.
---
```

A description é o gatilho. Ela precisa listar os formatos de peça, porque é assim que a skill dispara
sem o usuário pedir a marca. Cortar essa lista quebra o disparo automático.

## Seções obrigatórias, nesta ordem

| # | Seção | Conteúdo |
|---|---|---|
| 1 | `# [Nome] · Design System v[versão]` | uma linha dizendo que é a fonte única da verdade e que não se improvisa cor, fonte ou logo |
| 2 | `## Ordem de leitura` | 1 este arquivo, 2 a spec como autoridade máxima, 3 o HTML só para markup e detalhe fino |
| 3 | `## Caminhos dos assets` | PNGs em `images/` dentro da pasta da skill, sempre caminho absoluto, nunca relativo em render de PDF |
| 4 | `## Conflito conhecido` | só existe se spec e HTML discordarem. Diz qual vence e a exceção |
| 5 | `## Tokens essenciais` | cores com papel de cada uma, gradiente, escala de texto por opacidade, superfícies, tipografia, layout, componentes, movimento |
| 6 | `## Tokens de tema, valores exatos` | tabela dark e light, token por token, para copiar em HTML novo |
| 7 | `## Índice dos [N] assets` | tabela com arquivo, dimensão e conteúdo, agrupada por família |
| 8 | `## Qual usar` | tabela contexto por fundo escuro e fundo claro, mais o parágrafo do que NÃO existe |
| 9 | `## Biblioteca de ícones` | só se o HTML tiver symbols. Lista os nomes e a regra de traço |
| 10 | `## Regras invioláveis de PDF` | as 7 regras, idênticas em toda marca |
| 11 | `## Regras de carrossel` | as regras de composição, idênticas em toda marca |
| 12 | `## Checagem antes de entregar` | as 5 perguntas de fechamento |

## O que muda de marca para marca

Só as seções 1, 4, 5, 6, 7, 8 e 9. As seções 2, 3, 10, 11 e 12 são fixas.

## Os dois papéis da cor, a pegadinha que sempre aparece

Toda marca com primária escura e secundária clara precisa desse parágrafo na seção 5. Exemplo de uma
marca fictícia (acme-brand):

> O vermelho `#AA1818` é a identidade e o começo do gradiente, o âmbar `#FFA01A` é o que carrega a
> leitura na interface escura. Vermelho puro em texto pequeno sobre preto não passa contraste. Em
> fundo escuro, texto e ícone de marca vão em `#FFA01A`. Em fundo claro, vão em `#AA1818`.

Regra para escrever esse parágrafo: pegue a cor primária da spec, calcule o contraste dela contra o
fundo escuro. Se der menos de 4.5:1, a primária não pode carregar texto pequeno em fundo escuro e o
parágrafo é obrigatório, apontando qual cor assume esse papel. Se der acima de 4.5:1, o parágrafo não
entra e a primária serve nos dois papéis.

## Seção 8, o parágrafo do que não existe

Sempre feche a seção "Qual usar" declarando o que a marca não tem. Modelo:

> Só existem [N] assets. Não há versão [X], [Y] nem [Z]. Se a peça pedir um desses formatos, avisar e
> pedir o arquivo, nunca recortar ou remontar o lockup à mão.
>
> **Nunca:** recolorir fora da paleta, aplicar sombra ou efeito extra, esticar, distorcer, girar, ou
> colocar sobre fundo barulhento. Espaço livre mínimo em volta do lockup igual à altura do símbolo.

Esse parágrafo evita o erro mais caro: a IA inventar uma variação de logo que não existe.

## Tom

Direto, curto, imperativo. Frase de manual, não de apresentação. Sem travessão. Sem adjetivo
decorativo. O leitor da skill é outra IA sob pressão de contexto: cada palavra a mais é ruído.
