# Cards HE-13 a HE-14 · Hábito e Engajamento

Cada bloco é um card independente. Leia só o bloco do card pedido: do marcador `<!-- card ID -->` até o próximo marcador.

<!-- card HE-13 -->
meta: id=HE-13 | nome=Teste de Hábito | termo_original=Habit Testing | missao=Hábito e Engajamento | origem=Nir Eyal, Hooked (2014) | card_versao=1.0.0

# HE-13 · Teste de Hábito (Habit Testing)

**Use quando:** já existe produto ou serviço com usuários e dados, e você quer saber quem virou usuário fiel, o que essas pessoas fizeram de diferente e como levar os novos pelo mesmo caminho.
**Aciona com:** medir hábito, retenção de uso, coorte, usuário fiel, quem usa de verdade, o que os ativos fazem, onboarding por dados, ponto de virada.

## A ideia em uma linha
Hábito se prova com dados. Três passos em ciclo: identificar quem usa com a frequência esperada, codificar o caminho que essas pessoas fizeram e modificar a experiência para levar os novos pelo mesmo caminho.

## Entradas
1. A frequência esperada de um cliente fiel e o gesto que a mede.
2. Base de usuários com registro de uso por pessoa.
3. O que cada cliente fez nas duas primeiras semanas (acessos enviados, CRM conectado, reuniões, respostas no grupo).
4. Data de entrada de cada um, para separar coortes.

## Execução
1. **Identificar.** Defina usuário fiel por frequência (ex.: abre o painel ao menos uma vez por semana) e teste a régua na carteira: se 80% já passam, está baixa; se nem os 3 melhores clientes passam, está alta. Use serviços parecidos como referência quando houver; sem isso, registre como hipótese.
2. Conte quantos e quais passam na régua. Leia por coorte (quem entrou no mesmo mês) para ver o efeito de cada mudança:
   `python3 scripts/calc.py habito_engajamento coorte ENTRARAM ATIVOS_P1 ATIVOS_P2 ...`
3. **Codificar.** Compare com a régua do autor: 5% de usuários habituais como primeiro sinal de vida. É piso de diagnóstico, não meta: o negócio precisa de uma taxa muito maior. Abaixo dele, a dúvida é se o público está errado ou se o desenho falha; cheque o público antes (HE-01, HE-02).
   `python3 scripts/calc.py habito_engajamento habituais TOTAL HABITUAIS`
4. **Procure o caminho do hábito (Habit Path, termo do autor).** Liste as ações das duas primeiras semanas dos 10 clientes mais fiéis e dos 10 que cancelaram. A ação presente em quase todos os fiéis e em menos da metade dos que saíram é candidata. Veja se há ponto de virada: a quantidade (ex.: 3 reuniões no primeiro mês) a partir da qual a renovação sobe forte.
5. Compare a taxa de hábito de quem fez a ação com a de quem não fez:
   `python3 scripts/calc.py habito_engajamento caminho FEZ HABITUAIS_FEZ NAO_FEZ HABITUAIS_NAO_FEZ`
   As faixas de leitura do script são adaptação AIL. Diferença grande é hipótese, não prova.
6. **Modificar.** Leve a ação candidata para a primeira semana do onboarding e corte o que disputa a atenção do cliente nesse período. Uma mudança por coorte, para saber qual funcionou.
7. **Repita** a cada versão e compare a coorte nova com as anteriores. O teste acompanha o produto enquanto ele existir.

## Saída
Definição de usuário fiel. Percentual de habituais e veredito contra 5%. Caminho do hábito com ponto de virada. Comparação fez x não fez. Mudança proposta e coorte de comparação.

## Checagem (check)
- Existe definição escrita e realista de usuário fiel?
- O percentual de habituais foi medido e comparado com a régua de 5%?
- O caminho do hábito saiu dos dados dos fiéis, e não da opinião do time?
- A mudança empurra os novos para esse caminho e será medida por coorte?
- O caminho do hábito leva a resultado real para o usuário, e não só a mais tempo de uso?

## Na agência
- **Frente A, carteira de clientes:** defina cliente engajado (ex.: abre o painel toda semana e comparece à reunião). Cruze com renovação. Se quem conectou o CRM no primeiro mês renova bem mais, conectar o CRM vira etapa obrigatória do onboarding.
- **Frente C:** na comunidade da agência, veja o que os membros ativos no terceiro mês fizeram na primeira semana (se apresentaram, foram a uma live, postaram uma dúvida). Coloque isso no roteiro de boas-vindas.
- **Frente B:** no app de delivery de um cliente, teste se quem faz o segundo pedido em até 7 dias vira habitual. Se sim, a agência desenha a campanha do segundo pedido.
- Rode sempre com os dados reais da carteira. Sem dado, registre a hipótese e comece a medir.

## Conecta com
HE-01 (fase a melhorar), HE-02 (frequência esperada), HE-12 (onboarding redesenhado), missão RT (Retenção e Receita Recorrente).

<!-- card HE-14 -->
meta: id=HE-14 | nome=Onde Nascem Hábitos | termo_original=Habit-Forming Opportunities | missao=Hábito e Engajamento | origem=Nir Eyal, Hooked (2014) | card_versao=1.0.0

# HE-14 · Onde Nascem Hábitos (Habit-Forming Opportunities)

**Use quando:** buscar ideia de serviço, produto digital, funcionalidade ou formato de entrega com potencial de uso recorrente, ou decidir onde a agência deve inovar.
**Aciona com:** ideia de produto, novo serviço, produto digital da agência, oportunidade, tendência, nova tecnologia, inovar na entrega, software próprio.

## A ideia em uma linha
Boas apostas de hábito costumam nascer em quatro lugares: no incômodo da sua própria operação, em costumes novos que poucos clientes já têm, em mudanças no canal ou formato com que as pessoas usam tecnologia e em ferramentas que acabaram de baratear uma tarefa.

## Entradas
1. Tarefas que o time da agência repete toda semana e preferia não fazer.
2. Usos fora do padrão vistos na carteira: o que alguns clientes fazem por conta própria.
3. Canais e formatos que ganharam espaço na rotina do cliente (voz, assistente de IA, mensageria, celular).
4. Ferramentas que ficaram acessíveis há pouco (IA, APIs, automação).

## Execução
1. **Comece dentro de casa (espelho).** Liste as rotinas da agência que doem: montar relatório, cobrar aprovação, conferir verba, responder a mesma dúvida. Quem vive a dor todo dia tem um usuário de teste à mão, o próprio time. Marque as que outras agências também sofrem.
2. **Garimpe a carteira (comportamento nascente).** Procure o que só um punhado de clientes faz por conta própria: mandar áudio em vez de texto, pedir o número da semana no grupo, manter planilha paralela. Faça a conta: quantos fazem (ex.: 3 de 40) e quantos têm a necessidade por trás (ex.: 30 de 40). Poucos fazendo e muitos precisando é semente, mesmo com cara de mania.
3. **Olhe para o canal (mudança de interface).** Liste os canais onde o cliente passa o dia e marque os que a sua entrega ainda não ocupa. Para cada um, conte os passos que sumiriam se ela estivesse lá (logar, abrir o painel, achar o número). Às vezes basta mudar a entrega de lugar, sem tecnologia nova. E o inverso: que mudança de canal pode tornar obsoleto o que você vende hoje?
4. **Cruze dor e ferramenta (tecnologia habilitadora).** O ganho da agência pequena está na ponta: a base técnica já existe e falta alguém aplicá-la a um problema concreto. Para cada dor da lista, aponte em qual fase do ciclo (HE-01) a ferramenta recente mexe: corta passos da ação, cria um gatilho a mais por semana ou deixa a recompensa mais visível. Se não mexe em nenhuma, é moda.
5. **Junte as candidatas** numa lista única, com a origem de cada uma e quantos clientes já mostram o comportamento.
6. **Filtre** pela Zona do Hábito (HE-02) e pela Matriz de Manipulação (HE-11). Prioridade para o que o próprio time usaria (adaptação AIL).
7. **Valide pequeno.** Rascunhe o ciclo das sobreviventes (HE-01) e rode um piloto com usuários reais antes de construir (HE-13).
8. **Feche a conta do negócio.** Hábito sozinho não paga a operação: defina como a ideia gera receita (Escada de Valor, OF-05) e como chega a novos clientes antes de investir.

## Saída
Tabela: origem (espelho, nascente, interface, tecnologia) | comportamento | frequência | quem já faz | veredito Zona | veredito ético | próximo teste.

## Checagem (check)
- A ideia nasce de um incômodo real observado, e não de moda?
- Há evidência de pessoas que já fazem esse comportamento, mesmo que poucas?
- Está claro o que ficou mais fácil (tecnologia ou interface) para justificar o momento?
- A ideia passou pela Zona do Hábito e tem modelo de receita pensado?
- Quem propõe usaria a solução, e ela melhora a vida de quem vai usar?

## Na agência
- **Espelho, frente C:** a agência monta relatório na mão toda semana. A ferramenta interna que resolve isso pode virar produto para outras agências.
- **Nascente, frente B:** alguns clientes finais já pedem orçamento por áudio. Um fluxo de atendimento por áudio com resumo automático pode virar serviço da agência.
- **Interface, frente A:** assistentes de IA e mensageria mudam como o cliente consome dados. Um resumo semanal por áudio pode substituir o painel que ninguém abre. Detalhes na missão IA (IA e Serviços).
- **Antes de investir:** rode o ciclo completo e um teste de hábito pequeno com 5 a 10 clientes (adaptação AIL).

## Conecta com
HE-01 (rascunho do ciclo), HE-02 (filtro de frequência e utilidade), HE-11 (filtro ético), HE-13 (validação), OF-01 (mercado faminto), missão IA (IA e Serviços).
