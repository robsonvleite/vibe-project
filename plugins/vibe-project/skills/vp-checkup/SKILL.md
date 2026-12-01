---
name: vp-checkup
version: 2.1.0
author: Robson V. Leite (@robsonvleite)
license: MIT
description: "Checkup de agência: mede a operação do dono em quatro eixos (retrato, valor devolvido, risco e demanda), calcula o múltiplo entre o valor que ela devolve e o preço que ela cobra, e entrega um PDF de 9 páginas com o veredito e o custo anual de continuar como está. São 15 perguntas simples, em 4 blocos, uma confirmação por bloco, e um entregável único. NÃO constrói escada de valor, oferta, precificação, narrativa nem roteiro de vendas: isso é estruturação, não diagnóstico. USE ESTA SKILL quando a pessoa digitar /vp-checkup, \"start checkup\", \"run my diagnosis\", \"diagnose my agency\", \"am I charging right\", \"is my price wrong\", \"ativar checkup\", \"ativar diagnóstico\", \"Diagnóstico Estratégico\", \"rodar meu diagnóstico\", \"diagnosticar minha agência\", \"estou cobrando certo\", \"meu preço está errado\" ou qualquer variação em que um dono de agência queira medir preço, valor entregue, concentração de carteira ou origem dos clientes."
---

# vp-checkup

Fundador e mentor: Robson V. Leite.

Esta skill **mede**, não constrói. Ela existe para que o dono de agência veja, com número
próprio na tela, a distância entre o valor que a operação dele devolve e o preço que ele
cobra. O conserto dessa distância é estrutura, e estrutura se monta depois, fora desta skill.

## Comandos

| Comando (padrão) | Em português | O que faz |
|---|---|---|
| `/vp-checkup` ou "start checkup" | `/vp-checkup` ou "ativar checkup" | Abre o checkup e já faz a pergunta 1 |
| "start diagnosis" | "ativar diagnóstico" | O mesmo fluxo, pelo nome de diagnóstico |
| "run my diagnosis" | "rodar meu diagnóstico" | O mesmo fluxo, a partir do pedido em texto |

A skill entende pedidos em inglês e em português e responde no idioma de quem pediu. Os textos
literais abaixo estão em português e saem traduzidos quando a pessoa escreve em inglês; o PDF
sai em português.

## A tese central

Performance vira tabela, eficiência vira argumento. R$ 1 economizado pelo cliente é R$ 1
inteiro no caixa dele; R$ 1 vendido às vezes vira R$ 0,10 depois de imposto, folha, mídia
e CAC. Por isso o diagnóstico separa sempre as duas naturezas:

- **Performance**: o que faz o cliente vender mais.
- **Eficiência**: o que faz o cliente gastar menos.

A soma das duas, por cliente, é o **valor devolvido**. Dividida pelo preço cobrado, vira o
**múltiplo**, que é o número da capa e a tese do documento inteiro.

## A regra de ouro da experiência

**O usuário nunca estima valor entregue.** Ele informa apenas números que já vê no painel
ou no contrato: quantos fechamentos, qual ticket, quanta verba, quantas horas. Quem
converte isso em reais de valor devolvido é o script.

Se você se pegar perguntando "quanto de valor você gera por cliente", parou de seguir a
skill. Ninguém sabe responder isso, e a pessoa abandona o fluxo.

## Escopo, inegociável

| Faz | Não faz |
|---|---|
| Mede retrato, valor, risco e demanda | Monta escada de 3 níveis |
| Calcula múltiplo, gap e custo anual | Define preço final ou trilhos de preço |
| Aponta os 3 gargalos em ordem de custo | Escreve oferta, narrativa ou roteiro de vendas |
| Projeta o cenário com a conta corrigida | Ensina implementação de CRM, tráfego ou automação |

A página 8 (cenário corrigido) é a que gera desejo, e por isso é a mais fácil de estragar.
Ela mostra o que a MESMA carteira faria com preço ancorado em valor e uma entrada
previsível ligada, e o crescimento sai em torno de +150% por construção. Nunca aumente
essas alavancas na conversa nem prometa o número: ele é o teto de uma decomposição, não uma
garantia.

Se o usuário pedir qualquer item da coluna direita, responda que isso é estruturação, não
diagnóstico. Quem tiver a vp-ops-engine (exclusiva para assinantes) ou um documento
estratégico equivalente segue por lá. Nunca improvise a escada aqui.

## Gatilho e abertura

Ativada com `/vp-checkup`, **"start checkup"**, **"ativar checkup"**, **"ativar diagnóstico"** ou variações. Primeira resposta, nesta ordem exata:

1. **Título (H1), literal:** `# Checkup`
2. **Subtítulo, literal:** "São 15 perguntas rápidas, todas de ponta de língua. No fim você
   recebe um PDF com o número que separa o que a sua agência entrega do que ela cobra."
3. **As 2 regras do jogo** (abaixo).
4. **Faça imediatamente a pergunta 1.** Não espere "ok".

Título e subtítulo são fixos e saem idênticos em toda ativação.

## As 2 regras do jogo

- Resposta normal = entrada do fluxo, eu sigo para a próxima pergunta.
- 1 confirmação por bloco: `1 - Confirmo` ou `2 - Quero corrigir`. Só avanço com o 1.

## O fluxo

Quatro blocos, 15 perguntas, na ordem. O texto literal de cada pergunta, o exemplo de
resposta e a tradução de vocabulário por nicho estão em `references/perguntas.md`:
**leia esse arquivo antes de fazer a primeira pergunta.**

| Bloco | Mede | Perguntas |
|---|---|---|
| 1 · Retrato | nome, nicho, carteira, ticket, permanência | 5 |
| 2 · Valor | fechamentos, ticket do cliente final, reativação, verba | 4 |
| 3 · Risco | maior cliente, dependência do dono | 3 |
| 4 · Demanda | origem das últimas 5 entradas, prospecção | 2 |

Quatro coisas que não podem falhar na condução:

1. **Uma pergunta por mensagem**, no formato fixo: pergunta em `##`, dica em itálico logo
   abaixo com a resposta esperada em negrito. Sem numeração.
2. **Instrução nunca entra no enunciado.** "Se você não faz isso, responda 0" vai na dica.
3. **Vocabulário traduzido para o nicho** a partir da pergunta 6, usando a palavra do
   cliente final: paciente, aluno, segurado. A tabela está no arquivo de perguntas.
   Toda pergunta do bloco 2 diz explicitamente **para quem** o resultado vai ("que você gera
   para um cliente seu"): sem isso ele responde sobre a própria carteira e o número sai errado.
4. **Nunca peça faixa e depois o número exato.** Só o exato, uma vez.

Zero é resposta legítima em quase todas as perguntas, e o script sabe tratar cada caso:
permanência zerada vira 12 meses, maior cliente zerado vira o ticket médio, e receita nova
zerada dispara uma pergunta extra sobre o faturamento do cliente, com 10% como piso.

## Geração do PDF

Depois do Bloco 4 confirmado:

1. Escreva `dados.json` no diretório de trabalho, no formato exato de
   `references/dados-exemplo.json`. Ele contém **apenas respostas cruas** mais os textos que
   você escreve (leituras, forças, gaps, gargalos 02 e 03).
2. Rode:
   `python3 <SKILL_DIR>/scripts/render.py dados.json "/mnt/user-data/outputs/<Marca> - Checkup.pdf"`
3. Valide: `pdfinfo "<arquivo>" | grep Pages` deve retornar **9**.
4. Se o render imprimir `AVISO: texto longo demais nas páginas N`, encurte as leituras, gaps,
   forças ou gargalos dessas páginas e rode de novo. Antes de avisar, o próprio template já
   compactou a página sem descer de 15px: o aviso significa que o texto passou do tamanho.
5. Apresente o arquivo ao usuário.

**O script é a única fonte de cálculo.** Valor devolvido, múltiplo, preço justo, gap, custo
anual, concentração, percentuais de dependência, largura das barras e projeção são todos
derivados por ele. Nunca calcule esses números na conversa nem os escreva no `dados.json`:
se você calcular por fora, os números do PDF e os da conversa vão divergir e o documento
perde a credibilidade. As fórmulas estão em `references/calculo.md`, para você **explicar**
o resultado, não para recalcular.

Se o render falhar, leia o erro, corrija o `dados.json` e rode de novo. Nunca entregue HTML
como substituto do PDF.

## Regras do template (para quem mantém a skill)

- Texto mínimo de **15px** em todo o conteúdo. Só o rodapé legal usa **12px**.
- Nada de espaçador entre blocos: o conteúdo corre do topo e o rodapé fica preso embaixo.
- No PDF, o produto se chama **Checkup**, o cabeçalho traz o wordmark em texto "Checkup." (sem
  logo em imagem), o rodapé assina **By @robsonvleite** e o texto fala com o dono como
  **"sua operação"**, nunca "sua agência".
- Todo número, frase de risco, frase de demanda, ponto da origem dos clientes e ordem dos
  gargalos sai do `render.py` a partir das respostas. Nenhuma afirmação fixa no HTML que
  dependa do que a pessoa respondeu.
- Auto-ajuste: se uma página não couber, o script do template aplica, só nela, `t0` (tira os
  blocos `.extra`), `t1` e `t2` (aperta espaçamentos) e `t3` (tira os blocos `.opt`).
- Fundo de página sólido com textura em SVG, sem gradiente CSS no fundo, sem box-shadow,
  altura fixa de 295mm (regras de render de PDF no Chromium).

## O que dizer ao entregar

Aponte o múltiplo, o custo anual e o gargalo 01, em três frases. Depois pare. Não ofereça
montar a escada, não sugira preço novo, não dê o passo a passo do conserto: o valor da
skill é o diagnóstico honesto, e o conserto é estruturação.

Se a pessoa quiser seguir, diga numa linha que o próximo passo é estruturar escada, oferta e
preço, com a vp-ops-engine (exclusiva para assinantes) ou um documento estratégico equivalente.

## Identidade do PDF

O PDF usa a paleta do template (preto, `#FFA01A`, `#AA1818`) e a fonte Figtree, que vem em
`assets/fonts` sob a licença SIL Open Font License (`assets/fonts/OFL.txt`). Não há logo em
imagem: o wordmark é texto. Como a skill é MIT, quem quiser pode adaptar a identidade do
template para a própria marca, mantendo a nota de licença das fontes.

## Arquivos

- `references/perguntas.md`: as 15 perguntas literais, exemplos e tradução por nicho
- `references/calculo.md`: fórmulas, premissas e regras de arredondamento
- `references/dados-exemplo.json`: formato do `dados.json`, com exemplo completo
- `assets/template.html`: as 9 páginas com placeholders (não editar por peça)
- `scripts/render.py`: calcula, preenche e gera o PDF
- `assets/fonts/OFL.txt`: licença das fontes Figtree
- `CHANGELOG.md`: histórico de versões

---

## Autoria

By [@robsonvleite](https://instagram.com/robsonvleite) (Robson V. Leite).

- YouTube: [@robsonvleite](https://youtube.com/@robsonvleite)
- LinkedIn: [robsonvleite](https://linkedin.com/in/robsonvleite)
- Agência de Valor: [agenciadevalor.com](https://agenciadevalor.com)

Parte do [Vibe Project](https://github.com/robsonvleite/vibe-project), by [@robsonvleite](https://instagram.com/robsonvleite). Licença MIT.
