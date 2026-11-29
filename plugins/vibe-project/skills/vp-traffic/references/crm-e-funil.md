# CRM e funil · medir até a venda, não até o clique

> Verificado em 29/11/2026 · v1.1 · volatilidade: baixa

A coluna Resultados do Gerenciador conta lead, mensagem ou cadastro. O dono conta cliente que pagou. Na prática, o custo por cliente novo real costuma sair **várias vezes** o custo por resultado do Gerenciador. Quem não mede até a venda decide verba pelo número errado.

## A escada do funil

```
impressão -> clique -> lead -> lead qualificado -> reunião ou agendamento -> venda
```

- Cada campanha se julga pelo **degrau mais alto que ela consegue medir** com volume.
- Nunca comparar custo de degraus diferentes.
- A revisão semanal mostra o funil por campanha e, quando houver volume, por anúncio: quantos em cada degrau e a taxa de passagem entre eles.

## Metas derivadas da conta (não do mercado)

A meta de custo por evento sai da economia do cliente, não de benchmark:

```
custo_alvo_por_venda = quanto o cliente aceita pagar por um cliente novo
                       (margem do primeiro serviço, ou parte do valor de vida, combinado com ele)

taxa_evento_venda    = vendas / eventos, medida no CRM nos últimos 30 a 90 dias

custo_alvo_por_evento = custo_alvo_por_venda x taxa_evento_venda
```

Exemplo (números de exemplo): o cliente aceita pagar 200 por cliente novo e 1 em cada 5 leads vira cliente (20%). Custo-alvo por lead = 200 x 0,20 = 40.

O gatilho de corte do anúncio usa o `custo_alvo_por_evento`, não o custo por venda.

Sem taxa medida, use uma hipótese marcada como hipótese e corrija em 4 semanas. As metas entram por semana, com data de leitura, no `estado.md`.

## Cruzar anúncio, CRM e sistema de venda pelo telefone

O telefone é a chave que quase todo sistema tem: CRM, WhatsApp, agenda, delivery, PDV.

1. **Normalize tudo para E.164** (o formato internacional: `+` código do país, DDD e número, sem espaço nem traço, como `+5511999998888`). Telefone sem código do país assume o país da conta; número que não normaliza fica fora e entra na contagem de "não casou".
2. **Junte as duas listas pelo telefone:** leads vindos de anúncio (com data e campanha, pelo UTM ou pelo formulário) e clientes do sistema de venda (com data de cada compra).
3. **Classifique cada venda:**
   - **Cliente novo de anúncio:** primeira compra em até 30 dias depois do lead, e nenhuma compra antes do lead.
   - **Volta (cliente antigo reativado):** já tinha comprado antes do lead. Conta como reativação, não como aquisição.
   - **Sem venda:** lead que não comprou na janela.
4. **Calcule por campanha:** clientes novos, voltas, custo por cliente novo (gasto / clientes novos) e taxa lead -> cliente novo.

**Privacidade.** O cruzamento roda na máquina, com os arquivos fora do git. A saída só tem contagens e custos, nunca a lista de pessoas. Se precisar guardar o vínculo para a próxima rodada, guarde o telefone com hash (SHA-256 do E.164), nunca em texto. Nada disso vai para o log.

Pedido típico: "Cruze os leads do CRM com os clientes do sistema de agenda pelo telefone e me diga quantos clientes novos e quantos que voltaram vieram de anúncio nos últimos 90 dias, e o custo de cada um."

## Devolver o CRM para a Meta (conversões personalizadas)

O sistema aprende com o que recebe. Se só recebe "lead", otimiza para lead barato, que muitas vezes não fecha.

- Mande de volta os degraus de baixo do funil como eventos: **lead qualificado, reunião agendada, reunião feita, venda**. Pelo servidor (CAPI, com `lead_id` quando o lead veio de formulário da Meta, ou com e-mail e telefone com hash) ou por upload de conversão offline.
- Crie uma **conversão personalizada** para cada degrau que quer ler no Gerenciador. Na prática, a criação costuma ser no Gerenciador de Eventos, não pela API (ver `api-na-pratica.md`).
- Quando um degrau de baixo passar do volume mínimo (100 em 14 dias, `sinal-capi.md`), ele vira candidato a evento de otimização. Com mais de 250 leads por mês, CAPI e `lead_id`, ligue a otimização por qualidade de lead.
- Confira a data do último disparo de cada conversão personalizada na auditoria de sinal.

## Teste do ano anterior (antes e depois sem anúncio)

Pergunta do dono: "o anúncio mudou alguma coisa?" Resposta com dado:

1. Do sistema de venda, conte **clientes novos por mês** (primeira compra no mês) deste ano e do mesmo período do ano anterior, quando não havia anúncio.
2. Compare mês a mês. Mostre também o total de clientes, para separar crescimento de aquisição de crescimento de volta.
3. Liste o que mais mudou entre os dois períodos (preço, endereço, equipe, concorrente novo, sazonalidade, feriado móvel). Sem isso, a comparação engana.
4. Conclusão com honestidade: "subiu X clientes novos por mês, e o anúncio explica parte disso" é diferente de "o anúncio trouxe X". Correlação não é causa.

Quando dá para fazer melhor: desligar o anúncio numa região ou por algumas semanas (teste de holdout) ou usar o teste de lift da própria Meta. Com verba pequena, o teste do ano anterior é o possível e já muda a conversa.

## Reativação: lista de clientes como anúncio

- Público personalizado com quem **não compra há 30 dias ou mais**, numa campanha separada da prospecção (e excluída dela).
- Anúncio para público personalizado não é mensagem direta: não cai nas regras de disparo em massa (WhatsApp, SMS, e-mail). Ainda assim, a lista só sobe se o negócio tem base legal para usar o contato (consentimento ou relação de cliente, pela LGPD ou lei local) e segue os termos de público personalizado da Meta.
- O conector cria o público de lista de clientes vazio; subir e trocar as pessoas da lista é no Gerenciador (ver `api-na-pratica.md`).
- Mede-se por **volta** (cliente antigo comprando de novo), pelo cruzamento acima.
