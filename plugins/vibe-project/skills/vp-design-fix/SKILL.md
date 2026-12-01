---
name: vp-design-fix
version: 1.1.0
description: "Revisão e correção de design para o Claude Code. Descobre as telas que mudaram (ou usa o alvo que você escreveu), carrega a marca e a tela de referência do projeto, passa cada revisão no lugar certo (hierarquia, espaçamento, tipografia, contraste, dados extremos, acessibilidade e movimento), corrige tudo de uma vez, tira uma rodada de prints em 1440, 390 e 360 e entrega para você aprovar. Nunca faz commit nem push. USE ESTA SKILL quando a pessoa digitar /vp-design-fix (com ou sem alvo depois, como uma rota, um componente ou \"what changed\"), pedir \"review the design\", \"fix this screen\", \"make it look good\", \"check the mobile layout\", \"revisa o design\", \"arruma essa tela\" ou \"confere o layout no celular\". Funciona sozinha; usa impeccable, break-ui, web-design-guidelines e agent-browser quando estiverem instalados."
---

# vp-design-fix

Verificar e corrigir o design do que foi feito, com as revisões na ordem certa, e só entregar quando estiver
no nível da marca. O que a pessoa escreveu depois de `/vp-design-fix` é o alvo.

## Comandos

| Comando | O que faz |
|---|---|
| `/vp-design-fix <alvo>` | Ver abaixo. Sem texto depois, a skill pergunta. |

Um comando só, igual nos dois idiomas. A skill entende pedidos em inglês e em português e responde no idioma de quem pediu.

## Antes de tudo: o que está instalado

Esta skill funciona sozinha. Quando uma skill de apoio estiver instalada, use-a no passo indicado; quando
não estiver, siga o checklist escrito aqui mesmo.

| Papel | Use, se tiver | Sem ela |
|---|---|---|
| Revisão principal | `impeccable` | Checklist 2.1 |
| Dados extremos | `break-ui` | Checklist 2.2 |
| Acessibilidade | `web-design-guidelines` | Checklist 2.3 |
| Movimento | `find-animation-opportunities`, `animate`, `review-animations` | Checklist 2.4 |
| Navegador de teste | `agent-browser` ou Playwright | Seção 4 |

## 0. Alvo

- Com alvo escrito: use ele (rota, arquivo, componente).
- Sem alvo: `git status` e `git diff --stat` mostram o que mudou. Mapeie os arquivos para as telas (rotas)
  que eles desenham. Só tela, nada de backend.

## 1. Base (antes de mexer em qualquer coisa)

1. **Marca:** procure a fonte da identidade do projeto, nesta ordem: uma skill de marca instalada
   (`<marca>-brand`), `DESIGN.md`, `design-system.html`, os tokens do Tailwind ou as variáveis CSS. Ela manda
   em cor, fonte e logo. Nenhuma skill de estilo passa por cima dela.
2. **Referência aprovada:** ache a tela ou o componente equivalente que já está no ar no projeto e anote o
   padrão: largura do container, espaçamento, botão, card, tipografia. Divergir disso é erro.
3. **Regras de texto:** leia as regras de copy do projeto (`CLAUDE.md`, `AGENTS.md`, guia de voz), se
   existirem, antes de tocar em qualquer texto.

## 2. Revisão (uma por papel, nesta ordem)

### 2.1 Revisão principal

Com `impeccable`, rode a revisão dela no alvo. Sem ela, confira:
- **Hierarquia:** um elemento dominante por tela; título, subtítulo e corpo com tamanhos claramente
  diferentes.
- **Espaçamento:** uma escala só (4, 8, 12, 16, 24, 32, 48...), sem valor solto; respiro igual entre blocos
  irmãos.
- **Largura única:** todas as seções no mesmo container; cabeçalho nunca mais estreito que o conteúdo.
- **Alinhamento:** bordas dos blocos batendo com o container; nada torto por 1 ou 2 pixels.
- **Contraste:** texto com pelo menos 4,5:1 sobre o fundo (3:1 em título grande); estado desabilitado
  troca a cor, não só a opacidade.
- **Tipografia:** no máximo duas famílias; entrelinha confortável (1,4 a 1,6 no corpo); sem palavra sozinha
  na última linha.
- **Card:** card esticado não deixa faixa vazia; o conteúdo se distribui e todo estado tem um bloco final.
- **Estados:** vazio, carregando, erro e sucesso desenhados, não só o caso feliz.

### 2.2 Dados extremos

Com `break-ui`, rode no alvo. Sem ela, teste: nome muito longo, e-mail sem ponto de quebra, nome de uma
letra, campo faltando, número enorme, lista vazia, lista com 500 itens, texto em outro idioma e emoji.
Corrija o que quebrar (`min-w-0`, `truncate` com título completo no hover, quebra de palavra, paginação).

### 2.3 Acessibilidade

Com `web-design-guidelines`, rode no alvo. Sem ela, confira: foco visível em tudo que é clicável, rótulo
em todo campo, alvo de toque de pelo menos 44px no celular, HTML semântico (botão é `button`, link é `a`),
texto alternativo em imagem que informa, ordem de tabulação lógica.

### 2.4 Movimento (só se a tela tem ou pede animação)

Use as skills de animação, se tiver. Sem elas: animação só quando ajuda a entender (entrada, troca de
estado, retorno de ação), entre 150 e 300 ms, com curva de saída suave, só `transform` e `opacity`, e
respeitando `prefers-reduced-motion`. Sem animação nova se não servir à leitura.

### 2.5 Estilo (só se não existe referência aprovada)

Escolha uma direção visual e siga até o fim. Nunca misture duas linguagens na mesma peça.

## 3. Corrigir

- Junte os achados de todas as revisões, priorize (quebra antes de leitura, leitura antes de acabamento) e
  corrija tudo de uma vez.
- Confira o `git status` antes de editar: outra pessoa ou sessão pode estar mexendo nos mesmos arquivos.
- Nada de `<br>` em texto, `text-balance` em parágrafo ou `max-width` apertado para esconder quebra ruim:
  reescreva o texto ou ajuste o tamanho.

## 4. Conferir (uma rodada, no máximo duas)

- Suba o app local, se não estiver de pé, e abra o alvo no navegador de teste (`agent-browser` ou
  Playwright), escutando `pageerror` e erros do console.
- Prints em **1440x1000, 390x844 e 360x640**. Meça no DOM o que importa: bordas dos blocos batendo com o
  container, nenhuma rolagem horizontal, nenhuma palavra sozinha na última linha.
- Corrija o que a rodada mostrou e confirme uma vez mais. Sem loop de print.
- Rode o typecheck do app.

## 5. Entregar

- Salve os prints numa pasta `screens/` fora do git (ou na pasta temporária) e mostre à pessoa.
- Resumo curto: o que estava errado, o que mudou, o que ficou para ela decidir.
- **Não faça commit nem push.** Subir só quando a pessoa aprovar os prints e pedir.

---

Parte do [Vibe Project](https://github.com/robsonvleite/vibe-project), by [@robsonvleite](https://instagram.com/robsonvleite). Licença MIT.
