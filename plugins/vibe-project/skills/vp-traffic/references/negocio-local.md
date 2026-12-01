# Negócio local · barbearia, salão, restaurante, clínica, loja de bairro

> Verificado em 29/11/2026 · v1.1 · volatilidade: média (integrações de terceiros mudam sem aviso; confira no painel do sistema)

Negócio local tem três diferenças que mudam o jogo: a venda acontece num sistema que não é seu, o volume de evento é baixo e quase não existe benchmark confiável. Este arquivo trata das três.

## Venda em sistema de terceiros

Agenda e pedido costumam rodar em plataformas como Fresha, Booksy, Square, iFood, Rappi, Uber Eats, DoorDash, OpenTable ou Resy. Consequências:

- **Quase nunca há CAPI para a sua conta.** Algumas plataformas aceitam o ID do Pixel e disparam eventos no navegador; poucas mandam evento pelo servidor. Confira no painel de integrações de cada uma, e confirme na auditoria de sinal se o evento chega de fato (data do último disparo). Como confirmar sem abrir o painel: no modo SIGNAL, leia o dataset (último evento do navegador e do servidor), os eventos por host ou URL (os da plataforma vêm do domínio dela) e os eventos só de servidor. Padrão comum: a plataforma dispara no seu Pixel, pelo navegador, início de checkout ou agendamento, informação de pagamento, reserva e compra, e nada pelo servidor.
- **O clique sai do seu domínio.** O Pixel do seu site não vê a reserva nem o pedido. O link de reserva leva UTM, quando a plataforma preserva parâmetros.
- **O dado de venda existe, mas fica lá.** Quase toda plataforma exporta clientes e reservas ou pedidos (data, telefone, às vezes e-mail e valor). É com esse export que se mede.

O que fazer, em ordem:

1. **Conversão offline com o export.** Exporte as vendas da semana e suba como evento offline no conjunto de dados (dataset) da conta no Gerenciador de Eventos, com telefone e e-mail (a Meta aplica hash) e data. A Meta casa com quem viu ou clicou no anúncio. Faça toda semana, no mesmo dia.
2. **Cruzamento pelo telefone** (`crm-e-funil.md`) para saber cliente novo e volta por campanha.
3. **Subir um degrau no funil** para otimizar: com venda invisível ou rara, a campanha otimiza para o passo mais alto que a Meta vê com volume. Exemplos, em ordem de preferência: o início de agendamento ou de pedido que a plataforma dispara no seu Pixel (costuma ser o de maior volume); clique no botão de reservar; conversa iniciada no WhatsApp; lead de formulário. Amarre esse degrau à venda pela taxa do cruzamento.

## Verba mínima para sair do aprendizado

```
verba_diária_mínima = (100 eventos x custo_por_evento) / 14 dias
```

Exemplo (números de exemplo): se cada conversa no WhatsApp custa 5, a verba mínima é 100 x 5 / 14 ≈ 36 por dia, numa campanha só.

Se a verba do cliente não chega lá, três saídas, nesta ordem:
1. Juntar tudo numa campanha e num conjunto.
2. Subir um degrau no funil (evento mais frequente e mais barato).
3. **Aceitar aprendizado limitado**, com o motivo escrito no `estado.md` e a expectativa combinada com o cliente: a entrega fica menos estável e a leitura pede janelas maiores (14 dias em vez de 7).

## Régua própria nas 4 primeiras semanas

Não existe CPM, CPC ou custo por lead confiável por vertical no Brasil (`benchmarks.md`, lacunas), e menos ainda por bairro. Então:

- **Semanas 1 a 4:** rodar com o plano de verba em degraus (`rodada-e-log.md`), sem prometer número. Registrar toda semana: CPM, CTR, custo por evento, taxa evento -> venda, clientes novos.
- **Fim da semana 4:** a mediana dessas quatro semanas vira a régua da conta. Metas e gatilhos do `estado.md` saem dela.
- Com várias contas da mesma vertical, junte as réguas (só números, sem identificar cliente) e você terá o benchmark que o mercado não tem.

## Google local no mesmo plano

Para negócio local, a busca "perto de mim" é demanda pronta. O plano de tráfego cobre Meta e Google juntos, com a verba dividida por canal no `estado.md`.

- **Perfil da Empresa no Google** completo: categoria certa, horário, fotos recentes, produtos ou serviços, link de agendamento, resposta a avaliações. É gratuito e costuma ser o canal de maior retorno.
- **Reservar com Google:** várias plataformas de agenda e restaurante se integram e colocam o botão de reservar direto no Perfil. Confira se a plataforma do cliente oferece.
- **Campanha local no Google Ads:** pesquisa com raio curto e palavras de intenção ("barbearia perto de mim", "[serviço] em [bairro]"), ou campanha focada em ligação e rota. Conversões: ligação, rota, clique no agendar.
- Papel de cada canal: Google colhe a demanda que já existe; Meta cria demanda nova. Os dois se medem pelo mesmo número final (cliente novo no cruzamento).

## Idioma do público

Negócio que atende imigrante ou comunidade de outra língua:

- **O criativo no idioma do público já seleciona quem vê** (sob o Andromeda, o criativo é o targeting real). Fala, texto na tela e legenda na língua de quem compra.
- O campo de idioma do público serve quando o anúncio só faz sentido para quem fala aquela língua. Idioma parece contar como restrição dura, junto de local, idade mínima e exclusões, e pode desligar o Advantage+ de público (`plataforma-2026.md`): a confirmar na Central de Ajuda. Prefira usar como sugestão.
- Trava de idioma somada a raio curto espreme o público em conta pequena: frequência alta e custo subindo em poucas semanas. Se travar o idioma, abra o raio. E confira o targeting de verdade: nome de conjunto com "todos os idiomas" ou "só português" não prova nada.
- **Todo o caminho no mesmo idioma:** página, formulário, mensagem automática do WhatsApp e quem atende. Anúncio em espanhol que cai num atendimento só em português perde a venda depois do clique.
- Vale testar duas versões (idioma da comunidade e idioma local) como hipótese, não como certeza.

## Perguntas para o dono antes de subir

Lista pronta para mandar (adapte o tom):

1. Qual serviço ou produto você quer vender mais agora, e qual é o preço?
2. Quais dias e horários ficam mais vazios?
3. Quanto você aceita pagar para trazer um cliente novo?
4. Quem responde as mensagens, em quanto tempo, e em qual idioma?
5. Qual sistema de agenda ou pedido você usa, e consegue exportar os clientes?
6. Você tem uma lista de clientes antigos? Eles autorizaram contato?
7. Qual é o link de agendamento, pedido ou WhatsApp?
8. Logo, fotos e vídeos que você já tem. Topa gravar vídeos curtos no celular? Quem aparece assina autorização de imagem?
9. Acessos: Business Manager, página do Facebook, Instagram, Perfil da Empresa no Google e o sistema de agenda.
10. Algum anúncio antigo prometia brinde, desconto ou benefício de primeira visita? Ainda vale?
11. Quem avisa o gestor atual da troca, e a partir de que dia ele para de mexer?
12. Alguém além de nós cria campanha nesta conta?
