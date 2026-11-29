# Assumir conta · snapshot, data de corte e passagem

> Verificado em 29/11/2026 · v1.1 · volatilidade: baixa

Quando uma conta muda de mãos (agência nova, gestor novo, dono que contrata), o maior risco é perder o que já funcionava e não saber, depois, de quem é cada resultado. O modo ASSUMIR resolve com três peças: um snapshot só de leitura, uma data de corte e uma passagem escrita.

## 1. Snapshot (só leitura)

Nenhuma chamada de escrita. Nem rascunho. O snapshot é a foto da conta no dia em que você chegou.

Por conta:
- ID, moeda, fuso, limite de gasto, forma de pagamento (só se está ativa, sem dado do cartão).
- Modelo de atribuição em uso.
- Pixel ou dataset: ID, último evento recebido, eventos e volume em 14 dias, o que chega pelo servidor.
- Conversões personalizadas: regra e data do último disparo.
- Públicos personalizados e semelhantes que servem (tamanho, origem, data de atualização). Marque os que ainda alimentam campanha.

Por campanha ligada:
- ID, nome, objetivo, verba (diária ou vitalícia, nível campanha ou conjunto), estado do Advantage+ por seção.
- Por conjunto: ID, evento de otimização real (`promoted_object`), público (o targeting inteiro, como veio da API), posicionamentos.
- Por anúncio ligado: ID, **texto completo**, título, botão (CTA), link de destino com UTM, formato, página e Instagram que assinam.
- Resultado dos últimos 30 dias por campanha e por anúncio, com o modelo de atribuição anotado.

**Leia o texto de cada criativo.** É ali que aparece a promessa esquecida: um preço que mudou, uma promoção que acabou, um bônus que o cliente não oferece mais. Anúncio prometendo o que a loja não cumpre é problema antes de ser otimização.

Salve como `trafego/<conta>/snapshot-AAAA-MM-DD.md`, sem token e sem dado de lead.

## 2. Data de corte

Escreva no `estado.md`, no dia em que assume:

```
Data de corte: AAAA-MM-DD HH:MM (fuso da conta)
Antes do corte: gestão anterior. Depois do corte: gestão atual.
Linha de base (30 dias antes do corte): gasto ..., resultados ..., custo ..., clientes novos ... (se houver CRM)
```

Toda comparação futura ("melhorou desde que assumimos") usa essa linha de base. Sem ela, qualquer queda vira culpa de quem chegou e qualquer melhora vira opinião.

## 3. As primeiras 2 semanas

- Modo **propõe, não executa** (padrão de conta nova), mesmo que a pessoa tenha pressa.
- Não desligue o que está trazendo resultado só porque a estrutura está "errada". Primeiro a auditoria de sinal (modo SINAL), depois as propostas em ordem de impacto.
- Mudança grande (reestruturar campanha, trocar evento, trocar atribuição) só depois da semana 2 e com a conversa feita com o cliente.
- Nada é excluído. O que sai, pausa ou arquiva, para dar para voltar.

## 4. Passagem escrita (ao assumir ou ao entregar)

```markdown
# Passagem · <conta> · data de corte AAAA-MM-DD
Quem entrega: <papel>   Quem recebe: <papel>

## Acessos (confirmar um por um)
Business Manager · conta de anúncios · página · Instagram · pixel/dataset · Perfil da Empresa no Google · CRM · sistema de venda

## O que está ligado e por quê
<campanha>: objetivo, evento, verba, o que funciona, o que não funciona

## Regras validadas e hipóteses em teste
(copiar do estado.md)

## Pendências
O que estava combinado com o cliente e não foi feito

## Riscos
Rastreamento frágil, promessa velha em anúncio, cartão perto do limite, público que vai vencer
```

## Troca de identidade do anúncio (página e Instagram)

Às vezes a conta muda a página do Facebook ou o perfil do Instagram que assina os anúncios (rebranding, perfil novo, migração de perfil pessoal para empresarial). Cuidados:

- Trocar a identidade de um anúncio publicado, na prática, cria um anúncio novo: curtidas, comentários e compartilhamentos (a prova social) ficam no antigo, e o novo começa o aprendizado do zero.
- Caminho seguro: **duplicar** o anúncio com a identidade nova e deixar **os dois rostos no mesmo conjunto**, disputando a mesma verba. Critério para tirar o antigo: 14 dias com o novo rodando e o novo no custo-alvo (ou melhor que o antigo) com o gasto mínimo atingido. Aí pausa o antigo. Nunca excluir.
- Antes, confira no Business Manager se a página e o Instagram novos estão ligados à conta de anúncios e se quem opera tem permissão de anunciar por eles.
- Públicos de engajamento (quem interagiu com a página ou o perfil antigo) não migram sozinhos. Anote no snapshot quais campanhas dependem deles.
- Registre a troca no log com a data. Queda nos dias seguintes é esperada e não é diagnóstico.

Esta seção vem da prática de operação e muda conforme a Meta muda o Business Manager. Confira o fluxo atual na Central de Ajuda antes de executar.
