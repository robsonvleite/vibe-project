# Estrutura de conta · consolidar até doer

> Verificado em 18/08/2026 · v1.1 (ampliado em 29/11/2026 com prática de operação) · volatilidade: baixa

O sistema aprende por volume de evento por unidade de aprendizado. Toda divisão de conjunto criada por conforto de leitura de relatório rouba aprendizado do modelo e cria sobreposição de leilão contra a própria conta.

## Padrão de estrutura (2026)

- **Uma campanha por objetivo de negócio.** Não por público, não por criativo, não por "teste".
- **Orçamento no nível de campanha.** Advantage+ ligado nas três seções (orçamento, público, posicionamento). Ver a tabela liga/desliga em `plataforma-2026.md`.
- **Poucos conjuntos, muitos anúncios.** O teste acontece no nível do criativo, não na multiplicação de conjuntos.

## Quando separar conjunto (as únicas razões válidas)

Só separe quando houver **diferença econômica real** entre os grupos:

1. Margem diferente entre linhas de produto ou serviço.
2. Ticket diferente que muda o CPA aceitável.
3. Geografia com custo de operação ou logística diferente.
4. Exigência regulatória ou de compliance distinta (ex.: saúde com regras de conselho profissional).

Segmentar por criativo ou por "público frio versus quente" em 2026 é herança de 2019. Se alguém pedir essa separação, explique o custo (aprendizado dividido, leilão sobreposto) antes de executar.

**Detecção de sobreposição:** rodar `ads_insights_auction_ranking_benchmarks` mensalmente. Quando a ferramenta recomendar consolidação, consolide. É benchmark first-party, gratuito e usa o grupo de pares real da conta.

## Exclusão de posicionamento é decisão com custo

Em 2026 ela desliga o Advantage+ da seção inteira. Pedido de "tirar Audience Network" recebe primeiro a demonstração do custo, depois a decisão do cliente registrada por escrito.

## Convenção de nomenclatura

Padrão sugerido (ajuste ao que a equipe já usa, mas nunca opere sem convenção):

```
Campanha:  [CLIENTE] · [OBJETIVO] · [AAAA-MM]
Conjunto:  [RAZÃO ECONÔMICA DA SEPARAÇÃO] · [GEO se houver]
Anúncio:   [FORMATO] · [ÂNGULO/GANCHO] · [vNN] · [AAAA-MM-DD]
```

Exemplos:
- `Clinica X · Cadastros · 2026-08`
- `Implante (ticket alto) · GYN`
- `video · oferta-direta · v03 · 2026-08-18`

Regras: o nome do anúncio identifica formato e ângulo sem abrir a peça; a versão permite rastrear iteração; nada de nome tipo "teste final 2 AGORA VAI".

## Fase de aprendizado

Sai da fase de aprendizado com cerca de 50 conversões por semana no conjunto. Consequências práticas:

- Conjunto que nunca atinge esse volume vive em aprendizado limitado; a solução costuma ser consolidar conjuntos ou subir um degrau no evento de otimização (ver `sinal-capi.md`), não aumentar lance.
- Evite reset desnecessário: mudança significativa de orçamento (acima de 20 a 30% de uma vez), público ou criativo dominante reinicia aprendizado. Regra de verba: 1 mudança por dia por campanha, até 30% (ideal 20%); opção conservadora em `rodada-e-log.md`. Agrupe mudanças; não faça microajuste diário.

## Checklist antes de subir campanha nova

1. Sinal auditado (`sinal-capi.md`): CAPI, EMQ, volume do evento.
2. Objetivo de negócio definido e evento de otimização compatível com o volume da conta.
3. Estrutura mínima: 1 campanha, 1 conjunto (ou os poucos justificados), orçamento de campanha.
4. Criativos suficientes para o piso semanal (ver `criativo-copy.md`).
5. Nomenclatura aplicada.
6. Destino pós-clique revisado: página carrega rápido no mobile, formulário curto, promessa do anúncio bate com a página. Em 2026 o gargalo de lead gen está depois do clique, não no leilão.
7. Criação nasce **pausada**. Ativar só com o ok da pessoa ou no modo "decide e executa" (ver SKILL.md).

## Etapas sem sobreposição

- **Uma campanha por objetivo e por etapa** (prospecção, remarketing, reativação de clientes antigos). Nada de duas campanhas disputando a mesma pessoa.
- **Prospecção exclui** quem já é cliente, quem virou lead nos últimos 30 a 90 dias e o público de remarketing. Use exclusão de público personalizado: ela não desliga o Advantage+ de público.
- **Objetivo antes de métrica.** A escada de valor é venda, reunião, lead qualificado, lead, seguidor. Campanha se julga pelo degrau mais alto que ela consegue medir, e nunca se compara custo de degraus diferentes.
- **Orçamento é teto, não meta.** A maior fatia vai para o objetivo principal. Campanha de topo barata (alcance, seguidor, vídeo) sempre com teto absoluto pequeno, para não comer a verba do resto.
- **Piso de verba por campanha de conversão.** Abaixo da verba mínima para sair do aprendizado (fórmula em `negocio-local.md`), a campanha vive em aprendizado limitado. Ou junta verba numa campanha só, ou sobe um degrau no evento.
