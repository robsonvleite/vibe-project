---
name: vp-quality-gates
version: 1.1.0
description: "Portões de qualidade para projetos JavaScript e TypeScript. Instala regras de lint que pegam o que a revisão deixa passar (arquivo grande demais, console solto, tela importando o banco direto, função complexa demais), mede quanto o projeto já viola antes de travar qualquer coisa e define a checagem antes de toda entrega. Comandos: report (relatorio, só mede), install (instalar, com a linha de base medida), split (dividir, quebra arquivos acima do limite) e burn (queimar, zera os avisos em ondas sem mudar comportamento). Limite padrão de 350 linhas por arquivo. USE ESTA SKILL quando a pessoa digitar /vp-quality-gates, pedir \"quality gates\", \"set up lint\", \"file too large\", \"clean up lint warnings\", \"portões de qualidade\", \"configurar o lint\", \"limpar os avisos do lint\" ou quiser saber o quanto o código está saudável. Funciona sozinha, só com ESLint 9 e regras nativas."
---

# vp-quality-gates

Portão de qualidade é uma regra que a máquina confere sozinha, toda vez. Ele existe para que a revisão humana
gaste tempo com o que importa, e não com arquivo de 900 linhas ou `console.log` esquecido.

O que a pessoa escreveu depois de `/vp-quality-gates` define o modo. Sem texto, comece pelo **REPORT**.

## Comandos

| Comando (padrão) | Em português | O que faz |
|---|---|---|
| `/vp-quality-gates report` | `/vp-quality-gates relatorio` | Só mede, não muda nada |
| `/vp-quality-gates install` | `/vp-quality-gates instalar` | Coloca as regras e o portão no projeto |
| `/vp-quality-gates split` | `/vp-quality-gates dividir` | Quebra os arquivos acima do limite |
| `/vp-quality-gates burn` | `/vp-quality-gates queimar` | Zera os avisos que ficaram |

A skill entende pedidos em inglês e em português e responde no idioma de quem pediu. Os comandos têm o conjunto completo nos dois idiomas; o inglês é o padrão.

## Os 4 modos

| Modo | Quando usar | Muda o projeto? |
|---|---|---|
| **REPORT** | Saber como o código está antes de decidir | Não. Só lê e mede |
| **INSTALL** | Colocar as regras no projeto | Sim: config do ESLint e scripts |
| **BURN** | Zerar os avisos que ficaram da instalação | Sim: código, sem mudar comportamento |
| **SPLIT** | Quebrar os arquivos acima do limite | Sim: código, sem mudar comportamento |

Ordem natural: REPORT, INSTALL, SPLIT, BURN. Um modo por vez. Ao terminar um, pare e mostre o
resultado antes de começar o próximo.

## As regras

Todas são regras nativas do ESLint 9. Nada para baixar, nenhuma regra escrita na hora.

### 1. Limite de tamanho por arquivo (`max-lines`)

- **Padrão: 350 linhas**, sem contar linhas em branco e comentários. Ajuste se a pessoa pedir.
- Abaixo de 200, a regra briga com código legítimo o tempo todo. Acima de 500, ela para de fazer pressão.
- **Arquivo de produção: `error`.** Arquivo grande é barato de medir e caro de deixar crescer.
- **Teste: `warn`.** Teste gigante merece aviso, não bloqueio.
- **Fora da conta:** arquivos gerados (tipos do banco, catálogos de tradução, saída de build), arquivos de dados
  (seed, fixture, dados de demonstração), arquivos só de declaração de tipos e os que só reexportam outros
  (`export * from`). Nenhum deles tem lógica própria. Cada exceção entra num bloco da config com o motivo escrito.

### 2. Nada de `console` direto (`no-console`)

- `console.log` no código de produção vira log perdido ou dado vazando. Todo log passa pelo módulo de log do
  projeto (o *logger*).
- **`error`** em todo o código, **desligada** só no arquivo do logger e nos testes.
- Sem logger no projeto: avise e sugira criar um (a skill `vp-bootstrap` tem um modelo pronto).

### 3. Tela não fala direto com o banco (`no-restricted-imports`)

- Componente e página não importam o cliente do banco nem o cliente com chave de administrador. Dado passa por
  uma camada de servidor (server action, rota de API, módulo de dados).
- **`error`**, aplicada só nas pastas da camada de tela.
- Sem cliente de banco no projeto: não invente a fronteira. Remova a regra e diga por quê.

### 4. Orçamento de complexidade

Pressão, não bloqueio. Todas em **`warn`**, só no código de produção:

| Regra | Valor | O que segura |
|---|---|---|
| `complexity` | 12 | Caminhos possíveis dentro de uma função |
| `max-depth` | 4 | Blocos aninhados (`if` dentro de `if`...) |
| `max-params` | 4 | Parâmetros por função (vale até em teste) |
| `max-lines-per-function` | 150 | Tamanho de uma função só |
| `max-nested-callbacks` | 3 | Callback dentro de callback |

### 5. Sempre erro, nunca gosto

`no-var`, `prefer-const`, `no-empty` (com `catch` vazio permitido), `eqeqeq` e, em TypeScript,
`@typescript-eslint/no-unused-vars` (com o prefixo `_` como saída, no lugar de desligar a regra).

## Modo REPORT (só lê)

Promessa: **nenhum arquivo do projeto muda.** Nada de `--fix`, formatação, instalação, build ou typecheck que
grave cache dentro do repositório.

1. **Leia o projeto:** se é monorepo (e quais pacotes têm lint), gerenciador de pacotes, versão do ESLint, se é TypeScript, onde fica o código, quais
   pastas são tela, qual arquivo exporta o cliente do banco, se existe logger.
2. **Meça o tamanho dos arquivos.** Liste os arquivos de código versionados e conte as linhas sem as em branco:
   ```bash
   git ls-files '*.ts' '*.tsx' '*.js' '*.jsx' | while read f; do
     printf '%s %s\n' "$(grep -cv '^[[:space:]]*$' "$f")" "$f"; done | sort -rn | awk '$1 > 350'
   ```
   Tire da lista os gerados, os testes e os que só reexportam. Diga que a conta inclui comentários (o número
   real do ESLint sai um pouco menor).
3. **Procure as outras violações** com `grep`: `console.` fora do logger e dos testes, importação do cliente do
   banco dentro das pastas de tela.
4. **Se o ESLint já estiver configurado**, rode sem cache e com a saída fora do repositório:
   `npx eslint . --no-cache --format json > /tmp/lint.json`. Se não puder rodar sem gravar nada, não rode.
5. **Entregue o relatório:**
   - regras que o projeto já tem e o que falta;
   - arquivos acima do limite, do maior para o menor, com o número de linhas;
   - violações de cada regra, com contagem e exemplos (caminho e linha);
   - a recomendação: quais regras entrariam como `error` (zero violações) e quais como `warn` (com a
     contagem como linha de base);
   - o que o relatório não conseguiu medir e por quê.

## Modo INSTALL

1. **Leia o projeto** como no passo 1 do REPORT e mostre o que achou antes de mudar qualquer coisa.
   ESLint 8 ou mais antigo: pare e avise. A config abaixo usa o formato do ESLint 9.
2. **Instale só o que falta:** `eslint@^9` e `@eslint/js@^9` (a mesma versão principal nos dois, senão a
   instalação quebra) e, em TypeScript, `typescript-eslint`.
3. **Junte as regras à config existente.** Preserve o que o projeto já tem (preset do Next.js, regras próprias).
   Modelo, para ajustar aos caminhos reais:
   ```js
   // eslint.config.mjs
   const MAX_LINES = 350;
   const tests = ["**/*.{test,spec}.{ts,tsx,js,jsx}", "**/__tests__/**", "**/tests/**"];

   export default [
     // ...a config que o projeto já tem vem antes
     {
       files: ["src/**/*.{ts,tsx,js,jsx}"],
       rules: {
         "max-lines": ["error", { max: MAX_LINES, skipBlankLines: true, skipComments: true }],
         "no-console": "error",
         complexity: ["warn", 12],
         "max-depth": ["warn", 4],
         "max-params": ["warn", 4],
         "max-lines-per-function": ["warn", { max: 150, skipBlankLines: true, skipComments: true }],
         "max-nested-callbacks": ["warn", 3],
         "no-var": "error",
         "prefer-const": "error",
         "no-empty": ["error", { allowEmptyCatch: true }],
         eqeqeq: ["error", "always"],
       },
     },
     {
       files: ["src/app/**/*.tsx", "src/components/**/*.tsx"],
       rules: {
         "no-restricted-imports": ["error", {
           paths: [{ name: "@/lib/supabase/admin", message: "A tela não usa a chave de admin. Busque o dado no servidor." }],
         }],
       },
     },
     { files: ["src/lib/logger.ts"], rules: { "no-console": "off" } },
     {
       files: tests,
       rules: {
         "max-lines": ["warn", { max: MAX_LINES, skipBlankLines: true, skipComments: true }],
         "no-console": "off",
         "max-lines-per-function": "off",
         "max-nested-callbacks": "off",
       },
     },
     { ignores: [".next/**", "dist/**", "**/database.types.ts", "**/*.generated.*"] },
   ];
   ```
   Duas armadilhas silenciosas:
   - **Ordem dos blocos:** o bloco que desliga uma regra vem **depois** do que liga. No ESLint 9, o último bloco
     ganha; um `off` colocado antes é ignorado sem aviso.
   - **Caminhos reais:** troque `src/`, as pastas de tela, o arquivo do logger e o cliente do banco pelos do
     projeto. Regra apontando para pasta que não existe passa sempre e não protege nada.
4. **Scripts:** `"lint": "eslint ."` e `"lint:fix": "eslint . --fix"`. Mantenha os nomes que já existirem.
   Não crie hook de Git.
5. **Meça e escolha a severidade.** Rode o lint e conte as violações de cada regra nova:
   - zero violações: fica em `error`;
   - com violações: desce para `warn`, com a contagem num comentário ao lado. Essa é a linha de base. A
     migração termina quando a contagem chega a zero e a regra volta para `error`.
   Portão que nasce vermelho por causa de código antigo vira barulho, e alguém desliga.
6. **Não corrija nada.** Instalar e medir é o trabalho inteiro. Nunca suba o limite para um arquivo passar.
7. **Entregue:** regras instaladas e puladas (com o motivo), contagem por regra, quais estão em `warn` com
   linha de base, arquivos acima do limite e os comandos para rodar o lint.

## Modo SPLIT

Refatoração que preserva comportamento. Não é reescrita nem funcionalidade nova.

1. **Lista real:** rode o lint agora e liste os arquivos acima do limite, do maior para o menor. Nunca use
   número de memória.
2. **Lote:** pegue os 3 maiores (ou o número que a pessoa pedir). Para cada um, antes de editar, diga em uma
   frase o que ele faz, onde vai cortar e quais nomes outros arquivos importam dele.
3. **Corte pela responsabilidade, nunca pelo número de linhas.** Procure, nesta ordem:
   - regra de negócio misturada na tela ou na rota: vira um módulo de serviço;
   - bloco de tela repetido: vira um componente;
   - acesso a dados (consultas, chamadas ao banco): vira um módulo de dados;
   - grupo de funções que servem a um conceito só: vira um utilitário com nome desse conceito.
   Arquivo sem costura natural fica como está: diga "sem costura natural" e deixe a pessoa decidir. Um
   `utils.ts` ou `helpers.ts` com as sobras é fracasso, não resultado.
4. **Preserve a interface:** os nomes que o arquivo exportava continuam existindo, com a mesma assinatura. O
   jeito mais seguro é o arquivo original virar um módulo fino que reexporta dos novos.
5. **Um arquivo por vez:** divida, rode typecheck, testes e lint, confirme que o arquivo saiu da lista e que
   nenhuma violação nova apareceu. Só então passe para o próximo. Cuidado com a troca de uma violação por
   outra: a função extraída pode estourar o limite no arquivo novo ou mudar um tipo inferido.
6. **Pare no fim do lote** e entregue: arquivos divididos e o corte de cada um, arquivos deixados e o motivo, e
   a lista atualizada do lint.

## Modo BURN

Zerar os avisos que ficaram em `warn`, sem mudar o que o sistema faz.

1. **Contagem real:** rode o lint e mostre o total de avisos por regra e por arquivo.
2. **Ache o trecho caro.** Normalmente é uma regra concentrada em poucos arquivos difíceis. Mostre os números
   e ofereça 3 caminhos, esperando a resposta só para esse trecho:
   - **A. Corrigir tudo** (padrão, se a pessoa não responder);
   - **B. Corrigir a maior parte** e deixar o resto como dívida visível (comentário com o motivo), nunca
     silenciada;
   - **C. Mudar a regra.** Isso é mudança de config, não correção de código. Diga isso com todas as letras.
3. **Critério de pronto em comandos:** lint com zero avisos na regra, typecheck limpo, testes verdes. Correção
   que não é mecânica (extrair, renomear, mover) sai do lote e vira item separado para revisão humana.
4. **Ondas:** agrupe as correções em ondas de arquivos que não se cruzam. Cada tarefa diz os arquivos e as
   armadilhas daquela regra; quem executa uma tarefa só vê a descrição dela.
5. **Checklist final, marcado só rodando o comando de novo:** lint, typecheck, testes e build; lista de todo
   `eslint-disable` acrescentado, com o motivo (ou "nenhum"); lista das correções não mecânicas separadas.

## Portão de entrega

A checagem que roda antes de dizer "pronto", em qualquer tarefa:

1. `lint` sem erro novo;
2. typecheck limpo;
3. testes verdes;
4. build passando;
5. nenhum arquivo novo acima do limite;
6. nenhum `eslint-disable` sem motivo escrito ao lado.

Item que não passou não vira "quase pronto": volta para a lista de pendências com o que falta.

---

Parte do [Vibe Project](https://github.com/robsonvleite/vibe-project), by [@robsonvleite](https://instagram.com/robsonvleite). Licença MIT.
