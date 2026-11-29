---
name: vp-usage
version: 1.0.1
description: "Mostra quanto custam os tokens do Claude Code, em dólar pelo preço de API, por dia, por sessão e por mês, com destaque para a sessão atual. USE ESTA SKILL quando a pessoa digitar /vp-usage ou perguntar 'quanto gastei', 'quanto custou', 'custo de tokens', 'custo da sessão', 'gasto do mês', 'ccusage'. Não confundir com o /usage nativo, que mostra só a porcentagem da assinatura."
---

# vp-usage · custo de tokens

Rode o script desta skill e mostre a saída **exatamente como ela vem**, dentro de um bloco de código.
Não recalcule, não arredonde e não some números por conta própria.

O script fica em `scripts/report.py`, dentro da pasta desta skill (o caminho completo aparece quando a
skill carrega, em "Base directory"):

```bash
python3 "<pasta desta skill>/scripts/report.py"
```

Opções, se a pessoa pedir outro recorte:
- `--dias N` · quantos dias na lista diária (padrão 7)
- `--sessoes N` · quantas sessões mais caras do mês (padrão 5)
- `--meses N` · quantos meses (padrão 3)

Depois do bloco, no máximo duas linhas:
1. Se a sessão atual passou de US$ 20, sugira fechar e continuar numa sessão nova
   (o que falta vai para o `plan.md`), porque sessão longa relê o contexto inteiro a
   cada mensagem.
2. Se a leitura de cache domina o gasto, diga isso em uma frase.

## Regras

- O valor é o **preço de API** dos tokens. Na assinatura, é o que sairia se fosse pago
  por token, não o que foi cobrado. Nunca apresente como fatura.
- Precisa de Python 3 e Node (npx). A primeira execução baixa o ccusage e pode levar uns 20 segundos.
- O script não usa `--offline` de propósito: a tabela de preços embutida não conhece
  modelos novos, que sairiam com custo zero.
- Se o script falhar, mostre a mensagem de erro e sugira `npx ccusage@latest` direto.

---

Parte do [Vibe Project](https://github.com/robsonvleite/vibe-project), by [@robsonvleite](https://instagram.com/robsonvleite). Licença MIT.
