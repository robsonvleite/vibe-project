# Leitura de resultado e diagnóstico · sintoma, causa, ação

> Verificado em 18/08/2026 · v1.1 (ampliado em 29/11/2026 com prática de operação) · volatilidade: média

Toda leitura termina numa decisão. As árvores abaixo existem para que dois gestores diferentes cheguem à mesma conclusão olhando os mesmos dados.

## Antes de qualquer diagnóstico: cheque a régua

1. **O modelo de atribuição mudou?** Desde 03/03/2026 parte das conversões migrou de click-through para engage-through. Quem lê só click-through vê queda que não existe. Padronize o modelo por cliente e registre no `estado.md` da conta.
2. **O sinal está limpo?** Rodar o diagnóstico rápido de `sinal-capi.md` antes de culpar criativo ou público.
3. **A comparação é justa?** Nunca comparar contas com modelos de atribuição diferentes na mesma tabela. Nunca comparar CPA de eventos de otimização diferentes. Nunca rodar teste A/B entre conjuntos com atribuições diferentes.

## Árvore 1 · "O resultado caiu"

```
CPL/CPA subiu
├── CPM subiu junto?
│   ├── Sim, em todas as campanhas → inflação de leilão ou sazonalidade.
│   │   Checar release da Meta e datas comerciais. Ação: revisar meta com o
│   │   cliente com dado na mão, não "otimizar" o inevitável.
│   ├── Sim, só numa campanha + frequência subindo → saturação de público.
│   │   Ação: criativo novo (ângulo novo, não versão), não público novo.
│   └── Sim, só numa campanha + frequência estável → pressão competitiva ou
│       qualidade de anúncio caindo. Ação: rodar auction ranking benchmark;
│       se qualidade caiu, o problema é a peça.
├── CPM estável mas CTR caiu → fadiga de criativo. Ver bandas abaixo.
├── CTR ok mas conversão da página caiu → o problema é pós-clique.
│   Em 2026 esse é o caso mais comum: no dado público mais recente de lead
│   gen, CPC subiu 2% e CPL subiu 21% no ano; a diferença veio da conversão
│   de página, que caiu 11%. Ação: hora de gestor vai para página e
│   formulário, não para lance.
└── Tudo estável mas o número do Gerenciador caiu → suspeitar de régua:
    atribuição, deduplicação, integração quebrada. Ver sinal-capi.md.
```

## Árvore 2 · Fadiga de criativo (bandas de decisão)

| Estado | Critério | Ação |
|---|---|---|
| Urgente | CTR caiu mais de 20% do pico E frequência acima de 3,0 | Substituir agora. Pausar o anúncio (no modo combinado da conta: propor ou executar) e acionar brief novo |
| Atenção | CTR caiu 10 a 20% do pico OU frequência entre 2,0 e 3,0 | Planejar substituição na próxima leva semanal |
| Saudável | CTR estável ou subindo, frequência abaixo de 2,0 | Manter. Se for vencedor, iterar ângulo |

Frequência de referência por objetivo: prospecção acima de 2,0 é alerta e acima de 3,0 é crítico; remarketing tolera até 4,0 (alerta) e 6,0 (crítico). A média móvel de 7 dias importa mais que o acumulado: pico de frequência nos últimos 3 dias prevê a queda de amanhã.

## Árvore 3 · Matar, manter ou escalar um anúncio

Pré-condição: o anúncio gastou o suficiente para ser julgado (referência: o teto de corte do `estado.md`, ponto de partida 1,5x a 2x o CPA alvo para lead e 3x em evento raro, nunca antes do gasto mínimo de proteção da peça nova, e nunca antes de 2.000 exibições e 24 horas no ar). Em verba pequena, o anúncio se julga pelo evento intermediário e o evento raro só no nível da campanha, em 7 a 14 dias.

```
├── Gastou o teto de corte sem conversão → matar (pausar), registrar o ângulo
│   testado para não repetir.
├── CPA dentro do alvo e estável há 7+ dias → vencedor. Iterar: 2 a 3
│   variações do mesmo ângulo na próxima leva. Escalar orçamento da campanha
│   até 30% por vez, ideal 20% (acima disso reseta aprendizado), 1 vez
│   por dia. Gatilhos e opção conservadora em rodada-e-log.md.
├── CPA no limite, CTR bom → problema pós-clique ou de oferta. Testar página
│   antes de matar a peça.
└── Volume baixo demais para julgar → deixar rodar até o critério de gasto.
    Não decidir por ansiedade.
```

## Árvore 4 · Anomalia de CPM

Comparar o CPM atual contra a média móvel de 14 dias da própria conta (nunca contra "média de mercado" sem fonte). Alta acima de 20% é anomalia. Severidade: menor (até 25%), maior (25 a 50%), crítica (acima de 50%). Causas prováveis em ordem de frequência: saturação (frequência sobe junto), queda de qualidade de anúncio, pressão competitiva sazonal, público estreito demais. Q4 roda 30 a 50% acima da linha de base; não tratar sazonalidade como problema da conta.

## Rotinas de leitura

- **Semanal:** fadiga (árvore 2) em todos os anúncios ativos; decisão matar/manter/escalar (árvore 3); um teste de página a cada 15 dias por conta.
- **Mensal:** `ads_insights_industry_benchmark` e `ads_insights_auction_ranking_benchmarks` em toda conta. Conta fora do benchmark de pares entra em plano de recuperação com hipótese escrita.
- **Ao escalar verba:** rodar fadiga no dia seguinte. Gasto maior queima criativo mais rápido.

## O que não fazer

- Não "otimizar" mexendo em 3 coisas ao mesmo tempo. Uma mudança por hipótese, com data de leitura.
- Não pausar campanha inteira por pânico de 1 dia ruim. Janela mínima de leitura: 3 a 7 dias, conforme o volume.
- Não concluir causa sem evidência. Toda causa apontada vem com o dado que a sustenta na mesma frase.

## Árvore 5 · Queda em três camadas (o pedido "o custo subiu, onde quebrou?")

Antes de culpar criativo ou público, olhe **o que mudou na conta e no site** nos últimos 7 dias: histórico de atividade da conta (quem mexeu, em quê, quando) e qualquer troca de página, formulário ou integração. Metade das quedas tem causa com data marcada.

Depois, separe a queda em três camadas, cada uma com o número da semana contra a anterior:

| Camada | Números | Se quebrou aqui |
|---|---|---|
| Entrega | CPM, alcance, frequência | Leilão, saturação ou sazonalidade (árvores 1 e 4) |
| Clique | CTR, CPC | Criativo cansado ou fraco (árvore 2) |
| Conversão | Taxa da página ou do formulário, evento chegando | Pós-clique ou rastreamento (`sinal-capi.md`) |

A resposta aponta **uma** camada como a principal, com o número que prova, e diz o que medir para confirmar. "Um pouco de tudo" não é diagnóstico.

## Evento raro: julgue em janela fechada

Venda, reunião e lead qualificado são eventos raros. Nunca julgue pelo dia de hoje (dia em andamento) nem por um dia só. A régua é **7 dias fechados** (de ontem para trás) com um gasto mínimo definido no `estado.md` da conta. Abaixo do gasto mínimo, a decisão é "ainda não dá para julgar".

## Correlação não é causa

Uma regra só vira regra depois de validada na própria conta. O resto entra no log como "a testar", com a data em que vai ser conferido. Exemplo de hipótese "a testar": imagem estática perde entrega quando divide o conjunto com um vídeo vencedor.
