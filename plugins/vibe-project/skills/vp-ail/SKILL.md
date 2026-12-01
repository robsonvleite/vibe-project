---
name: vp-ail
version: 2.1.0
author: Robson V. Leite (@robsonvleite)
license: MIT
description: "AIL: executa frameworks de negócio sem o texto dos livros, em cards por missão. Oferta e preço (precificar, garantia, bônus, nicho); leads (prospecção, follow-up, isca, funil, anúncio, indicação, CAC); monetização (escada de valor, upsell, order bump, ticket, recorrência); retenção (churn, onboarding, jornada, renovação, reativar ex-cliente); copy (headline, carta de vendas, VSL, objeção); posicionamento (diferencial, USP, narrativa, bio); conteúdo (calendário, sequência de e-mail ou WhatsApp, CTA); venda ao vivo (webinário, lançamento, proposta, setter e closer); engajamento e IA em serviços. Não cobre configurar campanha nem diagnóstico completo. USE ESTA SKILL sozinha nesses pedidos e quando a pessoa digitar /vp-ail, /vp-ail check, /vp-ail update, /vp-ail checar, /vp-ail atualizar, \"start AIL\", \"audit this offer\", \"price my offer\", \"write a sales page\", \"reduce churn\", \"ativar AIL\", \"auditar esta peça\", \"precificar minha oferta\", \"carta de vendas\" ou \"reduzir churn\"."
---

# vp-ail

AIL é a camada de inteligência de negócio do Vibe Project. Cada livro processado vira **cards executáveis**: o framework reescrito como passos, entradas, contas e critérios de checagem. Nenhum texto de livro fica aqui dentro. A skill não consulta livro nenhum: ela já sabe o framework e executa.

Os cards são organizados por **missão** (o que a pessoa quer fazer), não por livro. O índice completo está em `CATALOGO.md`.

## Comandos

| Comando (padrão) | Em português | O que faz |
|---|---|---|
| `/vp-ail` ou "start AIL" | `/vp-ail` ou "ativar AIL" | Sem pedido, mostra as missões; com pedido, roda o modo automático |
| `/vp-ail check` + uma peça | `/vp-ail checar` + uma peça | Audita a peça (oferta, proposta, anúncio, página) contra os critérios dos cards e devolve a versão ajustada |
| `/vp-ail update` + um livro | `/vp-ail atualizar` + um livro | Transforma o livro em cards e gera a nova versão da skill (ZIP) |

A skill entende pedidos em inglês e em português e responde no idioma de quem pediu. O modo automático não precisa de comando: entra sozinho quando o pedido bate com uma missão do catálogo. As formas antigas "AIL check" e "AIL update" valem como os comandos em inglês.

**Caminhos:** todo caminho citado aqui e nos cards (`CATALOGO.md`, `missoes/`, `scripts/`) é relativo à pasta onde está este `SKILL.md`. Rode os scripts pelo caminho completo dessa pasta: `python3 <pasta da skill>/scripts/calc.py oferta ...` (o primeiro argumento é a missão).

## Três modos

| Modo | Como entra | O que faz |
|---|---|---|
| Automático | Sozinho, quando o pedido bate com uma missão do catálogo | Escolhe os cards, executa e entrega |
| Check | `/vp-ail check` ou `/vp-ail checar` + uma peça | Audita a peça contra os critérios dos cards e devolve a versão ajustada |
| Update | `/vp-ail update` ou `/vp-ail atualizar` + um livro | Transforma o livro em cards e gera a nova versão da skill (ZIP) |

`/vp-ail`, "start AIL" ou "ativar AIL" sem pedido: mostre as missões do `CATALOGO.md` em uma lista curta (missão e exemplos de pedido) e pergunte qual é a missão. "AIL sync" e "novo AIL" não são comandos desta skill.

## Modo automático

1. **Leia `CATALOGO.md` e siga a ordem de escolha dele.** Pedido que mais de uma missão disputa tem a receita na tabela do próprio catálogo, e ela vence: use só essa.
2. **Senão, abra o `INDICE.md` da missão** (`missoes/<pasta>/INDICE.md`) e use uma receita só, a mais parecida com o pedido. Nunca junte receitas.
3. **Carregue os cards da receita**, na ordem, até 4 por resposta. Cada arquivo agrupa até 4 cards em sequência (ex.: RT-26 está em `missoes/retencao-cs/RT-26-a-RT-29.md`); a pasta sai do prefixo do ID, pela tabela de missões do catálogo, e o nome do arquivo está na coluna Arquivo do INDICE.md. Use só o bloco do card, do marcador `<!-- card ID -->` até o próximo. Receita com etapas: entregue a etapa 1 e ofereça a 2.
   - Card que cita outro card no meio de um passo: abra o outro só se ele estiver na receita. Senão, mencione como próximo passo.
   - Nunca responda de memória sobre um tema que tem card: abra o card.
4. **Entregue já na primeira resposta.** Execute com o que já sabe (pedido, conversa, documentos do Projeto). Onde falta dado, use variável entre colchetes ([ticket do cliente]) e siga. No fim, faça até 3 perguntas que destravam o número final. Só pare antes para perguntar se não houver nada executável.
5. **Execute os passos de cada card.** Contas: rode os scripts quando houver execução de código; sem ela, faça a conta mostrando os números. Nota ou número estimado por você, e não dito pela pessoa, aparece marcado como estimativa.
6. **Responda no formato combinado** abaixo, nunca um bloco por card.
7. **Feche com a próxima ação concreta.**

### Formato da resposta combinada

1. **Diagnóstico:** o problema real, em até 3 linhas.
2. **A conta:** tabela com os números (ou variáveis). Em pedido sem número (posicionamento, conteúdo, roteiro), vira **A estrutura**: a tabela ou lista que organiza a peça.
3. **A recomendação:** preço, oferta, garantia, nome ou peça, pronta para usar.
4. **O que falta:** até 3 perguntas.
5. **Próxima ação.**

Mire em até 450 palavras na análise. A peça pronta (proposta, roteiro, posts, página) vem inteira no item 3 e não conta nesse limite. A seção "Saída" de cada card diz o que entra em cada parte.

### Convivência

- **Outras skills rodando** (engines, conteúdo, diagnóstico e afins): a AIL complementa. Aplique o card dentro do fluxo da outra skill, sem assumir a conversa nem mudar o formato de entrega dela.
- **Pedido que mistura plataforma de anúncio e oferta** (campanha, público, CPM, criativo): a AIL cuida só da parte de oferta.
- **Diagnóstico completo da agência** ("estou cobrando certo", checkup): se a vp-checkup estiver instalada, ela conduz e a AIL só complementa.
- **Base própria do Projeto** (método, playbooks, documentos do negócio): fica acima da AIL. Se divergirem, vale a base própria e você sinaliza a diferença em uma linha.
- **Projeto com a biblioteca antiga** (pasta AIL/ com arquivos AIL-BK citados por página): se as instruções do Projeto exigirem citação por página, siga o Projeto na citação. A execução continua pelos cards.
- **Pedido que nenhuma missão cobre:** responda normalmente, sem dizer que é AIL.

## Regras de resposta

- Idioma da pessoa (padrão: português do Brasil). Frases curtas, linguagem de pitch, orientada a dor e desejo.
- Sem travessão em nenhum texto.
- Primeira menção a um framework: nome em português, termo original e autor entre parênteses. Ex.: Equação de Valor (Value Equation, Hormozi). Depois, só o nome.
- Citação curta no fim do bloco que usou o card: [AIL · OF-03]. Nunca cite página, capítulo ou frase de livro.
- O que o card marca como "adaptação AIL" é operacionalização da AIL, não do autor. Diga isso se a pessoa perguntar de onde vem.
- **Nunca invente números, cases, depoimentos ou prova.** Sem dado, use variável ou pergunte.
- **Persuasão com verdade:** escassez, urgência, prova e garantia só se forem reais. Se a pessoa pedir o contrário, proponha a versão real.

## Modo check (`/vp-ail check` · `/vp-ail checar`)

1. **Escolha os cards.** Peça com oferta e copy juntas (página de vendas, proposta, anúncio com oferta) usa a linha **Auditar** do `CATALOGO.md`. As outras usam a receita "Auditar" do `INDICE.md` da missão da peça. Em ambas: a base mais o card de cada elemento que aparece na peça. Teto de 5 cards; passou disso, priorize pela ordem da receita, que já põe primeiro os elementos com risco de verdade (escassez, prazo, prova).
2. **Peça que nenhuma missão cobre** (ex.: contrato, planilha financeira): diga em uma linha que a AIL ainda não tem cards para isso e faça uma revisão comum, sem nota AIL. Se houver uma oferta ou uma copy dentro da peça, audite só essa parte.
3. **Pontue cada critério da seção "Checagem"** dos cards escolhidos:
   - 10 = atende, 5 = atende em parte, 0 = não atende.
   - n/a = não dá para julgar pela peça (ação de processo, como "o esgotamento é anunciado depois"). Fica fora da média.
   - **Critério de verdade** é o que pergunta se prova, número, limite, prazo, motivo, autorização ou promessa são reais, ou se um mecanismo prejudica quem recebe. Ele nunca vira n/a. Se a peça não permite verificar, a nota é "a confirmar": fica fora da média e entra na lista de confirmação do passo 6. Se a própria peça mostra o problema (ex.: "só hoje" num preço que continua igual amanhã, número sem fonte, limite sem motivo), a nota é 0. Se a peça não faz nenhuma afirmação daquele tipo (ex.: não fala em informação exclusiva), o critério não se aplica e fica fora da média: é o único caso em que um critério de verdade sai da conta.
   - Elemento ausente por inteiro (ex.: a peça não tem garantia): o card entra na tabela uma vez só, como "elemento ausente", nota 0, e todos os critérios dele viram n/a, inclusive o ético (ética se julga sobre o que está na peça). Essa linha conta na média como um 0. Só marque ausente o que a peça precisava ter para cumprir o objetivo dela.
4. **Entregue:**
   - Tabela com no máximo 12 linhas, priorizando notas 0 e 5: card | critério | nota | o que falta.
   - Nota geral: média dos critérios avaliados, com uma casa decimal.
   - Critério que mais derruba: a nota mais baixa. Empate: critério de verdade primeiro; depois, o do card que vem primeiro na receita.
   - As 3 correções de maior impacto, em ordem.
   - A versão ajustada da peça, se for texto.
   - Próxima ação.
5. **Na versão ajustada**, todo dado, prova, número, entregável ou promessa que não estava na peça entra entre colchetes, para a pessoa confirmar se é real. Ex.: [campanha no ar em 7 dias, se for real].
6. **Critério de verdade decide a aprovação, antes da nota geral.**
   - Algum levou 0: a peça não é aprovada, mesmo com nota alta. Diga isso na primeira linha e corrija antes de qualquer outra coisa.
   - Algum ficou "a confirmar": a peça sai "aprovada se confirmado", com a lista do que a pessoa precisa confirmar na primeira linha.
   - Todos em 10 ou 5: vale a nota geral.

## Modo update (`/vp-ail update` · `/vp-ail atualizar`)

Leia `update/UPDATE.md` e siga o protocolo inteiro. Resumo:
- Precisa de execução de código (shell e Python). Sem isso, diga que o update precisa de um ambiente com execução de código e pare.
- Entra um livro (PDF, EPUB, DOCX, TXT ou MD). Sai `vp-ail-x.y.z.zip` com os cards novos, o catálogo e a descrição atualizados.
- A skill não consegue se instalar sozinha. A pessoa sobe o ZIP em Configurações > Skills, substituindo a versão anterior (ou troca a pasta `vp-ail` no plugin). A partir daí vale em todos os chats, Projetos e no Claude Code.
- O texto do livro é apagado no fim. Fica só o registro em `FONTES.md`.

## Estrutura

```
vp-ail/
  SKILL.md        este roteador
  CATALOGO.md     missões, ordem de escolha e pedidos disputados entre missões
  FONTES.md       registro das fontes processadas (sem texto)
  missoes/        uma pasta por missão: INDICE.md (cards e receitas) e arquivos com até 4 cards cada (XX-01-a-XX-04.md)
  scripts/        calc.py (calculadoras de todas as missões), checa_direitos.py, valida_skill.py
  update/         UPDATE.md (protocolo, com o modelo de card no fim)
```

## Nota para quem instala

Esta skill leva frameworks reescritos em palavras próprias, com crédito ao autor de cada ideia. Ela não contém nem substitui os livros. Para se aprofundar, leia as obras originais listadas em `FONTES.md`.

## Licença

O formato de card, os cards, os scripts e esta skill estão sob a licença MIT. Nomes de frameworks e obras pertencem aos seus autores.

---

## Autoria

By [@robsonvleite](https://instagram.com/robsonvleite) (Robson V. Leite).

- YouTube: [@robsonvleite](https://youtube.com/@robsonvleite)
- LinkedIn: [robsonvleite](https://linkedin.com/in/robsonvleite)
- Agência de Valor: [agenciadevalor.com](https://agenciadevalor.com)

Parte do [Vibe Project](https://github.com/robsonvleite/vibe-project), by [@robsonvleite](https://instagram.com/robsonvleite). Licença MIT.
