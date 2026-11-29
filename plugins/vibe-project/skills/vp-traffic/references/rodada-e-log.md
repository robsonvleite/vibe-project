# Rodada e log · o ciclo que opera a conta sem perder memória

> Verificado em 29/11/2026 · v1.2 · volatilidade: baixa (é método de operação, muda quando a operação mudar)

A rodada é o ciclo curto de quem opera uma conta: **ler, decidir, mudar, ler de volta, registrar.** Ela precisa funcionar numa sessão nova, sem contexto, inclusive numa rotina agendada que roda sozinha de madrugada. Por isso toda a memória mora em dois arquivos: o `estado.md` (o que vale para a conta) e o log (o que aconteceu em cada rodada).

## Onde ficam os arquivos

Pergunte à pessoa na primeira rodada. Sem preferência, use:

```
trafego/<conta>/estado.md
trafego/<conta>/log/AAAA-MM-DD-HHhMM.md      (um arquivo por rodada)
```

Fora do repositório do produto do cliente, ou numa pasta ignorada pelo git. Nesses arquivos **nunca** entram: token, senha, nome, telefone ou e-mail de lead. Só números agregados e IDs de campanha, conjunto e anúncio.

## Modelo de `estado.md`

```markdown
# Estado · <conta>
Atualizado em: AAAA-MM-DD HH:MM (fuso da conta)

## Modo
propõe, não executa            <- padrão. Trocar só com o ok por escrito da pessoa, com data:
                                  "decide e executa, liberado por <quem> em AAAA-MM-DD"

## Conta
ID da conta: act_...   Moeda: ...   Fuso: ...
Modelo de atribuição: ...        (padronizado, não trocar sem conversa)
Evento de otimização por campanha: <campanha> -> <evento> (lido no promoted_object)

## Verba
Verba do mês: ...    Dia de virada: 1 (ou a data de cobrança do cliente)
Divisão por canal: prospecção ...% · reativação ...% · Google ...%

Fatia mínima do objetivo principal: verbas de [lead | venda] somam pelo menos ...% do total
Teto absoluto do topo (alcance, seguidor, vídeo): ... por dia

## Mês (atualizado a cada rodada)
Gasto até ontem: ...   Teto diário de hoje: ...   Soma das verbas ativas: ...
Projeção do mês: ...   Resultados do mês: ... (por evento)

## Campanhas ativas
| ID | Nome curto | Verba atual | Evento | Última mudança de verba |
|---|---|---|---|---|
(regra geral: 1 mudança de verba por dia, até 30%, ideal 20%; se a conta usa a opção conservadora, 7 dias sem nova subida)
Velocidade de verba: geral | conservadora (subir 20% e esperar 7 dias)

## Leitura atual (a próxima rodada lê isto primeiro)
AAAA-MM-DD HH:MM · o que mudou · o que esperar
(1 linha por rodada, as mais novas em cima; manter as últimas 10)

## Metas (derivadas, ver crm-e-funil.md)
Custo-alvo por venda: ...    Taxa evento -> venda: ...%    Custo-alvo por evento: ...
Gatilhos por campanha (7 dias fechados, gasto mínimo ... , ponto de partida 5x o custo-alvo):
  sobe 20% se custo < X (ponto de partida 0,8x o alvo)
  corta 20% se custo > Y (ponto de partida 1,2x o alvo)
  entre X e Y: mantém
Gatilhos por anúncio:
  pausa se gastou ...x o custo-alvo sem resultado (ponto de partida 1,5x a 2x para lead; 3x para evento raro)
  protege peça nova até gastar ...
  vencedor: no alvo 7 dias com no mínimo ... resultados
Seguidor (à parte, informativo): custo por seguidor acima de ... dispara alerta

## Hipóteses em teste
H1: ... (desde AAAA-MM-DD, ler em AAAA-MM-DD)

## Regras validadas nesta conta
- ... (com a data e o número que validou)

## A testar
- ...

## Pendências com o cliente
- ...
```

O `estado.md` muda pouco. Mudou meta, gatilho, modo ou verba: atualize e anote a data.

## Modelo de log por rodada

```markdown
# Rodada · <conta> · AAAA-MM-DD HH:MM · <completa | vigilância>
Modo: propõe, não executa

## Leitura
Ontem: gasto ... · resultados ... · custo ...
7 dias fechados por campanha: <campanha>: gasto ... · resultados ... · custo ... (semana anterior: ...)
Hoje até agora: gasto ... (ritmo de entrega: normal | lento | acelerado)
Mês: gasto até ontem ... de ... · teto diário de hoje ... · projeção do mês ...
Fatia do objetivo principal: ...% do total (mínimo ...%) · topo: ... de teto ...
Seguidor (informativo, fora da conta do lead): custo por seguidor ... (gatilho ...)
Atividade da conta desde a última rodada:
  pessoas: <quem mexeu, em quê> (ou "nada")
  automático: <integrações, como lista atualizada pelo CRM> (não conta como "alguém mexeu")
Rascunhos na conta: <lista> (só registrar; não publicar nem descartar rascunho que esta rotina não criou)

## Vigilância por anúncio
| Anúncio (ID) | Gasto 7d | Acumulado | Resultados 7d | Estado |
|---|---|---|---|---|
(estado: protegido · validado · carregando · cansando)

## Decisões
1. <ação> em <ID> · porque <número que sustenta> · gatilho: <qual>
2. ...
(no máximo 4. "Nenhuma mudança" também é decisão, com o motivo)

## Lido de volta
1. <ID>: valor esperado ... · valor lido ... · ok | em processamento | divergente

## Alertas
- ...

## Para as próximas rodadas
1. Conferir <o quê> em <data ou rodada> (ex.: verba da campanha <ID> saiu de "em processamento" para "ativo")
2. ...
```

Regras do log:
- **Toda decisão leva o número que a sustenta**, na mesma linha. Decisão sem número não vai para a conta.
- No modo "propõe, não executa", a seção **Decisões** vira **Propostas**, numeradas, para a pessoa aprovar uma por uma ("aprovo 1 e 3"). Nada é aplicado antes disso. A rodada seguinte lê o log anterior e confere o que foi aprovado.
- O log nunca é apagado nem reescrito. Erro se corrige numa rodada nova.

## O ciclo da rodada

1. **Ler o `estado.md` e o último log.** Primeiro a "Leitura atual", depois o checklist "Para as próximas rodadas". Saber o modo, as metas, as hipóteses e o que ficou prometido.
2. **Ler a conta.** Resultado de ontem e dos 7 dias fechados por campanha, ritmo de entrega de hoje, gasto do mês contra o teto, histórico de atividade e rascunhos abertos. No histórico, separe mudança feita por pessoa de atualização automática de integração (lista de clientes atualizada pelo CRM, por exemplo, não é "alguém mexeu"). Se uma pessoa mexeu por fora, registre e não desfaça sem perguntar. Rascunho que a rotina não criou só se registra: nunca publicar nem descartar.
3. **Checar as fatias.** As verbas do objetivo principal somam pelo menos a fatia mínima do `estado.md`; o topo (alcance, seguidor, vídeo) fica dentro do teto absoluto em valor. Fora disso, a correção entra antes das outras decisões.
4. **Decidir pelos gatilhos escritos.** No máximo 4 mudanças por rodada, 1 mudança de verba por campanha por dia, nunca duas variáveis na mesma campanha ao mesmo tempo. Verba: até 30% por vez (ideal 20%); se o `estado.md` marca a opção conservadora, 7 dias sem nova subida depois de subir. Corte por gatilho vale a qualquer hora.
5. **Mudar** (só se o modo permitir ou com o ok da pessoa). Detalhes de API em `api-na-pratica.md`.
6. **Ler de volta.** Buscar de novo cada entidade alterada e conferir que o valor gravado é o esperado. A API às vezes aceita a chamada e grava outra coisa. Mudança de verba pode voltar "em processamento": aceite, anote no checklist do log, e a rodada seguinte confere que virou "ativo".
7. **Registrar** o log da rodada e atualizar no `estado.md` as seções Mês, Campanhas ativas e Leitura atual (e meta ou regra, se mudou).

**Seguidor se julga à parte.** Campanha de seguidor tem gatilho próprio de custo por seguidor, é informativa e fica fora da conta do lead e do custo por resultado da conta.

**Rodada perdida.** Se o log esperado (pela cadência do `estado.md`) não existe, avise no topo do log novo e trate o intervalo como janela sem gestor: nada de conclusões sobre o que "a rodada anterior decidiu". Decisão que ficou atrasada se toma de novo, com os dados de agora, não com os da rodada perdida.

**Tipos de rodada.** Completa: o ciclo inteiro. Vigilância (no meio do dia): só ritmo de entrega, gasto contra o teto e gatilhos de anúncio; mudança de verba só em emergência (gasto disparado, rastreamento parado). Uma cadência comum é 3 por dia: manhã completa, tarde vigilância, noite completa. Conta pequena vive bem com 1 por dia.

**Esperar 24h para julgar.** Mudança de verba feita hoje só se lê amanhã. Mudar de novo antes disso é mexer no escuro.

## Teto diário dinâmico e projeção do mês

Toda rodada recalcula. Fórmulas:

```
teto_diário_hoje = (verba_do_mês - gasto_até_ontem) / dias_que_faltam_contando_hoje

projeção_do_mês = gasto_até_ontem + (soma_das_verbas_diárias_ativas x dias_que_faltam_contando_hoje)
```

Regras:
- A **soma das verbas diárias ativas nunca passa do teto diário de hoje.** Se passar, a rodada propõe o corte antes de qualquer outra coisa.
- Projeção acima da verba do mês: alerta. Abaixo em mais de 10%: verba sobrando, que pode ir para quem está abaixo do gatilho de subir.
- Verba vitalícia ou de período: converta para o equivalente diário antes de somar.
- A Meta pode gastar até um pouco acima da verba diária num dia e compensar em outros. Por isso a régua é o mês, não o dia isolado.

Exemplo de conta (números de exemplo): verba de 3.000 no mês, gasto até ontem de 1.800, dia 21 de um mês de 30 dias. Faltam 10 dias contando hoje. Teto de hoje = (3.000 - 1.800) / 10 = 120. Se as verbas ativas somam 150, a rodada corta 30 antes de subir qualquer campanha.

## Gatilhos de campanha: escalar, cortar, manter

Por campanha, com custo por resultado de **7 dias fechados** e gasto mínimo atingido:

| Situação | Ação |
|---|---|
| Custo abaixo de X | Sobe a verba em até 30% (ideal 20%), 1 vez por dia |
| Custo acima de Y | Corta a verba em 20% |
| Entre X e Y | Mantém |
| Gasto abaixo do mínimo | Ainda não dá para julgar |

X e Y saem do custo-alvo (ver `crm-e-funil.md`) e ficam no `estado.md`. Ponto de partida: X = 0,8x o alvo e Y = 1,2x o alvo (faixa de "mantém" de uns 40%, larga o bastante para não mexer todo dia). Gasto mínimo para julgar nos 7 dias: perto de 5x o custo-alvo por campanha. Ajuste os multiplicadores depois de 4 semanas, com o que a conta mostrar. Subir verba sempre dentro do teto diário.

**Duas velocidades de verba.**
- **Entrada (plano aprovado):** campanha nova sobe do piso até a verba do plano em degraus de até 20% por dia, com as datas escritas no plano, quando o dinheiro vem de campanhas pausadas na mesma conta e o total não passa do teto.
- **Escala (por resultado):** regra geral, 1 mudança por dia, até 30% (ideal 20%). Opção conservadora, para conta sensível ou dono que pede calma: subir 20% e esperar 7 dias antes de nova subida na mesma campanha. A escolha fica no `estado.md`.
- **Corte por gatilho** vale a qualquer hora, nas duas velocidades.

**Anúncio em verba pequena.** Em negócio local com verba pequena, o anúncio se julga pelo evento intermediário (início de agendamento, conversa, clique em reservar), e o evento raro (venda, reserva paga) só no nível da campanha, em 7 a 14 dias. Ninguém se julga antes de 2.000 exibições e 24 horas no ar.

## Gatilhos de anúncio: vigiar

- **Pausar** anúncio que gastou acima do teto sem resultado (ponto de partida: 1,5x a 2x o custo-alvo para lead; 3x para evento raro como reunião ou venda). Nunca antes do gasto mínimo de proteção da peça nova.
- **Proteger** peça nova até o gasto mínimo. Não pausar antes.
- **Validar** peça nova que passou do mínimo com resultado: ela sai da proteção e entra na leitura normal.
- **Dependência:** campanha com um anúncio levando mais da metade do gasto dispara pedido de substituto (`criativo-copy.md`).
- Pausar, nunca excluir.

## Plano de verba em degraus (para conta nova ou verba nova)

1. Teto diário e divisão por canal (prospecção, reativação, Google) escritos no `estado.md`.
2. Começar no piso que sai do aprendizado (fórmula em `negocio-local.md`) e subir até a verba do plano em degraus de até 20% por dia (velocidade de entrada), com as datas escritas no plano. Depois disso, vale a escala por resultado.
3. Uma mudança por dia por campanha, no máximo.
4. **Rede de segurança de 14 dias:** nenhuma campanha é desligada por resultado antes de 14 dias, a não ser por gatilho de anúncio ou rastreamento quebrado.
5. **Data para escolher:** no dia 14, decidir com os números qual canal e qual campanha ficam com a verba. A data entra no `estado.md` no dia em que o plano começa.
6. **Regra de parada do canal, escrita no início:** "se em [data] os clientes novos do mês não saírem da faixa do ano anterior, a verba muda de canal (reativação, Google)". A faixa vem do teste do ano anterior (`crm-e-funil.md`).

## Troca de estrutura com rede de segurança

Ao trocar a estrutura (juntar campanhas, mudar evento, campanha nova no lugar da antiga):
1. A campanha antiga fica ligada com verba menor por 14 dias.
2. A data da comparação fica marcada no `estado.md` desde o primeiro dia.
3. A régua é o custo por horário marcado (ou pelo degrau mais alto medido) de cada uma.
4. **Fica uma só.** Na data, a que perdeu pausa. Nunca as duas para sempre.

## Meta por semana com data de leitura

A conta fica escrita acima da tabela: custo-alvo por evento = custo-alvo da venda x taxa do evento para venda (`crm-e-funil.md`).

| Semana | Data da leitura | Verba | Eventos (meta / real) | Agendamentos (meta / real) | Clientes novos (meta / real) |
|---|---|---|---|---|---|
| 1 | AAAA-MM-DD | ... | ... / ... | ... / ... | ... / ... |

Nas 4 primeiras semanas, a meta é hipótese marcada como hipótese (`negocio-local.md`, régua própria).

## Rotina agendada

A rodada roda bem como tarefa agendada (cron, agendador do Claude Code ou outro). Para isso:
- O prompt da rotina aponta para o `estado.md` e diz o tipo de rodada. Exemplo: "Rodada completa da conta em `trafego/<conta>/`. Siga o modo do estado.md. Grave o log."
- **Rotina na nuvem** (ambiente descartável, que some no fim): passo 0 é trazer o repositório dos arquivos da conta atualizado (`git pull`); passo final é gravar log e `estado.md`, fazer commit e push. Sem push, a próxima rodada não vê nada. O repositório guarda só esses arquivos, sem token e sem dado de lead.
- No modo "propõe, não executa", a rotina só lê e escreve propostas. Ela nunca aplica nada, mesmo que o prompt peça.
- A rotina termina com o feedback curto (`relatorios.md`) para a pessoa ler no celular.
- **Feedback para o dono em horário fixo:** uma rotina separada, num horário combinado, lê o último log e manda as 5 linhas do feedback curto. Ela não lê a conta de novo nem decide nada.
