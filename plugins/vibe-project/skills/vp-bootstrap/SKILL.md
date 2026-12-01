---
name: vp-bootstrap
version: 1.1.0
description: "Começa um projeto web do zero com a base que todo projeto sério precisa no primeiro dia: Next.js (App Router) com TypeScript estrito, Tailwind e shadcn/ui, Supabase com RLS ligado, Zod e React Hook Form, deploy na Vercel. Entrega variáveis de ambiente validadas (o app nem sobe com chave faltando), logger que esconde segredo, clientes do Supabase separados por lugar, portões de qualidade, testes e os documentos que guiam a IA (PRODUCT.md, plan.md, CLAUDE.md). Termina com o projeto rodando local e a próxima tarefa do MVP escrita. USE ESTA SKILL quando a pessoa digitar /vp-bootstrap, pedir \"start a new project\", \"bootstrap an app\", \"new Next.js app with Supabase\", \"começar um projeto\", \"criar um app novo\", \"montar a base do projeto\" ou descrever uma ideia de produto para começar do zero. Funciona sozinha; não publica nada sem o ok da pessoa."
---

# vp-bootstrap

Montar a fundação de um projeto novo: tudo que é chato de fazer depois e caro de esquecer. O que a pessoa
escreveu depois de `/vp-bootstrap` é a descrição do produto.

**A skill monta a base, não o produto inteiro.** Ela termina com o projeto rodando local, a fundação conferida
e a primeira tarefa do MVP escrita no `plan.md`.

## Comandos

| Comando | O que faz |
|---|---|
| `/vp-bootstrap <descrição do produto>` | Ver abaixo. Sem texto depois, a skill pergunta. |

Um comando só, igual nos dois idiomas. A skill entende pedidos em inglês e em português e responde no idioma de quem pediu.

## 1. Entender o produto

Com a descrição da pessoa, escreva o `PRODUCT.md`: problema, para quem, o MVP (o mínimo que já resolve), os
fluxos principais, restrições e critérios de aceite.

Pergunte **no máximo 3 coisas, todas juntas**, só se a resposta muda a base. Exemplos que mudam: o app tem
login? Vários clientes no mesmo sistema (multi-tenant)? Idioma e moeda? O que faltar vira suposição marcada
no `PRODUCT.md`, fácil de trocar depois.

## 2. Criar o projeto

1. **Pasta:** a que a pessoa indicar, ou uma nova com o nome do projeto. Nunca por cima de uma pasta com
   arquivos sem perguntar.
2. **Next.js**, na versão estável atual (confira a documentação oficial antes; flags mudam):
   ```bash
   npx create-next-app@latest <nome> --ts --tailwind --eslint --app --src-dir --import-alias "@/*"
   ```
3. **TypeScript estrito:** `"strict": true` no `tsconfig.json` (e `noUncheckedIndexedAccess`, se a pessoa
   aceitar o rigor).
4. **shadcn/ui:** `npx shadcn@latest init` e só os componentes que o MVP usa.
5. **Dependências da base:**
   ```bash
   npm i @supabase/supabase-js @supabase/ssr zod react-hook-form @hookform/resolvers server-only
   npm i -D vitest
   ```

## 3. Variáveis de ambiente validadas

O app **não sobe** com variável faltando ou errada. O erro aparece na hora, com o nome da variável, e não
semanas depois em produção.

```ts
// src/env.ts (só servidor)
import "server-only";
import { z } from "zod";

const schema = z.object({
  NODE_ENV: z.enum(["development", "test", "production"]).default("development"),
  NEXT_PUBLIC_SUPABASE_URL: z.string().url(),
  NEXT_PUBLIC_SUPABASE_ANON_KEY: z.string().min(1),
  SUPABASE_SERVICE_ROLE_KEY: z.string().min(1),
});

const parsed = schema.safeParse(process.env);
if (!parsed.success) {
  const missing = parsed.error.issues.map((i) => i.path.join(".")).join(", ");
  throw new Error(`Variáveis de ambiente inválidas: ${missing}`);
}

export const env = parsed.data;
```

```ts
// src/env.client.ts (pode ir para o navegador)
import { z } from "zod";

export const clientEnv = z
  .object({
    NEXT_PUBLIC_SUPABASE_URL: z.string().url(),
    NEXT_PUBLIC_SUPABASE_ANON_KEY: z.string().min(1),
  })
  .parse({
    NEXT_PUBLIC_SUPABASE_URL: process.env.NEXT_PUBLIC_SUPABASE_URL,
    NEXT_PUBLIC_SUPABASE_ANON_KEY: process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY,
  });
```

Regras:
- No `env.client.ts`, escreva cada `process.env.NEXT_PUBLIC_...` por extenso. O Next só troca pelo valor o que
  está escrito assim; `process.env` inteiro chega vazio no navegador.
- Só vai para o navegador o que começa com `NEXT_PUBLIC_`. Chave de admin nunca tem esse prefixo.
- Em projeto Supabase novo, a chave pública pode se chamar *publishable key*. Ajuste o nome nos dois arquivos.
- `.env.example` versionado com os nomes e sem valores. `.env.local` no `.gitignore`.

## 4. Logger

Log estruturado (uma linha de JSON por evento), com nível e sem segredo. O resto do código nunca chama
`console` direto: chama o logger.

```ts
// src/lib/logger.ts
type Level = "debug" | "info" | "warn" | "error";
type Fields = Record<string, unknown>;

const SECRET = /pass(word)?|secret|token|key|authorization|cookie/i;
const order: Record<Level, number> = { debug: 10, info: 20, warn: 30, error: 40 };
const min = process.env.NODE_ENV === "production" ? order.info : order.debug;

function redact(fields: Fields): Fields {
  return Object.fromEntries(
    Object.entries(fields).map(([k, v]) => [k, SECRET.test(k) ? "[oculto]" : v]),
  );
}

function write(level: Level, message: string, fields: Fields = {}) {
  if (order[level] < min) return;
  const line = JSON.stringify({ level, message, time: new Date().toISOString(), ...redact(fields) });
  if (level === "error") console.error(line);
  else if (level === "warn") console.warn(line);
  else console.log(line);
}

export const logger = {
  debug: (m: string, f?: Fields) => write("debug", m, f),
  info: (m: string, f?: Fields) => write("info", m, f),
  warn: (m: string, f?: Fields) => write("warn", m, f),
  error: (m: string, f?: Fields) => write("error", m, f),
};
```

Uso: `logger.info("pedido criado", { orderId })`. Nunca registre dado pessoal sensível (documento, saúde,
cartão) nem o corpo inteiro de uma requisição.

## 5. Supabase

1. **Três clientes, cada um no seu lugar:**
   - `src/lib/supabase/client.ts`: navegador, com `createBrowserClient` e a chave pública;
   - `src/lib/supabase/server.ts`: servidor (Server Components, server actions, rotas), com `createServerClient`
     e os cookies da requisição;
   - `src/lib/supabase/admin.ts`: chave de admin, com `import "server-only"` na primeira linha. Use só quando
     não há usuário (webhook, tarefa agendada). Ele ignora o RLS, então o filtro por cliente escrito no código
     é a única proteção.
2. **Sessão:** renove a sessão a cada requisição no `middleware.ts` (no Next 16, `proxy.ts`), seguindo o guia
   atual do `@supabase/ssr`.
3. **Banco versionado:** `supabase init` e toda mudança de schema como migração em `supabase/migrations/`.
4. **RLS desde a primeira tabela**, com política por dono (`auth.uid()`) ou por cliente. Tabela sem RLS com a
   chave pública no navegador é tabela aberta.
5. **Papel do usuário** numa tabela própria ou numa claim do token emitida pelo servidor, nunca em
   `user_metadata`, que o usuário consegue editar.
6. **Tipos:** gere os tipos do banco (`supabase gen types typescript`) e use nos clientes.
7. Se o produto não tem cadastro aberto, desligue o cadastro no Auth.

## 6. Formulários

Um schema Zod por formulário, reaproveitado no navegador (React Hook Form com `zodResolver`) e no servidor (a
server action valida de novo com o mesmo schema). Validar só no navegador não protege nada.

## 7. Qualidade e testes

- Rode a skill `vp-quality-gates` no modo **INSTALAR** (limite de 350 linhas, sem `console` solto, tela sem
  acesso direto ao banco). Sem ela, deixe o ESLint do Next com `strict` e anote a pendência.
- Vitest com um teste de exemplo que roda de verdade, e o script `"test": "vitest run"`.
- Scripts no `package.json`: `dev`, `build`, `lint`, `test` e `typecheck` (`tsc --noEmit`).

## 8. Documentos que guiam a IA

- `PRODUCT.md`: o que é o produto (passo 1).
- `plan.md`: um bloco **Retomada** no topo (feito, prova, travado, próximo passo) e a lista do que falta, com a
  primeira tarefa do MVP já escrita.
- `CLAUDE.md` (ou `AGENTS.md`): a stack, os comandos, onde fica cada coisa e as regras da casa (os três
  clientes do Supabase, o logger, o env validado, RLS sempre). Curto: só o que a IA precisa e não acha
  sozinha lendo o código.
- `README.md`: como rodar local em 3 passos.

## 9. Vercel

- O deploy nasce do GitHub: repositório no GitHub, projeto na Vercel ligado a ele, cada push na `main` publica.
- Variáveis de ambiente cadastradas na Vercel por ambiente (Production, Preview, Development), com os mesmos
  nomes do `.env.example`.
- **Criar repositório, publicar e fazer deploy só com o ok da pessoa.** Sem ok, vira passo final dela.

## 10. Conferir e entregar

1. `npm run typecheck`, `npm run lint`, `npm test` e `npm run build`, uma rodada.
2. Suba o `npm run dev` e abra a página inicial no navegador, escutando erros de JavaScript.
3. Troque de propósito o nome de uma variável no `.env.local`, confirme que o app recusa subir com a mensagem
   certa e desfaça a troca.
4. Entregue um resumo curto: o que foi montado, os comandos, as suposições do `PRODUCT.md` e o checklist do que
   depende da pessoa (criar o projeto no Supabase, colar as chaves no `.env.local`, ok para o primeiro deploy).

---

Parte do [Vibe Project](https://github.com/robsonvleite/vibe-project), by [@robsonvleite](https://instagram.com/robsonvleite). Licença MIT.
