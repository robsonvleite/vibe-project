---
name: vp-call
version: 1.1.0
description: "Reuniões de quem orquestra um time de agentes (o CTO) com os Heads de cada projeto: daily, weekly, monthly e quarterly. Coleta o status de cada Head num formato fixo, separa o que é decisão do dono, faz uma pergunta por vez e só anota, depois repassa as decisões, cobra entrega testada no caminho real e fecha com relatório curto. Weekly com placar por projeto (entrada x resultado) e compromissos; monthly com o resumo do mês; quarterly com as prioridades do trimestre. Lê na hora quem são os Heads, as regras e as fontes de dados no CLAUDE.md, no plan.md e na memória. USE ESTA SKILL quando digitarem /vp-call, \"daily\", \"weekly\", \"monthly\", \"quarterly\", \"daily meeting\", \"team call\", \"reunião do dia\", \"reunião da semana\", \"call com os Heads\", e na primeira mensagem do dia de quem orquestra, se ainda não existe o arquivo de decisões de hoje."
---

# vp-call · reuniões com os Heads

Para quem orquestra um time de agentes: um agente central (aqui chamado de **CTO**) fala com os **Heads**
(um por projeto), e cada Head fala com os agentes do seu projeto. O **dono** (a pessoa) fala com o CTO.

Comandos: `/vp-call` (decide pela data), `/vp-call daily`, `weekly`, `monthly`, `quarterly`.
Em português: `/vp-call diaria`, `semanal`, `mensal`, `trimestral`. Responda no idioma de quem pediu.

## 0. Ler o contexto antes de tudo

Nada específico do time vem escrito nesta skill. Leia na hora, nesta ordem:

1. **CLAUDE.md** global e o do projeto (ou AGENTS.md): quem são os Heads e os projetos, a hierarquia, as
   regras do dono (o que precisa de ok dele, limites de gasto, regras de envio, quem trabalha para quem).
2. **plan.md** da raiz: Fila de pedidos, bloco Retomada, pendências.
3. **Memória do projeto** (o índice de memórias e os arquivos que ele aponta): preferências e correções do dono.
4. **Fontes de dados** que esses arquivos indicarem (CRM, financeiro, cobrança, painéis via MCP).

Regra do contexto vale acima do padrão desta skill. Se não achar a lista de Heads, pergunte ao dono uma
vez e sugira gravar no CLAUDE.md.

## Qual reunião

Hoje (data local, nunca `toISOString()`) define o pacote:

| Dia | Reuniões |
|---|---|
| Todo dia | Daily |
| Segunda-feira | Daily + Weekly |
| Dia 1 do mês | Daily + Monthly |
| Dia 1 de jan, abr, jul, out | Daily + Monthly + Quarterly |

Se cair junto, roda todas numa coleta só e numa rodada só.

**Primeira mensagem do dia:** se não existe `docs/decisoes-AAAA-MM-DD.md` de hoje na raiz, a daily vem antes
de qualquer outra coisa. Diga isso numa linha e comece a coleta. O pedido que chegou junto entra na Fila do
`plan.md`, sem se perder.

## Daily

**1. Coleta.** Um recado a cada Head, com este formato fixo de resposta:

```text
Feito ontem: <item> · prova: <commit, print, link>
Hoje: <item>
Travado: <item> · por quê: <motivo>
Decisões para o dono: <pergunta> · recomendo: <opção> · por quê: <uma linha>
```

Junte as pendências da última daily: linhas sem resposta do arquivo de decisões anterior. Head que não
respondeu é cobrado uma vez e, sem resposta, entra no relatório como "sem retorno".

**2. Triagem.** Sobe ao dono só o que é decisão dele: dinheiro, envio para aprovação de terceiros (Meta,
Google, lojas), disparo em massa, apagar, coisa irreversível, rumo do negócio, e o que o CLAUDE.md disser
que é dele. O resto volta ao Head para ele decidir. Ordem: o que traz dinheiro primeiro, depois o que
destrava mais gente.

**3. Rodada.** Uma pergunta por vez, cada uma com contexto curto (2 a 3 linhas) e a recomendação. Não
executa nada durante a rodada: só anota em `docs/decisoes-AAAA-MM-DD.md`, no formato de
[references/decisoes-modelo.md](references/decisoes-modelo.md). Pergunta adiada ou travada vai para o fim
da rodada, sem perder o lugar no arquivo. Se recados de agentes soterrarem uma pergunta, mande a pergunta
inteira de novo.

**4. Execução.** Acabada a rodada, repasse cada decisão ao Head dono, com o recado inteiro e a frase
"<dono> autorizou X em DD/MM" (vale só para o X escrito). Acompanhe e cobre. Entregue só conta com teste
no caminho real (mesma tela, mesmo botão, produção, mesma conta) e print conferido pelo CTO. Teste por
atalho (script, outro token, ambiente local) acha a causa, não prova a entrega.

**5. Fechamento.** Relatório curto ao dono:

```text
Feito: <item> · prova: <commit, print>
Travado: <item> · por quê
Próximo: <item> · dono
```

Dúvida nova vira pendência da próxima daily. Atualize o `plan.md` (Fila e Retomada) no mesmo turno.

## Weekly (segunda de manhã)

Modelo do placar em [references/weekly.md](references/weekly.md).

- **Placar fixo por projeto:** 5 a 12 números, cada um com dono e meta, marcado dentro ou fora.
- **Entrada x resultado:** entrada é o que o time controla (leads, calls, demos, propostas, apps e lojas no
  ar, entregas); resultado é receita, recorrência, caixa. Confira se a entrada mexeu no resultado; a que
  não mexe sai do placar.
- **Ponteiros da semana:** o que trouxe dinheiro ou avanço de verdade.
- **Número fora da meta não se discute no relatório:** vira pergunta da rodada (identificar, discutir,
  resolver).
- **Compromissos:** cada Head diz o que cumpriu do prometido e assume de 1 a 3 compromissos da semana que
  mexem num ponteiro. A próxima weekly cobra.

## Monthly (dia 1)

- Resumo do mês por projeto: receita, entregas, meta x realizado, decisões tomadas.
- O que parar de fazer.
- Prioridades do mês seguinte.
- Avanço nas prioridades do trimestre (dentro ou fora do ritmo).

## Quarterly (dia 1 de jan, abr, jul, out)

- Revisão das prioridades do trimestre que acabou: feita ou não feita, sem meio-termo.
- De 3 a 7 prioridades para os próximos 3 meses, de 1 a 3 por Head, cada uma com dono e critério de
  pronto. O dono aprova a lista.

## Números

Fontes: `plan.md` de cada projeto, `git log` e a fonte de dados de vocês, indicada no CLAUDE.md. **Nunca
inventar número:** sem fonte, escreva "sem dado" e diga de onde ele deveria vir.

## Padrões (o CLAUDE.md pode trocar)

- Uma pergunta por vez ao dono; pergunta soterrada vai inteira de novo.
- Dinheiro, disparo em massa, apagar e envio a terceiros só com o ok escrito do dono.
- Mais de 3 subagentes ou mais de 10 minutos de trabalho: avisar antes, com a opção barata.

## Lembrete automático (opcional)

Um hook `SessionStart` pode lembrar o CTO de abrir a daily. Está em
[references/hook-proposta.md](references/hook-proposta.md). Só se instala com o ok do dono; a skill nunca
mexe em `settings.json` sozinha.

## Método

EOS Level 10 (eosworldwide.com/level-10-meeting), Amazon WBR
(commoncog.com/the-amazon-weekly-business-review), 4DX Disciplina 4
(franklincovey.com/the-4-disciplines/discipline-4-accountability).
