# API na prática · mudar a conta sem estragar nada

> Verificado em 29/11/2026 · v1.2 · volatilidade: média (comportamento de API e de conector muda a cada versão; confira em `plataforma-2026.md` e no changelog)

Vale para o conector oficial da Meta (MCP), para a Marketing API direta e para conectores de terceiros. Os nomes de ferramenta mudam; as armadilhas são as mesmas.

## Antes de qualquer escrita

1. **O modo da conta permite?** No `estado.md`: "propõe, não executa" é o padrão. Nele, nenhuma chamada de escrita, só a proposta numerada. "Decide e executa" só vale com o ok por escrito da pessoa, com data.
2. **A mudança está no log** com o número que a sustenta.
3. **Leia a entidade atual inteira** antes de mudar. É o "antes" que vai para o log e é o que permite desfazer.

## Rascunho e publicação

- Em várias ferramentas, a mudança fica em **rascunho** até ser publicada. Rascunho não muda a entrega. Conferir que a publicação aconteceu faz parte da mudança.
- **Rascunhos que você não criou:** liste a cada rodada e só registre no log. Nunca publique nem descarte rascunho que a rotina não criou: pode ser trabalho de outra pessoa pela metade.
- **Publique só o que mudou.** Publicar uma campanha inteira por causa de uma verba pode reenviar campos que você não queria tocar e reiniciar o aprendizado.
- Criação nasce **pausada**. Ativar é uma decisão separada, com ok.

## Ler de volta, sempre

Depois de cada escrita, busque a entidade de novo e compare o valor gravado com o esperado. A API às vezes aceita a chamada e grava outra coisa (centavos no lugar de reais, verba no nível errado, campo ignorado em silêncio). Divergência vai para o log como alerta e não se tenta de novo às cegas. Mudança de verba logo depois de publicar pode voltar "em processamento": aceite, anote no checklist do log, e a rodada seguinte confere que virou "ativo".

Lembre: **valores monetários vão e voltam em centavos** (50,00 = 5000), na moeda da conta.

## Público: mande o targeting inteiro

Ao mudar o público de um conjunto, a API substitui o objeto de targeting inteiro. Mandar só o campo que mudou (por exemplo, só a idade) apaga o resto (localização, exclusões, idiomas, controles do Advantage+). Fluxo:

1. Ler o targeting atual completo.
2. Mudar só o campo desejado nessa cópia.
3. Mandar o objeto inteiro.
4. Ler de volta e comparar campo a campo.

## Limites conhecidos (confira na sua ferramenta)

Observados na operação em 11/2026, pelo conector usado. Podem mudar a qualquer versão:

- **Post impulsionado criado pelo app do Instagram:** pela API só muda nome, verba e status. Para mudar público ou criativo, recrie como Boost pela API (nasce pausado, com objetivo, público e verba completos) ou como anúncio normal.
- **Público personalizado:** o conector cria lista de clientes (vazia; a lista sobe no Gerenciador), site, engajamento (Instagram, página, formulário, Instant Experience), app e semelhante. Público de vídeo (quem assistiu X%) e conversão personalizada: só no Gerenciador. A API lê os dois.
- **Lista de clientes:** o conector não adiciona nem troca pessoas na lista; isso é no Gerenciador.
- **Anúncio feito de post publicado** (ou impulsionado pelo app do Instagram) fica preso à identidade e ao post. Para trocar a página, recrie o criativo a partir da mídia original. Duplicar anúncio de post e trocar o post troca só a legenda: o vídeo continua o antigo.
- **Breakdowns opt-in** (desde 03/08/2026): `impression_device`, `hourly_stats_aggregated_by_audience_time_zone` e `frequency_value` voltam vazios em chamada síncrona sem opt-in.
- Versão da API com data de fim: ver o calendário em `plataforma-2026.md`. Chamada em versão aposentada falha ou muda de comportamento em silêncio.

## Regras que não mudam

- **Nunca excluir.** Campanha, conjunto, anúncio, público ou criativo: pausar ou arquivar. Excluir apaga histórico, quebra relatório e não tem volta. Mesmo que a ferramenta ofereça a ação de excluir.
- **Nunca token em arquivo.** Token de acesso fica na conexão do conector ou numa variável de ambiente. Nunca no `estado.md`, no log, no código, no commit ou na conversa.
- **Nunca dado pessoal de lead em log.** Nome, telefone, e-mail e resposta de formulário ficam no CRM. O log guarda contagem.
- **Nunca inventar número.** Se a leitura falhou, o log diz "leitura falhou" e a decisão espera.
- **No máximo 4 mudanças por rodada,** 1 de verba por campanha por dia, até 30% por vez (ideal 20%). Opção conservadora e velocidade de entrada em `rodada-e-log.md`.
- **Renomear campanha muda o `utm_campaign`** dos cliques seguintes, se a UTM usa o nome. Avise antes de renomear.
- **Alguém mexeu por fora** (histórico de atividade mostra outra pessoa)? Registre e pergunte antes de desfazer. Atualização automática de integração (lista atualizada pelo CRM, por exemplo) não é "alguém mexeu".
