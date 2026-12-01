# Relatórios · como comunicar resultado sem gerar pergunta de volta

> Verificado em 18/08/2026 · v1.1 (ampliado em 29/11/2026 com prática de operação) · volatilidade: baixa

Relatório existe para o cliente decidir e confiar, não para provar que a agência trabalhou. Escrever para alguém com 2 minutos, em português direto, sem jargão sem explicação. O relatório não é burocracia: é a prova de que o dinheiro do cliente está trabalhando.

## Report semanal

```
1. RESUMO EXECUTIVO (3 a 4 frases)
   Números-chave da semana contra a anterior (investimento, resultados,
   custo por resultado, receita se houver). O que causou a variação, em
   uma frase, apontando campanha ou criativo específico. Uma coisa que
   foi bem, uma coisa em observação.

2. TABELA DE CAMPANHAS
   Campanha | Investimento | Resultados | Custo/resultado | vs semana anterior
   Ordenada por investimento. Marcar o que variou mais de 20%.

3. CRIATIVOS
   Top 3 da semana e por quê (formato, gancho). O que foi pausado ou
   entra em substituição, com o critério (banda de fadiga).
   Quantos criativos novos subiram na semana vs o piso combinado.

4. PRÓXIMA SEMANA (3 itens, específicos)
   O que sobe, o que se testa, o que se mede. Cada item com dono e data.
```

Regras: número absoluto sempre acompanhado da comparação; nunca celebrar métrica de vaidade (alcance sem resultado); se a semana foi ruim, o relatório diz isso primeiro e traz o plano junto. Quem avisa primeiro controla a narrativa.

## Auditoria de conta

```
1. VEREDITO EM UMA FRASE
   A conta está saudável / recuperável / estruturalmente errada, e o
   principal motivo.

2. SIGNAL (sinal-capi.md)
   CAPI, deduplicação, EMQ, volume do evento de otimização. Nota por item.

3. ESTRUTURA (estrutura-conta.md)
   Campanhas x objetivos, sobreposição de leilão (benchmark first-party),
   estado do Advantage+ por seção, nomenclatura.

4. CRIATIVO (criativo-copy.md)
   Volume semanal vs piso de 8, distribuição de ângulos, fadiga atual,
   taxa de vencedores.

5. LEITURA E METAS
   Modelo de atribuição em uso, coerência da meta com o custo 2026
   (leilão +12%, tributo BR +12,15%), amarração com número de negócio.

6. PLANO
   Ações ranqueadas por impacto x esforço, cada uma com o dado que a
   justifica, dono e prazo.
```

## Números em proposta comercial

- Só entra número com fonte, amostra e período (regra de `benchmarks.md`). Citar a fonte no material.
- O argumento de incrementalidade (Meta subestimado em 1,13x, Google Brand superestimado em 0,30x) é o mais forte disponível para defender verba em Meta; usar com o viés da fonte declarado.
- Meta de custo por resultado em contrato: nunca travada em número absoluto sem cláusula de revisão anual indexada. O leilão sobe ~12% ao ano e o tributo brasileiro existe; contrato que ignora isso quebra a margem de alguém em 12 meses.
- Piso de criativos por semana entra no escopo do contrato com o dado da Motion junto: abaixo de 8/semana a conta depende de sorte, e isso precisa estar escrito.

## Conversas difíceis com dado

- **"O resultado caiu" (mas foi a régua):** explicar a mudança de atribuição de março/2026 com a migração click-through → engage-through, mostrar o número de negócio (CRM) estável, propor padronizar o modelo e registrar no `estado.md` da conta.
- **"Quero cortar Meta e pôr no Google":** tabela de incrementalidade do CTC. Google Brand devolve ~30% do que reporta; Meta devolve 113%.
- **"Por que a verba precisa subir se está tudo igual":** release da Meta (+12% preço por anúncio) + fatura do próprio cliente (tributo). Verba nominal igual em 2026 compra um quarto menos de mídia que em 2025.
- **Antes de ligar atribuição incremental:** avisar que o número vai cair de patamar e o histórico deixa de ser comparável. Essa conversa acontece antes da mudança; depois, vira crise de confiança.

## Relatório só leitura (sob pedido)

Quando a pessoa pede "relatório de [data] até hoje, não mexa na conta": nenhuma chamada de escrita, nem rascunho.

```
PERÍODO: [início] a [ontem] (hoje fica fora: dia em andamento)
GASTO DO MÊS x TETO: [gasto] de [verba do mês] · projeção do mês: [valor] (fórmula em rodada-e-log.md)
VERBAS ATIVAS x TETO DIÁRIO: soma das verbas diárias ligadas [valor] x teto de hoje [valor]
RESULTADO POR CAMPANHA: resultado, custo por resultado, por dia quando pedido
ALERTAS: o que passou de gatilho, rastreamento parado, campanha dependente de 1 anúncio
```

## Feedback curto da rodada (para o gestor ou o dono)

Cinco linhas, em mensagem de celular: gasto (dia e mês contra o teto), resultados por campanha, o que mudou e por quê, alertas, próxima rodada. Sem dado pessoal de lead (nome, telefone, e-mail), sem jargão e sem travessão.
