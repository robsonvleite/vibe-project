# Atualizar · manter as referências vivas e o registro de vencedores em dia

> Verificado em 29/11/2026 · v1.0 · volatilidade: baixa

O conhecimento desta skill perde validade em velocidades diferentes. Esta rotina mantém os arquivos vivos sem reescrever o que não mudou. O produto final nunca é aplicado direto: é um **diff proposto** (trecho atual, trecho novo, fonte), arquivo por arquivo, que a pessoa aprova antes.

## Volatilidade por arquivo

| Arquivo | Volatilidade | Fontes primárias a checar |
|---|---|---|
| `plataforma-2026.md` | Alta | Página Out-of-Cycle Changes da Marketing API; Graph API Changelog; Meta Newsroom; Engineering at Meta (aplicações de ML); Central de Ajuda para Empresas (Advantage+, atribuição) |
| `benchmarks.md` | Alta | Release trimestral da Meta (Investor Relations): preço médio por anúncio e impressões; WordStream/LocaliQ (anual); CTC Channel Mix Benchmark; Triple Whale; Gupta Media; IAB Brasil (abril); eMarketer |
| `criativo-copy.md` | Alta | Motion Creative Benchmarks (anual); registro de vencedores da própria carteira (mensal) |
| `leitura-dados.md` | Média | Changelog da Marketing API (remoção de campo, breakdowns, versões) |
| `leitura-diagnostico.md` | Média | Mudanças de atribuição e de entrega anunciadas pela Meta |
| `api-na-pratica.md` | Média | Changelog da Marketing API; documentação do conector em uso |
| `negocio-local.md` | Média | Páginas de integração das plataformas de agenda e pedido; Perfil da Empresa no Google |
| `sinal-capi.md` | Baixa | Central de Ajuda (volume por otimização, EMQ) |
| `estrutura-conta.md` | Baixa | Central de Ajuda (estado do Advantage+) |
| `relatorios.md`, `rodada-e-log.md`, `crm-e-funil.md`, `assumir-conta.md` | Baixa | Só mudam quando a operação mudar |

## Rotina (quando a pessoa pedir "atualiza a skill" ou "/vp-traffic atualizar")

1. **Ler os cabeçalhos.** Cada referência traz `Verificado em` e volatilidade. Listar o que venceu: alta acima de 90 dias, média acima de 180.
2. **Buscar as fontes primárias** dos arquivos vencidos (tabela acima). Só entra fato com fonte primária; número só com amostra e período. Blog de ferramenta e conteúdo gerado por IA não são fonte.
3. **Comparar** o que a fonte diz hoje com o que o arquivo afirma. Três categorias: confirmado (nada muda), mudou (reescrever o trecho), novo (acrescentar com fonte e data).
4. **Propor o diff** por arquivo. Nada é aplicado sem aprovação.
5. **Aplicar o aprovado**, atualizar o cabeçalho (`Verificado em` e versão do arquivo) e acrescentar um changelog curto no fim do arquivo alterado. Mudou a skill: suba a versão no `SKILL.md` (correção: último número; conteúdo novo: número do meio).
6. **Prazos com data.** Qualquer prazo novo da Marketing API entra no calendário de `plataforma-2026.md` e ganha aviso destacado na resposta. Quebra silenciosa é a mais cara.

Onde ficam os arquivos: se a skill veio de um plugin, edite uma cópia local e mande a mudança para quem mantém o plugin (no Vibe Project, um pull request no repositório). Edição direta na pasta do plugin some na próxima atualização.

## Cadência recomendada

- **Quinzenal (5 min):** só Out-of-Cycle Changes e changelog. Prazo novo vai para o calendário.
- **Mensal (cerca de 20 min):** rotina completa, com foco em `criativo-copy.md` e no registro de vencedores.
- **Trimestral (cerca de 30 min):** `benchmarks.md` no release da Meta; `plataforma-2026.md` na versão nova da API.
- **Quando quebrar:** o arquivo afetado, no dia.

## Registro de vencedores (a fonte interna)

A fonte que mais melhora a skill não é externa. É o registro dos vencedores das suas próprias contas.

**Onde:** um arquivo por carteira, por exemplo `trafego/vencedores.md`, ou uma planilha. Sem dado de lead e sem token.

**Modelo de linha:**

```
| Data | Conta (apelido) | Vertical | Formato | Gancho | Hipótese | Evento | Custo 7d x alvo | Resultados 7d | Fatia do gasto |
```

**Quando entra:** o anúncio cumpriu o critério de vencedor do `estado.md` (no custo-alvo por 7 dias fechados com o mínimo de resultados). Também vale registrar os perdedores com o ângulo testado, para não repetir.

**O que fazer com ele, todo mês:**
1. Calcular a taxa de acerto própria por formato e por gancho (vencedores / anúncios testados).
2. Pôr ao lado da tabela da Motion em `criativo-copy.md`. As duas ficam lado a lado até a interna ter 90 dias de dado; depois a interna passa a ser a régua principal.
3. Juntar com a régua das 4 primeiras semanas de cada conta (`negocio-local.md`) para formar o benchmark por vertical da carteira.
4. Propor as regras novas como "a testar" e só promover a "validada" com número.
