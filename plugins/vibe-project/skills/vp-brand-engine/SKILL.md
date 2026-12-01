---
name: vp-brand-engine
version: 2.1.0
author: Robson V. Leite (@robsonvleite)
license: MIT
description: "Fábrica de skills de marca. Recebe o zip do design system de uma agência (gerado antes com a vp-design-system), pergunta o nome da marca e devolve uma skill de identidade visual pronta e instalável, a [marca]-brand. Conduz um fluxo de 3 passos (zip, nome da marca, geração): valida o conteúdo do arquivo, inventaria os logos, extrai os tokens e entrega [marca]-brand.zip pronto para instalar em Configurações. NÃO cria design system do zero: isso é feito antes, no Claude Code, com a vp-design-system. USE ESTA SKILL quando a pessoa digitar /vp-brand-engine, \"start brand engine\", \"generate my brand skill\", \"create a brand skill\", \"turn my design system into a skill\", \"build the [brand]-brand\", \"ativar brand engine\", \"gerar minha brand skill\", \"criar skill de marca\", \"transformar meu design system em skill\", \"montar a [marca]-brand\", ou quando subir um zip de design system pedindo para virar skill."
---

# vp-brand-engine

Transforma o pacote de design system de uma agência numa skill de marca instalável. A pessoa gera o
design system no Claude Code com a `vp-design-system`, sobe o zip aqui, e sai com a `[marca]-brand`
funcionando em qualquer chat.

**Ordem: rode antes a vp-design-system, depois a vp-brand-engine.**

A skill NÃO desenha marca, NÃO escolhe cor e NÃO inventa token. Ela lê o que veio no zip, organiza,
classifica os assets e escreve a skill. Se faltar informação, ela pergunta. Nunca preenche no chute.

A skill gerada é da pessoa que a gerou: sai sem autoria, sem licença e sem marca de terceiros, só com
o nome e a identidade da agência dela.

## Comandos

| Comando (padrão) | Em português | O que faz |
|---|---|---|
| `/vp-brand-engine` ou "start brand engine" | `/vp-brand-engine` ou "ativar brand engine" | Abre o fluxo e pede o zip do design system |
| "generate my brand skill" | "gerar minha brand skill" | O mesmo fluxo, a partir do pedido em texto |
| "build the [brand]-brand" | "montar a [marca]-brand" | O mesmo fluxo, já com o nome da marca |

A skill entende pedidos em inglês e em português e responde no idioma de quem pediu. Os textos
literais abaixo estão em português e saem traduzidos quando a pessoa escreve em inglês.

## Gatilho e abertura

Ativada por `/vp-brand-engine`, **"start brand engine"** ou **"ativar brand engine"**, "generate my brand skill",
"gerar minha brand skill", "criar skill de marca", "montar a [marca]-brand", ou quando o usuário sobe um zip de design system
sem instrução clara (nesse caso, pergunte antes de rodar).

Primeira resposta, nesta ordem exata e sem enrolação:

1. **Título (H1), texto literal:** `# Brand Engine`
2. **Subtítulo literal:** "Sobe o zip do seu design system e me diz o nome da agência. Eu devolvo a sua skill de marca pronta para instalar."
3. **O bloco de requisitos do zip** (abaixo, literal).
4. **Pare e espere o arquivo.** Não peça o nome da marca ainda, não explique o resto do fluxo.

## Passo 1, o zip

Texto literal do bloco de requisitos:

> **O que precisa ter dentro do zip**
>
> - `design-system-spec.md` a spec condensada, com as tabelas de cor, tipografia e layout
> - `design-system.html` o design system navegável, com os tokens de tema e os componentes
> - `images/` a pasta com todos os logos em PNG com canal alpha
>
> Esses três arquivos são gerados no Claude Code com a skill **vp-design-system**. Se você ainda não
> rodou ela, roda primeiro e volta aqui com o zip.

Regras deste passo:

- Aceite também o zip com os arquivos na raiz ou dentro de uma subpasta. O script acha sozinho.
- Aceite nomes com prefixo de outra marca (`acme-design-system-spec.md`, `octane-design-system.html`).
  O script normaliza. Só recuse se faltar de fato o `.md`, o `.html` ou a pasta de imagens.
- Se faltar alguma peça, diga exatamente o que faltou e o que fazer, e espere o zip novo. Não siga
  com o que tem.
- Nunca abra o zip e comece a resumir o conteúdo. O usuário não pediu resumo, pediu skill.

## Passo 2, o nome da marca

Assim que o zip chegar e passar na validação, faça **uma pergunta só**:

> Qual o nome da agência? (ex: acme)

Do nome sai tudo:

| Entrada do usuário | Slug | Nome da skill | Arquivo entregue |
|---|---|---|---|
| acme | `acme` | `acme-brand` | `acme-brand.zip` |
| Octano Motor | `octano-motor` | `octano-motor-brand` | `octano-motor-brand.zip` |
| Programa Nova Rota | `nova-rota` (confirme) | `nova-rota-brand` | `nova-rota-brand.zip` |

Regra do slug: minúsculas, sem acento, espaço vira hífen, nada além de letra, número e hífen. Se o
nome tiver mais de duas palavras, proponha o slug curto e confirme numa linha antes de gerar.

Se o usuário já mandou o nome junto com o zip, não pergunte de novo. Siga direto.

## Passo 3, gerar e entregar

Rode o script e entregue. Sem etapa intermediária, sem prévia, sem pedir aprovação de rascunho.

```bash
python3 scripts/build_brand_skill.py --zip <caminho-do-zip> --nome "<nome da agência>" --slug <slug>
```

O script faz, nesta ordem:

1. Extrai o zip num diretório de trabalho e localiza os três componentes.
2. Valida. Se faltar peça obrigatória, aborta com mensagem clara.
3. Inventaria cada PNG de `images/`: dimensão, canal alpha, luminância média da área opaca e número
   de cores dominantes. Disso sai a classificação em **clara**, **escura**, **colorida** e a
   recomendação de uso por tipo de fundo.
4. Extrai os tokens de cor da spec e os tokens de tema (dark e light) do HTML.
5. Extrai família tipográfica, container, raio e breakpoints.
6. Escreve o `SKILL.md` da marca a partir de `references/template-skill.md`.
7. Copia a spec como `design-system-spec.md` e o HTML como `design-system.html`.
8. Empacota `[slug]-brand.zip` em `/mnt/user-data/outputs/` (ou na pasta passada em `--out`).

Depois que o script rodar, **leia o SKILL.md gerado e revise à mão** antes de entregar:

- Nenhum campo com `[VERIFICAR]` pode sobrar. Se sobrou, abra a spec ou o HTML, resolva e edite.
- Se o script marcou conflito entre spec e HTML, escreva a seção "Conflito conhecido" dizendo qual
  vence: spec ou HTML, com o motivo.
- Confira se a tabela "Qual usar" faz sentido para os assets que realmente vieram. Se a marca não tem
  versão empilhada ou badge, o texto tem que dizer isso com todas as letras.

Entrega final: o zip via `present_files`, mais três linhas dizendo o que foi gerado, quantos assets
entraram e como instalar (Configurações, Skills, subir o zip). Nada de post-âmbulo longo.

## Regras invioláveis

- **Nunca invente cor, fonte, nome de arquivo ou dimensão.** Tudo sai do zip. O que não estiver lá,
  pergunte.
- **Nunca recorte, remonte ou recolora logo.** Se faltar um formato, a skill gerada avisa e pede o
  arquivo.
- **As regras de PDF entram sempre**, idênticas em toda skill gerada. Elas são de engenharia de
  render, não de marca, e valem para qualquer identidade.
- **As regras de carrossel entram sempre**, pelo mesmo motivo.
- Nunca usar travessão. Ponto, vírgula ou dois pontos.
- PT-BR informal e direto, sem clichê de IA.

## Referências

| Arquivo | Quando abrir |
|---|---|
| `references/anatomia.md` | a anatomia obrigatória da skill gerada, seção por seção |
| `references/extracao.md` | como ler spec e HTML, como classificar asset, o que fazer quando o dado não existe |
| `references/template-skill.md` | o template literal do SKILL.md de marca, com os marcadores |

## Checagem antes de entregar

1. O zip gerado abre e tem SKILL.md, design-system-spec.md, design-system.html e images?
2. O front-matter tem `name: [slug]-brand` e uma description que dispara sozinha?
3. Sobrou algum `[VERIFICAR]` no texto?
4. A contagem de assets no texto bate com a contagem real da pasta?
5. As 7 regras de PDF e as regras de carrossel estão presentes e íntegras?
6. Nenhum travessão no arquivo?

Qualquer "não" acima, corrigir antes de entregar.

---

## Autoria

By [@robsonvleite](https://instagram.com/robsonvleite) (Robson V. Leite).

- YouTube: [@robsonvleite](https://youtube.com/@robsonvleite)
- LinkedIn: [robsonvleite](https://linkedin.com/in/robsonvleite)
- Agência de Valor: [agenciadevalor.com](https://agenciadevalor.com)

Parte do [Vibe Project](https://github.com/robsonvleite/vibe-project), by [@robsonvleite](https://instagram.com/robsonvleite). Licença MIT.
