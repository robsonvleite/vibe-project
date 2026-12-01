# Modo update (/vp-ail update) · protocolo de treino

Transforma um livro novo em cards e entrega a nova versão da skill pronta para instalar. Siga na ordem. Não pule o portão de direitos.

## 0. Pré-requisitos

- Execução de código (shell e Python 3). Sem isso, diga: "O modo update (/vp-ail update) precisa de um ambiente com execução de código (chat com execução de código ligada, Cowork ou Claude Code)." e pare.
- Uma pasta de trabalho da sessão. Tudo acontece numa cópia. Nunca edite a pasta instalada da skill.
- Layout fixo da pasta de trabalho, usado em todos os comandos abaixo:
  ```
  trabalho/
    vp-ail/        cópia da skill (é aqui que você edita e roda os scripts)
    fonte/          texto do livro (nunca entra no ZIP, é apagado no fim)
  ```

## 1. Receber a fonte

- Aceita PDF, EPUB, DOCX, TXT ou MD, inclusive arquivos AIL antigos (com selos de página): nesse caso, ignore cabeçalho e selos.
- Use o anexo da conversa ou o arquivo de uma pasta já conectada. Se não houver, peça: "Anexe o livro aqui no chat." Nunca peça caminho digitado.
- Confirme em uma linha: título, autor, ano e idioma.

## 2. Copiar a versão instalada

1. Localize a skill instalada:
   `find / -path /proc -prune -o -type f -name SKILL.md -path "*vp-ail*" -print 2>/dev/null`
2. Se houver mais de uma, use a de maior `version` no frontmatter.
3. Copie a pasta inteira para `trabalho/vp-ail/` e anote a versão atual.
4. Não encontrou: peça o ZIP da versão atual anexado e descompacte em `trabalho/`.

## 3. Extrair o texto

- Salve em `trabalho/fonte/livro.txt`. A pasta `fonte/` nunca entra no ZIP.
- PDF: `pdftotext -layout arquivo.pdf trabalho/fonte/livro.txt`. EPUB e DOCX: `pandoc` ou biblioteca Python equivalente.
- Quase tudo vazio: o PDF é escaneado. Avise. Rode OCR só se a ferramenta existir e a pessoa aceitar. Senão, pare.

## 4. Ler e mapear o executável

Leia o livro inteiro. Separe:

| Fica (vira card) | Sai (descartado) |
|---|---|
| Fórmula ou conta | História, biografia, bastidores |
| Sequência de passos | Depoimentos e elogios |
| Critério de decisão, regra de bolso | Opinião sem método |
| Classificação em tipos | Motivação e discurso |
| Checklist | Propaganda de outros produtos |
| Estrutura de mensagem, roteiro ou página | Exemplos, casos e números do autor |

Um card por framework. Framework grande demais para 4.500 caracteres vira dois cards em sequência.

## 5. Classificar contra o catálogo

Leia `CATALOGO.md`, o `INDICE.md` da missão envolvida e os cards dela. Para cada framework:
- **Novo:** não existe card com a mesma ideia. Recebe o próximo ID livre da missão.
- **Reforço:** já existe card com a mesma ideia. Acrescente ao card o que for realmente novo, some a origem no frontmatter (`origem: Autor A, Obra A (ano); Autor B, Obra B (ano)`) e suba `card_versao`.
- **Conflito:** o autor novo recomenda o contrário de um card existente. Registre no card uma seção "Divergência" com as duas posições e quando usar cada uma.

Missão: use uma existente. Missão nova só se nenhuma servir (código de 2 letras que não exista). Criar uma missão exige atualizar a descrição do `SKILL.md`.

Mostre o plano à pessoa antes de escrever, em uma tabela: ID | card | missão | novo, reforço ou conflito. Uma confirmação só. Se ela não estiver presente, siga com o plano e registre a decisão no resumo final.

## 6. Escrever os cards

Use o modelo de card do anexo no fim deste arquivo. Regras inegociáveis:
- Palavras próprias, a partir do conceito. Nunca traduza nem adapte frase do livro. Feche o livro mentalmente e escreva como se explicasse para um dono de agência.
- Nenhuma citação. Termo original só para nome de framework (até 5 palavras).
- Exemplos novos, no contexto de agência ou serviço digital. Nunca os exemplos, histórias ou números do autor.
- Máximo de 4.500 caracteres no corpo de cada card. Isso garante que o card executa sem substituir o livro.
- Operacionalização que não é do autor leva "(adaptação AIL)".
- Se o autor sugere algo enganoso (motivo inventado, escassez falsa), o card registra a versão verdadeira.
- Sem travessão.

Conta nova que se repete: acrescente um subcomando à calculadora da missão dentro de `scripts/calc.py` (dicionário MODULOS; missão sem calculadora ganha uma entrada nova) e cite o comando no card como `scripts/calc.py <missao> <subcomando>`. A skill tem limite de 200 arquivos no upload: não crie script novo em arquivo separado.

## 7. Portão de direitos

Rode de dentro de `trabalho/vp-ail/`:
```
python3 scripts/checa_direitos.py ../fonte/livro.txt missoes/
```
- Bloqueia qualquer sequência de 8 ou mais palavras iguais à fonte e qualquer card acima do limite.
- Reprovou: reescreva o trecho apontado e rode de novo até passar.
- O script pega cópia literal, não pega tradução. Card em português contra livro em inglês quase sempre passa, mesmo traduzido. Por isso a releitura manual é obrigatória e vem antes do passo 8:
  1. Para cada card, abra o trecho do livro de onde ele saiu e leia os dois lado a lado.
  2. Pontos de risco, confira um a um: listas de fim de capítulo ("faça agora", resumos, checklists), exercícios e perguntas do autor, modelos de frase ("toda vez que...", "eu ajudo X a..."), citações de terceiros, histórias e exemplos do autor.
  3. Tradução é: mesma ideia, mesma ordem, mesma formulação. Reescreva a partir do conceito, mude a ordem quando ela não for o próprio framework, troque o exemplo do autor por um de agência e corte a citação.
  4. Se o card for longo ou o livro grande, peça uma segunda leitura independente (outra sessão ou outro agente) antes de empacotar.

## 8. Atualizar a skill

1. `missoes/<pasta>/INDICE.md`: linhas dos cards novos e receitas novas ou ajustadas, incluindo a receita **Auditar** da missão. Missão nova ganha pasta e INDICE.md no mesmo formato das outras.
2. `CATALOGO.md`: linha da missão (o que cobre, caminho do INDICE.md). Pedido que passou a ser disputado por duas missões ganha linha na tabela "Pedidos que mais de uma missão disputa", e a receita repetida sai do INDICE.md. Confira se alguma linha existente deve trocar um card pelo card novo.
3. `SKILL.md`: se uma missão foi criada, acrescente os gatilhos dela na `description` (limite de 1.024 caracteres; enxugue as outras se precisar, sem perder nenhuma missão).
4. Versão: MINOR para livro novo (1.0.0 → 1.1.0), PATCH para correção (1.1.0 → 1.1.1), MAJOR para mudança de estrutura. Atualize `version` no frontmatter (a `description` não leva prefixo de versão).
5. `FONTES.md`: linha da fonte e linha no histórico de versões.

## 9. Validar

Rode de dentro de `trabalho/vp-ail/`:
```
python3 scripts/valida_skill.py .
```
Tem que sair sem erro. Corrija e rode de novo. O validador também barra a skill acima de 200 arquivos (limite de upload do claude.ai) e avisa acima de 180.

## 10. Empacotar

- Nome: `vp-ail-x.y.z.zip`, sem "v" antes do número.
- Dentro do ZIP, uma pasta só: `vp-ail/`. Nunca inclua `fonte/`, `trabalho/` ou arquivos de sistema.
- Ex.: `cd trabalho && zip -r ../vp-ail-2.0.0.zip vp-ail -x "*/fonte/*" "*.DS_Store" "*/__pycache__/*"`

## 11. Apagar a fonte

Apague `trabalho/fonte/` e qualquer cópia do livro criada na sessão. Confirme que não sobrou: `find trabalho -name "livro*"`.

## 12. Entregar

- Envie o ZIP para a pessoa.
- Diga, em poucas linhas: versão nova, cards criados, cards reforçados, conflitos registrados, missão criada (se houver).
- Instrução final: "Suba o ZIP em Configurações > Skills, substituindo a versão anterior. A nova versão passa a valer em todos os chats, Projetos e no Claude Code."
- A skill não consegue se instalar sozinha. Não diga que instalou.

## Anexo · Modelo de card

Cada arquivo de `missoes/<pasta>/` guarda até 4 cards em sequência e se chama pelo intervalo: `XX-01-a-XX-04.md`. O arquivo abre com o título `# Cards XX-01 a XX-04 · Nome da missão` e uma linha explicando que cada bloco é independente. Cada card começa com o marcador e a linha meta, nesta ordem:

```
<!-- card XX-00 -->
meta: id=XX-00 | nome=Nome do framework em português | termo_original=Original Framework Name | missao=Nome da missão | origem=Autor, Título da obra (ano) | card_versao=1.0.0
# XX-00 · Nome em português (Original Framework Name)

**Use quando:** situações reais em que este card é o certo, em uma ou duas linhas.
**Aciona com:** palavras e pedidos típicos, separados por vírgula.

## A ideia em uma linha
O princípio central, em palavras próprias. Uma ou duas frases.

## Entradas
O que a IA precisa saber antes de executar. Lista numerada, cada item com o que perguntar.

## Execução
Passos numerados, cada um começando com verbo. Contas com fórmula explícita e, se houver, o comando de `scripts/calc.py <missao>`. Marque com "(adaptação AIL)" tudo que for operacionalização da AIL e não do autor.

## Saída
O formato exato da entrega: tabela, lista, texto pronto, números.

## Checagem (check)
4 a 6 perguntas de sim ou não que auditam uma peça contra este card. No modo check viram nota 10, 5 ou 0. Elemento ausente por inteiro é tratado pelo SKILL.md (uma linha "elemento ausente"), então as perguntas podem assumir que o elemento existe. Se o card tiver risco ético (prova, escassez, manipulação, hábito), uma pergunta cobre esse risco.

## Na agência
Como aplicar no contexto de dono de agência ou profissional digital que vende serviço. Exemplos novos, nunca os do autor.

## Conecta com
IDs de outros cards e o motivo, em uma linha.

<!--
Seções opcionais, entre "Checagem" e "Na agência", só quando o framework pede:
- "## Defesa": como reconhecer e se proteger quando o mesmo princípio é usado contra você ou contra o cliente (cards de persuasão).
- "## Regras do <tema>": limites que valem para todos os passos (ex.: regras do downsell).
Nenhuma outra seção nova sem atualizar este modelo.
-->

<!--
Regras de escrita (apagar este bloco no card final):
- Palavras próprias, a partir do conceito. Nunca traduza nem adapte uma frase do livro.
- Nenhuma citação. Termo original só para nome de framework (até 5 palavras).
- Exemplos novos. Nunca os exemplos, histórias ou números do autor.
- Máximo de 4.500 caracteres no corpo.
- Sem travessão.
-->
```

Card novo entra no último arquivo da missão enquanto ele tiver menos de 4 cards; cheio, abre um arquivo novo. Ao mudar de arquivo, renomeie o intervalo e atualize a coluna Arquivo do INDICE.md.
