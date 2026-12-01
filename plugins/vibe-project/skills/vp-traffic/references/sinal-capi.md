# Higiene de sinal · Pixel, CAPI e evento de otimização

> Verificado em 18/08/2026 · v1.1 (ampliado em 29/11/2026 com prática de operação) · volatilidade: baixa

Em 2026 a conta ganha ou perde no sinal que entrega ao modelo, não no ajuste manual de lance. Nenhuma conta entra em rotina de otimização sem passar por esta checagem. Se o sinal está sujo, qualquer análise em cima dele é análise de lixo.

## Checklist de auditoria de sinal

**1. Conversions API ativa e deduplicada.**
Meta de cobertura: **75%** dos eventos únicos do Pixel também chegando via CAPI. Onde olhar: abas Event Coverage, Event Matching, Event Deduplication e Data Freshness do Events Manager. CAPI sem deduplicação infla resultado; CAPI com cobertura baixa desperdiça o principal canal de sinal em era de bloqueio de cookie.

**2. Event Match Quality acima de 7.**
Score de 0 a 10, calculado sobre as últimas 48 horas. Prioridade de parâmetro segundo a própria Meta:

| Parâmetro | Peso |
|---|---|
| E-mail, click id (fbc) | Alta |
| Telefone, external id | Média |
| Nome, CEP | Baixa |

Cliente que só manda nome e CEP tem EMQ baixo por construção. A correção é no formulário e na integração, não na campanha.

**3. Volume mínimo por tipo de otimização.**

| Otimização | Volume mínimo |
|---|---|
| Conversão padrão em site | Mais de 100 conversões em 2 semanas |
| Value optimization | 30+ compras click-through com pelo menos 2 valores distintos em 7 dias |
| Lead quality optimization | CAPI + `lead_id` + mais de 250 leads/mês |

**4. Se a conta não bate o volume mínimo, mude o evento de otimização.**
Otimizar para compra em conta com 12 vendas por mês é escolher aleatoriedade. Suba um degrau no funil (iniciar checkout, lead qualificado, contato) e amarre o evento intermediário à venda por taxa conhecida. Registre a taxa no `estado.md` da conta e revise mensalmente.

## Regras de leitura

- Nunca inferir o evento de otimização pelo nome da campanha ou do conjunto. Ler `promoted_object.custom_event_type` na configuração real. Se estiver ausente, perguntar ao usuário, nunca assumir.
- Conta mista (conjuntos otimizando para eventos diferentes): agrupar por evento antes de qualquer comparação de CPA. Comparar CPA de lead com CPA de compra na mesma tabela é erro de análise.
- Qualidade de lead é entregável, não detalhe. Se o cliente recebe lead que não fecha, CPL bonito não vale nada. Quando a conta passar de 250 leads/mês com CAPI e `lead_id`, ligar lead quality optimization. A Meta está testando Sequenced Events e Preferred Lead Answers para qualidade de lead; vale ser dos primeiros a operar.

## Diagnóstico rápido de sinal (ordem de checagem quando o resultado está estranho)

1. Deduplicação Pixel/CAPI ok? Evento duplicado infla resultado.
2. EMQ caiu nas últimas 48h? Integração pode ter quebrado (troca de site, formulário novo, checkout novo).
3. Data Freshness atrasada? CAPI batch atrasando sinal atrasa o aprendizado.
4. Volume do evento de otimização caiu abaixo do mínimo? A entrega degrada antes de o custo explodir.
5. Alguém mudou o modelo de atribuição ou a janela? Ver `plataforma-2026.md`, seção de atribuição.

## Auditoria de sinal e rastreamento (modo SIGNAL)

Só leitura. Roda ao assumir conta, quando o resultado fica estranho e uma vez por mês. A pergunta que ela responde: **o que a conta consegue otimizar de verdade com o sinal que tem hoje?**

1. **Pixel vivo.** Data e hora do último evento recebido. Mais de 24h sem evento num site com visita é integração quebrada até prova em contrário.
2. **Eventos e volume em 14 dias.** Uma linha por evento: quantos chegaram, quantos pelo navegador (Pixel) e quantos pelo servidor (CAPI, a API de Conversões, que manda o evento direto do sistema para a Meta, sem depender do navegador).
3. **Identificadores enviados pelo servidor.** E-mail, telefone, `fbc`, `external_id`. Sem identificador, o evento chega mas não casa com ninguém (EMQ baixo).
4. **Evento real de cada conjunto.** Ler `promoted_object` (o campo da configuração que diz qual evento o conjunto otimiza). Nunca deduzir pelo nome da campanha.
5. **Conversões personalizadas.** Lista com a regra de cada uma e a **data do último disparo**. Conversão que não dispara há semanas e ainda está como evento de otimização faz a campanha otimizar para o nada.
6. **UTM dinâmica em todo anúncio.** Parâmetro de URL com macros (`utm_source={{site_source_name}}`, `utm_campaign={{campaign.name}}`, `utm_content={{ad.name}}`, ou o equivalente com IDs). Anúncio sem UTM é venda que o CRM não consegue atribuir. Cuidado: renomear campanha muda o `utm_campaign` dali para frente. Para relatório estável, prefira as macros de ID.
7. **Mudança recente no site.** Troca de tema, de formulário, de checkout ou de domínio nos últimos 30 dias é a causa mais comum de rastreamento quebrado.

**Saída da auditoria**, sempre nesta forma:

```
Evento otimizável hoje: [evento] ([N] em 14 dias; o mínimo é 100)
Taxa evento intermediário -> venda: [x%] (fonte: CRM ou sistema de venda; "sem dado" se não houver)
Quebrado: [lista, com o dado que prova]
Plano: [correções em ordem de impacto, cada uma com quem faz]
```

Se nenhum evento passa de 100 em 14 dias, a recomendação é subir um degrau no funil (ver item 4 do checklist acima) ou aceitar aprendizado limitado com motivo escrito (ver `negocio-local.md`, verba mínima).
