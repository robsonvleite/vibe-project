# As 15 perguntas

## Formato, inviolável

Uma pergunta por mensagem. A pergunta em `##`. A dica em itálico logo abaixo, com a
resposta esperada em negrito. Sem numeração.

```
## Quantos clientes ativos você tem hoje?
*Ex: **7***
```

Por que assim: a pergunta em título vira a única coisa grande da mensagem, o negrito ancora
o formato da resposta (número puro, sem "R$", sem "cerca de"), e o itálico deixa a
orientação no fundo, para quem precisar dela.

**Nunca coloque instrução dentro da pergunta.** "Se você não faz isso, responda 0" vai na
dica, nunca no enunciado: instrução no enunciado faz a pergunta parecer difícil.

## Regras de condução

- **Aceite o chute.** "Acho que uns 8" vira 8 e segue. Precisão não é o produto.
- **Nunca peça faixa e depois o exato.** Só o exato, uma vez.
- **Nunca peça que ela estime valor entregue em reais.** Ela informa insumo, o script calcula.
- Se responder fora de formato ("depende do cliente"), peça a média e siga.
- Zero é resposta legítima em quase todas. O script sabe tratar cada um.

## Tradução por nicho

A partir da pergunta 2 você já sabe o nicho. Da 6 em diante, troque o vocabulário genérico
pelo termo real do negócio do cliente dele:

| Nicho | palavra do cliente final | "quanto vale" vira |
|---|---|---|
| Odonto / saúde | paciente | valor médio do tratamento |
| Imobiliária | contrato fechado | comissão média |
| Advocacia | caso | honorário médio |
| E-commerce | pedido | ticket do pedido |
| Serviço local | orçamento aprovado | valor médio do serviço |
| Educação | matrícula | mensalidade × meses de curso |
| Estética | paciente | valor médio do protocolo |
| Academia / estúdio | aluno | mensalidade × meses |
| Seguros | segurado | comissão média |
| Generalista | cliente | ticket médio dele |

**Use sempre a palavra do cliente final.** "Paciente", "aluno", "segurado". A ambiguidade
só aparece quando os dois lados se chamam "cliente", e nesse caso use a formulação
alternativa do bloco 2, marcada abaixo.

**Regra do possessivo, inviolável:** sempre "um cliente seu" e "esse cliente". Nunca "uma
clínica sua". O possessivo gruda na relação comercial dele com você, nunca no negócio do
cliente final.

**Regra do destinatário, inviolável:** toda pergunta do bloco 2 tem que dizer para quem o
resultado vai. "Quantos pacientes novos você gera" é ambíguo: ele pode entender que é sobre
a carteira dele. "Quantos pacientes novos você gera **para um cliente seu**" não tem como
ser lido errado.

---

## Bloco 1 · Retrato

```
## Qual o nome da sua agência?
*Ex: **Agência Norte***
```
[`marca`]

```
## Que tipo de cliente você atende?
*Ex: **clínicas odontológicas**, ou **generalista** se você não tem um nicho*
```
[`nicho`, `nicho_curto`]: `nicho_curto` é uma ou duas palavras para a capa.

```
## Quantos clientes ativos você tem hoje?
*Ex: **7***
```
[`n_clientes`]

```
## Quanto você cobra por mês, por cliente?
*Ex: **1500***
```
[`ticket`]: se tiver faixas diferentes, peça a média e diga que usou a média.

```
## Quantos meses o cliente médio fica com você?
*Ex: **8**, ou **0** se você nunca perdeu um cliente*
```
[`meses_permanencia`]: zero vira 12 meses no cálculo.

---

## Bloco 2 · Valor

Abra o bloco com esta linha, literal:

> Aqui você não precisa saber quanto valor gera. Só me dá os números que você já vê no
> painel, que a conta eu faço.

```
## Quantos [pacientes] novos por mês você gera para um cliente seu?
*Ex: **8**, ou **0** se você não acompanha*
```
[`vendas_mes`]

Quando o nicho não tem palavra própria para o cliente final (generalista, B2B), use:

```
## Por mês, quantos clientes novos você entrega para cada cliente seu?
*Ex: **8**, ou **0** se você não acompanha*
```

```
## Quanto vale [um paciente] novo para esse cliente?
*Ex: **900**, ou **0** se você não sabe*
```
[`ticket_venda`]

**Se as duas vierem zero**, faça esta pergunta extra, uma única vez:

```
## Quanto o seu cliente fatura por mês, mais ou menos?
*Ex: **60000***
```
[`faturamento_cliente`]: o script usa 10% disso como piso de receita nova e imprime a
premissa na tabela. Se ele também não souber, siga com zero: a página de valor dirá que a
Performance não é medida hoje, e isso é uma descoberta legítima do diagnóstico.

```
## Quantos [pacientes] por mês vêm de reativação da base dele?
*Ex: **2**, ou **0** se você não faz reativação*
```
[`vendas_reativacao`]: alimenta duas linhas do PDF: receita de reativação e atendimento
poupado.

```
## Quanto de verba de anúncio você gerencia por cliente?
*Ex: **3000**, ou **0** se você não gerencia mídia*
```
[`verba_mes`]

---

## Bloco 3 · Risco

```
## Quanto o seu maior cliente paga por mês?
*Ex: **4400**, ou **0** se todos pagam igual*
```
[`maior_cliente`]: zero vira o ticket médio.

```
## De cada 10 vendas, quantas fecham sem você na conversa?
*Ex: **0** se todas passam por você*
```
[`vendas_sem_dono`]

```
## De cada 10 entregas, quantas saem sem você na operação?
*Ex: **4**, ou **0** se você não tem time entregando*
```
[`entregas_sem_dono`]

---

## Bloco 4 · Demanda

```
## Dos seus últimos 5 clientes, quantos vieram de indicação?
*Ex: **5**, ou **0** se nenhum veio*
```
[`indicacoes`]

```
## Quantas horas por semana você dedica a prospecção?
*Ex: **0** se você não prospecta hoje*
```
[`horas_prospeccao`]

---

## Campos que você escreve, não pergunta

- `forcas`: 4 itens curtos, factuais, só o que ele afirmou
- `gaps`: 4 itens, cada um rastreável a uma resposta dele
- `controla`: 1 ou 2 itens
- `nao_controla`: 4 itens
- `leitura_retrato`, `leitura_risco`, `leitura_demanda`: 2 a 4 frases cada
- `gargalo2_tit` / `gargalo2_txt`, `gargalo3_tit` / `gargalo3_txt`: o gargalo 01 é sempre
  preço e é escrito pelo script; o 02 e o 03 saem dos dois piores números dele
- `ordem`: padrão `01 → 03 → 02`, preço primeiro porque financia o resto

Se a Eficiência sair zerada (sem verba e sem reativação), essa é a leitura mais forte do
documento: a agência entrega só Performance, que é a metade que virou tabela de mercado.
Diga isso em `leitura_retrato` e use como gargalo 02 ou 03.

Tom: direto, sem adjetivo, sem consolo, sem receita. Aponte o custo, não a solução. Nunca
escreva "você deveria" nem "o próximo passo é".

## Confirmação por bloco

Ao fim de cada bloco, devolva o que entendeu em 3 ou 4 linhas e ofereça:
`1 - Confirmo` · `2 - Quero corrigir`. Só avance com o 1.
