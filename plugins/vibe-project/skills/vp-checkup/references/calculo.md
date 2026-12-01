# A conta

Tudo aqui é executado por `scripts/render.py`. Este arquivo existe para você **explicar** o
resultado ao usuário e auditar se um número parecer estranho. Não recalcule à mão.

## O que vira o quê

| Linha do PDF | Vem de |
|---|---|
| Performance · Receita nova gerada | fechamentos/mês × ticket do cliente final |
| Performance · Recuperação de base | fechamentos de reativação × ticket do cliente final |
| Eficiência · Verba que parou de queimar | verba gerenciada × 10% |
| Eficiência · Atendimento poupado | fechamentos reativados × 2 h × R$ 25 |
| Concentração | maior cliente ÷ (clientes × ticket) |
| Vendas que passam pelo dono | (10 − vendas sem você) × 10% |
| Entregas que passam pelo dono | (10 − entregas sem você) × 10% |
| Previsibilidade de entrada | (5 − indicações) / 5 |
| LTV | ticket × meses de permanência |

Linha que der zero **some da tabela**. Quem não gerencia mídia não vê uma linha vazia.

## Fórmulas

```
valor_por_cliente = soma(performance) + soma(eficiencia)
valor_mes         = valor_por_cliente × n_clientes
faturamento_mes   = ticket × n_clientes
multiplo          = valor_por_cliente ÷ ticket

preco_justo       = arredonda(valor_por_cliente ÷ 3, para múltiplo de 50)
gap_mes           = (preco_justo − ticket) × n_clientes     [mínimo zero]
custo_ano         = gap_mes × 12
```

## As três premissas

São os únicos números que o usuário não informa, e por isso ficam impressos em letra
pequena na página de valor. Documento com premissa escondida não sobrevive a
questionamento.

| Constante | Valor | Onde muda |
|---|---|---|
| `ANCORA` | 3,0 | régua conservadora de preço justo |
| `PISO_REPRECIFICACAO` | 1,5x | o cenário corrigido nunca cobra menos que hoje |
| `FATIA_NOVOS` | 40% | entradas por canal ativo em 12 meses, sobre a carteira |
| `CUSTO_HORA` | R$ 25 | custo/hora de equipe do cliente |
| `DESPERDICIO` | 10% | fatia da verba que parava de queimar |
| `ATEND_POR_FECHAMENTO` | 2 h | atendimento poupado por fechamento reativado |
| `PISO_RECEITA` | 10% | piso de receita nova sobre o faturamento do cliente |
| `PERMANENCIA_PADRAO` | 12 meses | usado quando ele nunca perdeu cliente |

Todas no topo do `render.py`. As duas últimas são deliberadamente baixas: o gap real quase
sempre é maior que o calculado, e um número que o usuário considera exagerado destrói a
credibilidade do documento inteiro.

**A âncora tem que bater com a régua da estruturação que vier depois.** Se mudar lá, mude
aqui na mesma versão, ou a pessoa chega na estruturação e vê um preço justo diferente do
que o diagnóstico prometeu.

## O cenário corrigido

```
ticket_alvo = maior(preco_justo, ticket × 1,5)
novos_12    = maior(5, n_clientes × 40%)
novos_6     = maior(2, novos_12 × 40%)

M0  = faturamento atual
M3  = ticket_alvo × n_clientes                  (só reprecificar a base)
M6  = ticket_alvo × (n_clientes + novos_6)
M12 = ticket_alvo × (n_clientes + novos_12)

ganho_mes      = (ticket_alvo − ticket) × n_clientes
nao_entra_ano  = (M12 − M0) × 12
```

**O piso de 1,5x existe por segurança lógica.** Quando a agência não mede o valor que
entrega, o múltiplo desaba e a âncora sozinha mandaria BAIXAR o preço, o que é absurdo e
destrói o documento. O piso garante que o cenário corrigido nunca cobre menos que hoje.

**Por construção a projeção cresce pelo menos 100%.** Com `ticket_alvo ≥ 1,5 × ticket` e
`novos_12 ≥ 40%` da carteira, o M12 fica em torno de 2,1x o faturamento atual mesmo na
carteira grande. Isso não é otimismo: é a decomposição de duas alavancas que o documento
nomeia (preço e demanda), com as entradas novas deliberadamente modestas.

O número grande do veredito deixou de ser o gap de preço e passou a ser **o que deixa de
entrar em 12 meses** no cenário corrigido. É custo de oportunidade, e o rótulo na página
diz exatamente isso.

## Regras de arredondamento

- Reais: inteiros, milhar com ponto.
- `preco_justo`: múltiplo de 50.
- Múltiplo: uma casa na capa (`4,1x`), duas na página de valor (`4,10x`).
- Projeção: milhares com uma casa (`R$ 26,3k`).

## Os dois regimes do gargalo 01

| Situação | Título do gargalo | O que o texto diz |
|---|---|---|
| `preco_justo > ticket` | Preço desancorado do valor | você devolve X e cobra Y, o preço justo é Z |
| `preco_justo ≤ ticket` | Valor entregue sem prova | não é que a entrega valha pouco, é que ela não é medida |

O segundo regime é o mais comum em agência que não acompanha indicador do cliente. Nele o
diagnóstico não manda baixar preço: aponta que não existe número na mesa para defender o
preço atual, e o cenário corrigido parte do piso de 1,5x.

## Quando a Eficiência sai zerada

Sem verba gerenciada e sem reativação, a tabela de Eficiência fica vazia. Isso não é falha
do cálculo: é o achado. A agência entrega só Performance, que é exatamente a metade que
virou tabela de mercado. Use isso na leitura, não tente preencher.

## Quando o múltiplo vem baixo

Se `multiplo < 3`, o gap fica zero ou perto disso e o gargalo 01 muda de natureza: o
problema deixa de ser preço e passa a ser **valor entregue insuficiente para o preço
cobrado**. Nesse caso, reescreva `gargalo2_tit` e `gargalo3_tit` para refletir isso e
ajuste as leituras. Não force o discurso de subprecificação: a honestidade do diagnóstico
é o produto inteiro.

## Se ele contestar um número

Recalcule com o número dele, ali mesmo, e mostre que o veredito não muda. Isso costuma
convencer mais do que o número original.
