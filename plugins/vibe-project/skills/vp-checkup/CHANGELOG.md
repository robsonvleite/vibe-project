# Changelog

## 2.1.0 · 2026-12-01
Convertida para vp- (Vibe Project, MIT), comandos em inglês e português.

- Nome `vp-checkup`, produto "Checkup", licença MIT
- Logos em imagem removidos do PDF: wordmark em texto "Checkup." e rodapé "By @robsonvleite"
- Página 9 virou "próximo passo" neutro, sem CTA de venda nem URL fixa
- Travas de marca e de rodapé removidas (incompatíveis com MIT)
- Nota de licença OFL das fontes Figtree em `assets/fonts/OFL.txt`

## 2.0.0 · 2026-10-18
Renomeada com o prefixo de skill compartilhada. Quem chamava pelo nome antigo passa a usar o novo.

## 1.5.0 · 2026-10-05
Novo nome e PDF redesenhado.

- Produto renomeado: selo da capa, rodapés, página 2, página 9 e nome do arquivo
- No PDF, "sua agência" virou **"sua operação"** em todas as páginas
- Texto mínimo de 15px em todas as páginas, rodapé legal em 12px, sem espaçadores entre blocos
- Gráficos novos: régua do múltiplo (capa), ciclo de vida do cliente (retrato), composição
  Performance x Eficiência e barras valor, preço e âncora (valor), faturamento em contratos e
  medidores de dependência (risco), origem dos últimos 5 clientes com ícones (demanda),
  ordem de ataque (veredito) e projeção com eixo e rótulos (projeção)
- BUG: página 6 trazia "5 de 5 por indicação" fixo no HTML. Agora segue a resposta
- BUG: na página 4, a barra de faturamento estourava a página quando o valor era menor que
  o faturamento
- BUG: página 8 tinha "os mesmos 7 clientes" fixo no texto
- BUG: textos fixos que contradiziam as respostas (retrato "100% recorrente", notas e selos
  de risco, citação de carteira concentrada, prazo do gargalo 02) foram trocados por frases
  geradas a partir dos números
- BUG: frase quebrada na capa ("mais caro está sair da cama")
- BUG: textura de fundo em gradiente CSS, proibida nas regras de render de PDF. Agora é SVG
- "R$" não quebra mais de linha longe do número
- Auto-ajuste por página e aviso do `render.py` quando o texto passa do tamanho
- Linhas da tabela de valor com títulos curtos: Receita nova gerada, Recuperação de base,
  Verba que parou de queimar, Atendimento poupado

## 1.4.1
- Autoria em nome de Robson V. Leite

## 1.4.0
- Skill renomeada

## 1.3.1 · 2026-08-25
- Perguntas do bloco 2 deixaram de ser ambíguas: agora dizem para quem o resultado vai
  ("quantos pacientes novos você gera para um cliente seu"). Antes o dono de agência podia
  entender que a pergunta era sobre a carteira dele
- Tabela de tradução por nicho passou a trazer a palavra do cliente final (paciente, aluno,
  segurado), com quatro nichos novos
- Formulação alternativa para nicho sem palavra própria, onde os dois lados são "cliente"

## 1.3.0 · 2026-08-25
Correção crítica no cenário corrigido.

- BUG: quando a agência não media Performance, o múltiplo desabava e a âncora de 3x
  calculava um preço justo ABAIXO do praticado. O resultado era gap zero, custo anual zero
  e uma projeção que caía em vez de subir, mandando a agência reduzir o preço
- Novo piso: o cenário corrigido nunca cobra menos que 1,5x o ticket de hoje
- Entradas por canal ativo passam a escalar com a carteira (40%, mínimo 5), então a
  projeção cresce pelo menos 100% em qualquer tamanho de agência
- O número do veredito virou o custo de oportunidade em 12 meses, com rótulo explícito
- Gargalo 01 ganhou dois regimes: "Preço desancorado do valor" quando o valor é medido, e
  "Valor entregue sem prova" quando não é
- Card da capa deixa de mostrar R$ 0 quando não há gap: vira o potencial mensal

## 1.2.0 · 2026-08-25
14 perguntas, formato de título com dica em itálico, Eficiência derivada sem pergunta nova,
tratamento de zeros.

## 1.1.0 · 2026-08-24
Usuário deixa de estimar valor entregue; vocabulário traduzido por nicho.

## 1.0.0 · 2026-08-24
Primeira versão.
