#!/usr/bin/env python3
"""Calculadoras da AIL, uma por missão, num arquivo só.

Uso (rode pelo caminho completo da pasta da skill):
  calc.py MISSAO SUBCOMANDO ARGUMENTOS...
  calc.py MISSAO            mostra os subcomandos da missão

Missões: aquisicao_leads, conteudo_social, habito_engajamento, monetizacao, oferta, posicionamento, retencao_cs, venda_ao_vivo

O código de cada calculadora fica no dicionário MODULOS, abaixo, como texto
legível. A AIL roda a calculadora da missão pedida num espaço próprio.
Parte do Vibe Project, by @robsonvleite. Licença MIT.
"""
import sys

MODULOS = {}

MODULOS['aquisicao_leads'] = r'''#!/usr/bin/env python3
"""Calculadora da missão Aquisição e Leads · AIL.

Uso (rode pelo caminho completo da pasta da skill):
  calc.py aquisicao_leads reverso META_CLIENTES DIAS TAXA% [TAXA% ...]
      Quantos contatos por dia para bater a meta (LD-04, LD-09, LD-21).
      As taxas são as conversões de cada etapa, na ordem (ex.: resposta 20, aceite 20, fechamento 25).

  calc.py aquisicao_leads cac GASTO LEADS_ENGAJADOS FECHAMENTO%
      Custo por lead engajado e custo de aquisição (CAC). GASTO = mídia, folha, ferramentas (LD-09, LD-13, LD-17).

  calc.py aquisicao_leads ltgp PRECO CUSTO_DE_ENTREGA COMPRAS
      Lucro bruto da vida do cliente (LTGP). COMPRAS = número de compras ou de meses pagos (LD-13).

  calc.py aquisicao_leads razao LTGP CAC
      Razão LTGP:CAC, leitura e CAC máximo para 3:1 (LD-13).

  calc.py aquisicao_leads isca CUSTO_LEAD_DIRETO FECH_DIRETO% CUSTO_LEAD_ISCA CUSTO_ENTREGA_ISCA FECH_ISCA%
      CAC anunciando a oferta principal contra CAC passando por uma isca (LD-03).

  calc.py aquisicao_leads verba META_CLIENTES CAC [FOLGA%]
      Verba mensal e diária a partir da meta de clientes. Folga padrão: 20% (LD-12).

  calc.py aquisicao_leads teste CAIXA_30_DIAS
      Limites de gasto para testar um anúncio novo (LD-12).

  calc.py aquisicao_leads cfa CAC LUCRO_BRUTO_30_DIAS [LUCRO_VENDA_EXTRA TAXA_VENDA_EXTRA%]
      Aquisição financiada pelo cliente: o caixa dos primeiros 30 dias paga o CAC? (LD-13).

  calc.py aquisicao_leads gargalo PONTOS TAXA% TAXA% [TAXA% ...]
      Acha o gargalo do funil e simula o ganho de melhorar cada etapa em PONTOS percentuais (LD-14).

  calc.py aquisicao_leads indicacao CLIENTES_ATIVOS INDICACOES_MES CANCELAMENTOS_MES [NOVOS_MES]
      Indicação contra churn: a base cresce sozinha? (LD-15).

  calc.py aquisicao_leads repasse LUCRO_BRUTO_CLIENTE [RAZAO]
      CAC máximo permitido para parceiro e repasse em 3 níveis (LD-19). Razão padrão: 3.

  calc.py aquisicao_leads afiliado CUSTO_PARA_CONSEGUIR LUCRO_BRUTO_GERADO REPASSE_TOTAL
      Retorno de um afiliado ou parceiro (LD-19).

  calc.py aquisicao_leads crescimento INICIO FIM
      Crescimento de audiência ou alcance no mês (LD-07).

  calc.py aquisicao_leads amostra TAXA_ESPERADA% [RESPOSTAS_MINIMAS]
      Tamanho mínimo de um teste para ele dizer alguma coisa. Padrão: 10 respostas (LD-21).

Números: aceita 1800, 1.800, 1.800,50, R$ 1.800, 20% e 1800.5.
Ponto seguido de exatamente 3 dígitos é milhar (1.800 = mil e oitocentos).

Parte do Vibe Project, by @robsonvleite. Licença MIT.
"""
import math
import re
import sys

RAZAO_SAUDAVEL = 3.0  # padrão observado pelo autor (LTGP:CAC), não lei
FOLGA_PADRAO = 20.0   # folga de verba ao escalar (referência do autor)


def num(txt):
    s = str(txt).replace("R$", "").replace("%", "").replace(" ", "").strip()
    if "," in s:
        s = s.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"\d{1,3}(\.\d{3})+", s):
        s = s.replace(".", "")
    return float(s)


def br(v, casas=2):
    s = f"{v:,.{casas}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def brl(v):
    return "R$ " + br(v, 2)


def pct(v, casas=1):
    return br(v, casas) + "%"


def taxa_valida(t, nome="Taxa"):
    if not 0 < t <= 100:
        sys.exit(f"{nome} fora da faixa (0 a 100%): {br(t, 1)}")
    return t


def reverso(meta, dias, taxas):
    for t in taxas:
        taxa_valida(t)
    total = 1.0
    for t in taxas:
        total *= t / 100
    contatos = meta / total
    print(f"Meta: {br(meta, 0)} cliente(s) em {br(dias, 0)} dia(s) de trabalho")
    print(f"Conversão total do contato ao cliente: {pct(total * 100, 2)}")
    print(f"Contatos necessários: {br(math.ceil(contatos), 0)}  ({br(math.ceil(contatos / dias), 0)} por dia)")
    etapa = math.ceil(contatos)
    print("Cascata:")
    for i, t in enumerate(taxas, 1):
        etapa_seguinte = etapa * t / 100
        print(f"  etapa {i}: {br(etapa, 0)} → {br(etapa_seguinte, 1)}  ({pct(t)})")
        etapa = etapa_seguinte
    print("Taxas medidas valem mais que taxas de referência. Recalcule a cada mês (adaptação AIL).")


def cac(gasto, leads, fech):
    taxa_valida(fech, "Fechamento")
    por_lead = gasto / leads
    clientes = leads * fech / 100
    custo_cliente = gasto / clientes
    print(f"Custo por lead engajado: {brl(por_lead)}  ({brl(gasto)} ÷ {br(leads, 0)} leads)")
    print(f"Clientes: {br(clientes, 1)}  ({pct(fech)} de fechamento)")
    print(f"CAC: {brl(custo_cliente)}")


def ltgp(preco, custo, compras):
    lucro = preco - custo
    if lucro <= 0:
        sys.exit("Custo de entrega maior ou igual ao preço: não há lucro bruto para pagar aquisição.")
    print(f"Lucro bruto por compra ou mês: {brl(lucro)}  ({brl(preco)} - {brl(custo)})")
    print(f"LTGP (lucro bruto da vida do cliente): {brl(lucro * compras)} em {br(compras, 0)} compra(s) ou mês(es)")


def razao(ltgp_v, cac_v):
    r = ltgp_v / cac_v
    print(f"LTGP:CAC = {br(r, 1)}:1  ({brl(ltgp_v)} ÷ {brl(cac_v)})")
    if r < 1:
        leitura = "cada cliente custa mais do que deixa. Pare de escalar e conserte antes."
    elif r < RAZAO_SAUDAVEL:
        leitura = "lucrativo, mas apertado para escalar. Baixe o CAC ou suba o LTGP."
    else:
        leitura = "faixa em que negócios costumam escalar. Faça mais."
    print(f"Leitura: {leitura}")
    print(f"CAC máximo para 3:1: {brl(ltgp_v / RAZAO_SAUDAVEL)}")
    print("3:1 é padrão observado pelo autor, não lei.")


def isca(custo_dir, fech_dir, custo_isca, entrega, fech_isca):
    taxa_valida(fech_dir, "Fechamento direto")
    taxa_valida(fech_isca, "Fechamento via isca")
    cac_dir = custo_dir / (fech_dir / 100)
    cac_isca = (custo_isca + entrega) / (fech_isca / 100)
    print(f"Direto na oferta principal: {brl(custo_dir)} por lead ÷ {pct(fech_dir)} = CAC {brl(cac_dir)}")
    print(f"Via isca: ({brl(custo_isca)} + {brl(entrega)} de entrega) ÷ {pct(fech_isca)} = CAC {brl(cac_isca)}")
    if cac_isca < cac_dir:
        print(f"A isca baixa o CAC em {pct((1 - cac_isca / cac_dir) * 100)}. Mantenha e melhore a isca.")
    elif cac_isca > cac_dir:
        print(f"A isca sobe o CAC em {pct((cac_isca / cac_dir - 1) * 100)}. Teste outra isca ou anuncie a principal.")
    else:
        print("Empate. Decida pelo volume de leads que cada caminho entrega.")


def verba(meta, cac_v, folga):
    base = meta * cac_v
    mensal = base * (1 + folga / 100)
    print(f"Base: {br(meta, 0)} clientes × CAC {brl(cac_v)} = {brl(base)}")
    print(f"Com {pct(folga, 0)} de folga (anúncio perde eficiência ao escalar): {brl(mensal)} no mês")
    print(f"Verba diária (30 dias): {brl(mensal / 30)}")
    print("Só use quando o anúncio já empata ou lucra. Antes disso, a verba é de teste (comando teste).")


def teste(caixa30):
    print(f"Caixa que um cliente deixa nos primeiros 30 dias: {brl(caixa30)}")
    print(f"Sem nenhum lead até {brl(caixa30)} gastos (1x): desligue o anúncio.")
    print(f"Com leads, mas sem cliente: deixe rodar até {brl(caixa30 * 2)} (2x) antes de julgar.")
    print("Teto por anúncio novo. Vale para cada criativo ou público testado (referência do autor).")


def cfa(cac_v, lucro30, extra=0.0, taxa_extra=0.0):
    if taxa_extra:
        taxa_valida(taxa_extra, "Taxa de venda extra")
    media_extra = extra * taxa_extra / 100
    caixa = lucro30 + media_extra
    print(f"Lucro bruto do cliente em 30 dias: {brl(lucro30)}")
    if extra:
        print(f"Venda extra: {brl(extra)} × {pct(taxa_extra)} de adesão = {brl(media_extra)} por cliente")
    print(f"Total em 30 dias: {brl(caixa)}  contra CAC de {brl(cac_v)}")
    if caixa >= cac_v:
        print("Aquisição financiada pelo cliente: o caixa do primeiro mês paga o próximo cliente. Escale.")
    else:
        falta = cac_v - caixa
        print(f"Faltam {brl(falta)} por cliente para o primeiro mês se pagar.")
        if extra:
            necessaria = (cac_v - lucro30) / extra * 100
            if necessaria <= 100:
                print(f"Com essa venda extra, a adesão precisaria chegar a {pct(necessaria)}.")
            else:
                print("Nem com 100% de adesão essa venda extra fecha a conta. Crie outra ou suba o preço de entrada.")
        else:
            print("Opções: venda extra logo na entrada, cobrança antecipada ou taxa de implantação (missão MM).")


def gargalo(pontos, taxas):
    for t in taxas:
        taxa_valida(t)
    pior = min(range(len(taxas)), key=lambda i: taxas[i])
    print(f"Simulação: cada etapa sobe {br(pontos, 1)} ponto(s), uma de cada vez")
    for i, t in enumerate(taxas):
        novo = min(100.0, t + pontos)
        fator = novo / t
        marca = "  ← gargalo" if i == pior else ""
        print(f"  etapa {i + 1}: {pct(t)} → {pct(novo)} = {br(fator, 2)}x de clientes{marca}")
    print(f"Teste primeiro a etapa {pior + 1}: menor taxa, maior ganho pelo mesmo esforço.")


def indicacao(ativos, ind, canc, novos=None):
    p_ind = ind / ativos * 100
    p_canc = canc / ativos * 100
    saldo = ind - canc
    print(f"Indicações que viraram cliente: {br(ind, 0)} no mês ({pct(p_ind)} da base)")
    print(f"Cancelamentos: {br(canc, 0)} no mês ({pct(p_canc)} da base)")
    if saldo > 0:
        estado = "a base cresce sem anúncio. Proteja a entrega e peça mais."
    elif saldo == 0:
        estado = "a indicação só repõe o churn. Crescer depende de outros canais."
    else:
        estado = "a indicação nem repõe o churn. Anúncio e prospecção só tapam o buraco."
    print(f"Saldo: {saldo:+.0f} cliente(s). Leitura: {estado}")
    if novos:
        p_novos = ind / novos * 100
        print(f"Clientes novos vindos de indicação: {pct(p_novos)} (referência do autor: 25% ou mais)")


def repasse(lucro, r):
    teto = lucro / (r + 1)
    print(f"Lucro bruto por cliente: {brl(lucro)}  · razão desejada {br(r, 0)}:1")
    print(f"CAC máximo permitido (o que pode ir ao parceiro): {brl(teto)}")
    print(f"Fica com a empresa: {brl(lucro - teto)}")
    print("Repasse em 3 níveis (referência do autor):")
    print(f"  Nível 1, aderiu às condições: 25% = {brl(teto * 0.25)}")
    print(f"  Nível 2, ativou (fez o combinado): 50% = {brl(teto * 0.50)}")
    print(f"  Nível 3, sustenta desempenho: 100% = {brl(teto)}")


def afiliado(custo, lucro_gerado, repasse_total):
    sobra = lucro_gerado - repasse_total
    r = sobra / custo
    print(f"Lucro bruto dos clientes trazidos: {brl(lucro_gerado)}  - repasse {brl(repasse_total)} = {brl(sobra)}")
    print(f"Retorno sobre o custo de conseguir o parceiro ({brl(custo)}): {br(r, 1)}:1")
    if r < RAZAO_SAUDAVEL:
        print("Abaixo de 3:1. Alavancas: recrutar mais barato, ativar mais (lançamento), integrar melhor.")
    else:
        print("3:1 ou mais. Recrute mais parceiros do mesmo perfil.")


def crescimento(inicio, fim):
    novos = fim - inicio
    taxa = novos / inicio * 100
    print(f"Ganho no mês: {br(novos, 0)}  ({br(inicio, 0)} → {br(fim, 0)})")
    print(f"Crescimento: {pct(taxa)}")
    print("Compare só meses com a mesma cadência de postagem e de pedidos.")


def amostra(taxa, minimo):
    taxa_valida(taxa, "Taxa esperada")
    n = math.ceil(minimo / (taxa / 100))
    print(f"Taxa esperada: {pct(taxa, 2)}  · respostas mínimas para ler o teste: {br(minimo, 0)}")
    print(f"Tamanho mínimo do teste: {br(n, 0)} contatos, envios ou pessoas alcançadas")
    print("Abaixo disso, ganhar ou perder pode ser sorte. Critério de leitura (adaptação AIL).")


def main(a):
    if len(a) < 2 or a[1] in ("-h", "--help"):
        print(__doc__)
        return
    cmd, args = a[1], a[2:]
    try:
        if cmd == "reverso" and len(args) >= 3:
            reverso(num(args[0]), num(args[1]), [num(x) for x in args[2:]])
        elif cmd == "cac" and len(args) == 3:
            cac(*map(num, args))
        elif cmd == "ltgp" and len(args) == 3:
            ltgp(*map(num, args))
        elif cmd == "razao" and len(args) == 2:
            razao(*map(num, args))
        elif cmd == "isca" and len(args) == 5:
            isca(*map(num, args))
        elif cmd == "verba" and len(args) in (2, 3):
            folga = num(args[2]) if len(args) == 3 else FOLGA_PADRAO
            verba(num(args[0]), num(args[1]), folga)
        elif cmd == "teste" and len(args) == 1:
            teste(num(args[0]))
        elif cmd == "cfa" and len(args) in (2, 4):
            cfa(*map(num, args))
        elif cmd == "gargalo" and len(args) >= 3:
            gargalo(num(args[0]), [num(x) for x in args[1:]])
        elif cmd == "indicacao" and len(args) in (3, 4):
            indicacao(*map(num, args))
        elif cmd == "repasse" and len(args) in (1, 2):
            r = num(args[1]) if len(args) == 2 else RAZAO_SAUDAVEL
            repasse(num(args[0]), r)
        elif cmd == "afiliado" and len(args) == 3:
            afiliado(*map(num, args))
        elif cmd == "crescimento" and len(args) == 2:
            crescimento(*map(num, args))
        elif cmd == "amostra" and len(args) in (1, 2):
            minimo = num(args[1]) if len(args) == 2 else 10
            amostra(num(args[0]), minimo)
        else:
            print(__doc__)
            sys.exit(1)
    except ValueError as err:
        sys.exit(f"Número inválido: {err}")
    except ZeroDivisionError:
        sys.exit("Divisão por zero: confira se algum valor veio zerado.")


if __name__ == "__main__":
    main(sys.argv)
'''

MODULOS['conteudo_social'] = r'''#!/usr/bin/env python3
"""Calculadora da missão Conteúdo Social · AIL.

Uso (rode pelo caminho completo da pasta da skill):
  calc.py conteudo_social proporcao JABS GANCHOS
      Razão entre peças que dão valor (jabs) e peças que pedem (ganchos)
      num período (CO-01, CO-11). Mostra a leitura pela faixa de partida.

  calc.py conteudo_social calendario POSTS_POR_SEMANA SEMANAS JABS_POR_GANCHO
      Distribui jabs (J) e ganchos (G) num calendário (CO-11).
      Ex.: 5 posts por semana, 4 semanas, 4 jabs para cada gancho.

  calc.py conteudo_social overindex MEDIA_DA_MARCA RESULTADO_DO_POST
      Índice do post contra a média do próprio perfil (CO-12, CO-13).
      Use a mesma métrica nos dois números (interações, salvamentos,
      cliques, respostas). 100 = na média.

  calc.py conteudo_social taxa INTERACOES ALCANCE [TAXA_MEDIA_%]
      Taxa de interação do post (interações ÷ alcance). Com a taxa média
      do perfil, diz se o post é candidato a impulsionar (CO-13).

Faixas de leitura (adaptação AIL, não do autor; ajuste com os dados do perfil):
  proporcao: menos de 2 jabs por gancho = pede mais do que dá;
             2 a 6 = faixa de partida para testar;
             acima de 6, ou nenhum gancho = falta pedir.
  overindex: 130 ou mais = acima do normal; 70 a 129 = normal;
             abaixo de 70 = abaixo do normal.

Números: aceita 1800, 1.800, 1.800,50, 2,5% e 1800.5.
Ponto seguido de exatamente 3 dígitos é milhar (1.800 = mil e oitocentos).

Parte do Vibe Project, by @robsonvleite. Licença MIT.
"""
import re
import sys

FAIXA_MIN = 2.0   # jabs por gancho, abaixo disso pede demais (adaptação AIL)
FAIXA_MAX = 6.0   # jabs por gancho, acima disso falta pedir (adaptação AIL)
ACIMA = 130.0     # overindex: acima do normal (adaptação AIL)
ABAIXO = 70.0     # overindex: abaixo do normal (adaptação AIL)


def num(txt):
    s = str(txt).replace("R$", "").replace("%", "").replace(" ", "").strip()
    if "," in s:
        s = s.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"\d{1,3}(\.\d{3})+", s):
        s = s.replace(".", "")
    return float(s)


def br(v, casas=2):
    s = f"{v:,.{casas}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def inteiro(v, nome):
    if v != int(v) or v < 0:
        sys.exit(f"{nome} precisa ser um número inteiro positivo: {br(v)}")
    return int(v)


def proporcao(jabs, ganchos):
    jabs = inteiro(jabs, "JABS")
    ganchos = inteiro(ganchos, "GANCHOS")
    total = jabs + ganchos
    if total == 0:
        sys.exit("Nenhuma peça informada.")
    print(f"Peças no período: {total}  ({jabs} jabs, {ganchos} ganchos)")
    print(f"Ganchos sobre o total: {br(ganchos / total * 100, 1)}%")
    if ganchos == 0:
        print("Razão: só jabs, nenhum pedido.")
        print("Leitura: falta pedir. Quem só dá valor constrói plateia, não cliente. Planeje um gancho (CO-08).")
        return
    razao = jabs / ganchos
    print(f"Razão: {br(razao, 1)} jabs para cada gancho")
    if razao < FAIXA_MIN:
        print("Leitura: pede mais do que dá. Troque ganchos por jabs até sair desta faixa (CO-01).")
    elif razao <= FAIXA_MAX:
        print("Leitura: dentro da faixa de partida. Agora quem decide é o dado: compare a resposta aos ganchos (CO-12).")
    else:
        print("Leitura: falta pedir. A plateia já recebeu valor suficiente para ouvir um pedido claro (CO-08).")
    print("Faixas são adaptação AIL. O autor não fixa um número: a dose certa sai do teste.")


def calendario(por_semana, semanas, jabs_por_gancho):
    por_semana = inteiro(por_semana, "POSTS_POR_SEMANA")
    semanas = inteiro(semanas, "SEMANAS")
    n = inteiro(jabs_por_gancho, "JABS_POR_GANCHO")
    if por_semana == 0 or semanas == 0:
        sys.exit("POSTS_POR_SEMANA e SEMANAS precisam ser maiores que zero.")
    ciclo = n + 1
    total_j = total_g = 0
    pos = 0
    for s in range(1, semanas + 1):
        linha = []
        for _ in range(por_semana):
            pos += 1
            if pos % ciclo == 0:
                linha.append("G")
                total_g += 1
            else:
                linha.append("J")
                total_j += 1
        print(f"Semana {s}: " + " ".join(linha))
    print(f"Total: {total_j + total_g} peças, {total_j} jabs, {total_g} ganchos")
    if total_g == 0:
        print("Atenção: o período não chega a ter um gancho. Aumente as semanas ou reduza os jabs por gancho.")
    print("J = peça que dá valor (CO-04, CO-05, CO-06). G = peça que pede (CO-08).")
    print("Deixe espaço livre na semana para micro-conteúdo do dia (CO-06), sem quebrar a razão.")


def overindex(media, post):
    if media <= 0:
        sys.exit("A média da marca precisa ser maior que zero.")
    indice = post / media * 100
    print(f"Média do perfil: {br(media, 1)}  |  Post: {br(post, 1)}")
    print(f"Índice: {br(indice, 0)}  (100 = na média)")
    if indice >= ACIMA:
        print("Leitura: acima do normal. Repita o tema, teste variações e considere impulsionar (CO-13).")
    elif indice >= ABAIXO:
        print("Leitura: dentro do normal. Mantenha no calendário e teste uma variável por vez (CO-12).")
    else:
        print("Leitura: abaixo do normal. Refaça a peça ou descarte o tema. Não impulsione (CO-13).")
    print("Faixas são adaptação AIL. Compare sempre a mesma métrica e o mesmo tipo de peça.")


def taxa(interacoes, alcance, media=None):
    if alcance <= 0:
        sys.exit("O alcance precisa ser maior que zero.")
    t = interacoes / alcance * 100
    print(f"Taxa de interação: {br(t, 2)}%  ({br(interacoes, 0)} interações ÷ {br(alcance, 0)} de alcance)")
    if media is None:
        print("Informe a taxa média do perfil como terceiro número para saber se o post se destaca.")
        return
    if media <= 0:
        sys.exit("A taxa média precisa ser maior que zero.")
    indice = t / media * 100
    print(f"Taxa média do perfil: {br(media, 2)}%  |  Índice do post: {br(indice, 0)}")
    if indice >= ACIMA:
        print("Leitura: o público já aprovou de graça. Candidato a impulsionar (CO-13).")
    elif indice >= ABAIXO:
        print("Leitura: desempenho comum. Impulsionar só se for um gancho com oferta clara e público certo.")
    else:
        print("Leitura: o público recusou. Dinheiro não conserta peça fraca: refaça antes (CO-13).")


def main(a):
    if len(a) < 2 or a[1] in ("-h", "--help"):
        print(__doc__)
        return
    cmd, args = a[1], a[2:]
    try:
        if cmd == "proporcao" and len(args) == 2:
            proporcao(*map(num, args))
        elif cmd == "calendario" and len(args) == 3:
            calendario(*map(num, args))
        elif cmd == "overindex" and len(args) == 2:
            overindex(*map(num, args))
        elif cmd == "taxa" and len(args) in (2, 3):
            taxa(*map(num, args))
        else:
            print(__doc__)
            sys.exit(1)
    except ValueError as err:
        sys.exit(f"Número inválido: {err}")
    except ZeroDivisionError:
        sys.exit("Divisão por zero: confira se algum valor veio zerado.")


if __name__ == "__main__":
    main(sys.argv)
'''

MODULOS['habito_engajamento'] = r'''#!/usr/bin/env python3
"""Calculadora da missão Hábito e Engajamento · AIL.

Uso (rode pelo caminho completo da pasta da skill):
  calc.py habito_engajamento habituais TOTAL HABITUAIS
      Percentual de usuários habituais e comparação com a régua inicial
      de 5% do Teste de Hábito (HE-13). Régua de sinal mínimo, não meta de negócio.

  calc.py habito_engajamento caminho FEZ HABITUAIS_FEZ NAO_FEZ HABITUAIS_NAO_FEZ
      Compara a taxa de hábito de quem fez uma ação no início da jornada
      com a de quem não fez (HE-13, caminho do hábito). Mostra diferença e razão.

  calc.py habito_engajamento coorte ENTRARAM ATIVOS_P1 [ATIVOS_P2 ...]
      Retenção de uso de uma coorte período a período (semana ou mês)
      e o período com a maior queda (HE-13).

  calc.py habito_engajamento ciclo INTERVALO [INTERVALO ...]
      Mediana e média do intervalo entre o gatilho carregado e o retorno
      do usuário, na unidade que você usar (horas ou dias) (HE-10).

Números: aceita 1800, 1.800, 1.800,50, 12,5 e 12.5.
Ponto seguido de exatamente 3 dígitos é milhar (1.800 = mil e oitocentos).
Faixas de leitura marcadas como adaptação AIL são operacionalização da
AIL, não do autor.

Parte do Vibe Project, by @robsonvleite. Licença MIT.
"""
import re
import statistics
import sys

REGUA_HABITUAIS = 5.0  # régua inicial de usuários habituais do Teste de Hábito (HE-13)
AMOSTRA_MINIMA = 30    # abaixo disso, leitura frágil (adaptação AIL)


def num(txt):
    s = str(txt).replace("R$", "").replace("%", "").replace(" ", "").strip()
    if "," in s:
        s = s.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"\d{1,3}(\.\d{3})+", s):
        s = s.replace(".", "")
    return float(s)


def br(v, casas=1):
    s = f"{v:,.{casas}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def inteiro(v):
    return br(v, 0)


def aviso_amostra(n, nome):
    if n < AMOSTRA_MINIMA:
        print(f"Atenção: {nome} tem {inteiro(n)} pessoas. Abaixo de {AMOSTRA_MINIMA}, trate como pista, não como conclusão (adaptação AIL).")


def habituais(total, hab):
    if total <= 0:
        sys.exit("O total de usuários precisa ser maior que zero.")
    if hab < 0 or hab > total:
        sys.exit("Habituais precisa estar entre zero e o total de usuários.")
    pct = hab / total * 100
    print(f"Usuários habituais: {inteiro(hab)} de {inteiro(total)} ({br(pct)}%)")
    print(f"Régua inicial do Teste de Hábito: {br(REGUA_HABITUAIS, 0)}%")
    if pct >= REGUA_HABITUAIS:
        print("Leitura: passou da régua inicial. Siga para codificar o caminho dos habituais (HE-13, passo 4).")
        print("Lembre: 5% é sinal mínimo de que há hábito, não a taxa que sustenta o negócio.")
    else:
        falta = REGUA_HABITUAIS / 100 * total - hab
        print(f"Leitura: abaixo da régua. Faltam cerca de {br(max(falta, 0), 0)} habituais para chegar a 5%.")
        print("Ou o público definido está errado, ou o produto precisa voltar à prancheta (HE-01, HE-02).")
    aviso_amostra(total, "a base")


def caminho(fez, hab_fez, nao_fez, hab_nao):
    if fez <= 0 or nao_fez <= 0:
        sys.exit("Os dois grupos precisam ter pelo menos uma pessoa.")
    if not 0 <= hab_fez <= fez or not 0 <= hab_nao <= nao_fez:
        sys.exit("Habituais de cada grupo precisam estar entre zero e o tamanho do grupo.")
    taxa_a = hab_fez / fez * 100
    taxa_b = hab_nao / nao_fez * 100
    print(f"Fez a ação: {inteiro(hab_fez)} habituais de {inteiro(fez)} ({br(taxa_a)}%)")
    print(f"Não fez:    {inteiro(hab_nao)} habituais de {inteiro(nao_fez)} ({br(taxa_b)}%)")
    print(f"Diferença: {br(taxa_a - taxa_b)} pontos percentuais")
    if taxa_b == 0:
        print("Razão: não calculável (ninguém do grupo que não fez virou habitual).")
        razao = None
    else:
        razao = taxa_a / taxa_b
        print(f"Razão: quem fez a ação vira habitual {br(razao, 2)}x mais")
    # Faixas de leitura (adaptação AIL)
    if razao is None:
        leitura = "sinal forte, mas confira o tamanho dos grupos"
    elif razao >= 1.5:
        leitura = "forte candidata a passo do caminho do hábito"
    elif razao >= 1.1:
        leitura = "efeito moderado, vale investigar"
    elif razao > 0.9:
        leitura = "sem sinal: a ação não separa habituais de não habituais"
    else:
        leitura = "efeito contrário: quem faz a ação vira menos habitual"
    print(f"Leitura (adaptação AIL): {leitura}.")
    print("Correlação não é causa: confirme levando novos usuários a fazer a ação e medindo a coorte (HE-13, passo 6).")
    aviso_amostra(fez, "o grupo que fez")
    aviso_amostra(nao_fez, "o grupo que não fez")


def coorte(entraram, ativos):
    if entraram <= 0:
        sys.exit("A coorte precisa ter pelo menos uma pessoa.")
    print(f"Coorte: {inteiro(entraram)} pessoas")
    anterior = entraram
    maior_queda, periodo_queda = -1.0, None
    for i, a in enumerate(ativos, start=1):
        if a < 0 or a > entraram:
            sys.exit(f"Ativos do período {i} fora da faixa de zero a {inteiro(entraram)}.")
        ret = a / entraram * 100
        queda = (anterior - a) / entraram * 100
        variacao = -queda
        sinal = "+" if variacao > 0 else ("-" if variacao < 0 else "")
        nota = ""
        if a > anterior:
            nota = "  (subiu: houve reativação)"
        print(f"  Período {i}: {inteiro(a)} ativos, retenção {br(ret)}%, variação {sinal}{br(abs(variacao))} pontos{nota}")
        if queda > maior_queda:
            maior_queda, periodo_queda = queda, i
        anterior = a
    if periodo_queda is not None and maior_queda > 0:
        print(f"Maior queda: período {periodo_queda} ({br(maior_queda)} pontos). Investigue o que o usuário deveria fazer ali (HE-05, HE-12).")
    else:
        print("Sem queda entre os períodos informados.")
    aviso_amostra(entraram, "a coorte")


def ciclo(intervalos):
    if any(v < 0 for v in intervalos):
        sys.exit("Intervalo negativo não existe: confira os dados.")
    med = statistics.median(intervalos)
    media = statistics.mean(intervalos)
    print(f"Retornos medidos: {len(intervalos)}")
    print(f"Mediana do intervalo: {br(med)}  |  Média: {br(media)}  |  Menor: {br(min(intervalos))}  |  Maior: {br(max(intervalos))}")
    if media > med * 1.5:
        print("A média está bem acima da mediana: poucos usuários demoram muito. Olhe esse grupo à parte (adaptação AIL).")
    print("Meta: encurtar a mediana a cada ajuste do gatilho carregado (HE-10).")


def main(a):
    if len(a) < 2 or a[1] in ("-h", "--help"):
        print(__doc__)
        return
    cmd, args = a[1], a[2:]
    try:
        if cmd == "habituais" and len(args) == 2:
            habituais(*map(num, args))
        elif cmd == "caminho" and len(args) == 4:
            caminho(*map(num, args))
        elif cmd == "coorte" and len(args) >= 2:
            coorte(num(args[0]), [num(x) for x in args[1:]])
        elif cmd == "ciclo" and len(args) >= 1:
            ciclo([num(x) for x in args])
        else:
            print(__doc__)
            sys.exit(1)
    except ValueError as err:
        sys.exit(f"Número inválido: {err}")
    except ZeroDivisionError:
        sys.exit("Divisão por zero: confira se algum valor veio zerado.")


if __name__ == "__main__":
    main(sys.argv)
'''

MODULOS['monetizacao'] = r'''#!/usr/bin/env python3
"""Calculadora da missão Monetização e Ticket · AIL.

Uso (rode pelo caminho completo da pasta da skill):
  calc.py monetizacao caixa30 CAC CUSTO_ENTREGA_30D RECEITA_30D
      Lucro bruto dos primeiros 30 dias contra o custo de aquisição (MM-01).

  calc.py monetizacao rollover CREDITO
      Preço mínimo da próxima oferta para o crédito não passar de 25% (MM-10).

  calc.py monetizacao parcela PRECO_A_VISTA ACRESCIMO_%
      Preço de tabela parcelado e o à vista apresentado como desconto (MM-11).

  calc.py monetizacao avulso MENSAL
      Faixa de preço do bônus vendido avulso contra a primeira mensalidade (MM-14).

  calc.py monetizacao taxa MENSAL
      Faixas da taxa de entrada isentável (MM-16).

  calc.py monetizacao ciclos MENSAL
      Receita anual em 12 cobranças mensais contra 13 ciclos de 4 semanas (MM-17).

  calc.py monetizacao visitantes100 PRECO_A CONV_A% VALOR_B CONV_B% BUMP BUMP% UPSELL UPSELL%
      Receita e compradores por 100 visitantes: venda direta (A) contra
      entrada grátis ou barata + order bump + upsell (B) (MM-19).

  calc.py monetizacao alavancas CLIENTES TICKET COMPRAS GANHO_CLIENTES% GANHO_TICKET% GANHO_COMPRAS%
      Faturamento atual e simulado pelas três alavancas multiplicadas (MM-21).

Números: aceita 1800, 1.800, 1.800,50, R$ 1.800 e 1800.5.

Parte do Vibe Project, by @robsonvleite. Licença MIT.
"""
import re
import sys


def num(txt):
    s = str(txt).replace("R$", "").replace("%", "").replace(" ", "").strip()
    if "," in s:
        s = s.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"\d{1,3}(\.\d{3})+", s):
        s = s.replace(".", "")
    return float(s)


def br(v, casas=2):
    s = f"{v:,.{casas}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def brl(v):
    return "R$ " + br(v, 2)


def caixa30(cac, custo, receita):
    lucro = receita - custo
    razao = lucro / cac
    print(f"Lucro bruto em 30 dias: {brl(lucro)}  (receita {brl(receita)} menos entrega {brl(custo)})")
    print(f"CAC: {brl(cac)}  ·  Lucro de 30 dias ÷ CAC: {br(razao, 2)}x")
    if razao < 1:
        print("Veredito: a aquisição não se paga em 30 dias. Crescer depende de caixa externo.")
    elif razao < 2:
        print("Veredito: a aquisição se paga em 30 dias e sobra caixa.")
    else:
        print("Veredito: um cliente paga a aquisição de outros. Dá para acelerar mídia.")


def rollover(credito):
    minimo = credito * 4
    print(f"Crédito: {brl(credito)}")
    print(f"Próxima oferta deve valer pelo menos {brl(minimo)} (desconto máximo de 25%)")


def parcela(avista, acrescimo):
    tabela = avista * (1 + acrescimo / 100)
    print(f"Preço de tabela (parcelado): {brl(tabela)}")
    print(f"À vista: {brl(avista)}  ·  economia de {brl(tabela - avista)} para quem paga à vista")
    for n in (2, 3, 6, 10, 12):
        print(f"  {n}x de {brl(tabela / n)}")


def avulso(mensal):
    print(f"Primeira mensalidade: {brl(mensal)}")
    for f in (1.33, 2.0, 2.66):
        print(f"  Bônus avulso a {br(f)}x: {brl(mensal * f)}")
    print("Quanto maior a diferença, mais gente escolhe assinar (referência do autor: 1,33x a 2,66x).")


def taxa(mensal):
    print(f"Mensalidade: {brl(mensal)}")
    print(f"  Taxa para empurrar ao compromisso (3x a 5x): {brl(mensal * 3)} a {brl(mensal * 5)}")
    print(f"  Taxa para mais caixa na entrada (1,5x a 3x): {brl(mensal * 1.5)} a {brl(mensal * 3)}")


def ciclos(mensal):
    a12 = mensal * 12
    a13 = mensal * 13
    print(f"12 cobranças mensais: {brl(a12)} por ano")
    print(f"13 ciclos de 4 semanas: {brl(a13)} por ano  (+{brl(a13 - a12)}, +{br((a13 / a12 - 1) * 100, 1)}%)")


def visitantes100(preco_a, conv_a, valor_b, conv_b, bump, bump_p, upsell, upsell_p):
    comp_a = conv_a
    rec_a = comp_a * preco_a
    comp_b = conv_b
    rec_b = comp_b * (valor_b + bump * bump_p / 100 + upsell * upsell_p / 100)
    print("Por 100 visitantes")
    print(f"  A, venda direta: {br(comp_a, 1)} compradores, receita {brl(rec_a)}")
    print(f"  B, entrada + bump + upsell: {br(comp_b, 1)} compradores, receita {brl(rec_b)}")
    print(f"     (entrada {brl(comp_b * valor_b)}, bump {brl(comp_b * bump * bump_p / 100)}, upsell {brl(comp_b * upsell * upsell_p / 100)})")
    if rec_b >= rec_a and comp_b >= comp_a:
        print("Veredito: B vence em receita e em compradores.")
    elif rec_b >= rec_a:
        print("Veredito: B vence em receita, A traz mais compradores.")
    elif comp_b >= comp_a:
        print("Veredito: B traz mais compradores, A traz mais receita agora. Decida pelo valor do comprador na escada.")
    else:
        print("Veredito: A vence. Troque o bloco de entrada ou reveja os preços.")
    print("Custo de entrega da oferta grátis não está na conta: desconte se houver.")


def alavancas(cli, ticket, compras, gc, gt, gf):
    atual = cli * ticket * compras
    nc, nt, nf = cli * (1 + gc / 100), ticket * (1 + gt / 100), compras * (1 + gf / 100)
    novo = nc * nt * nf
    print(f"Atual: {br(cli, 0)} clientes x {brl(ticket)} x {br(compras, 1)} compras = {brl(atual)}")
    print(f"Simulado: {br(nc, 1)} clientes x {brl(nt)} x {br(nf, 2)} compras = {brl(novo)}")
    print(f"Crescimento total: {br((novo / atual - 1) * 100, 1)}% (soma simples dos ganhos: {br(gc + gt + gf, 1)}%)")
    for nome, g in (("só clientes", gc), ("só ticket", gt), ("só frequência", gf)):
        print(f"  {nome}: +{br(g, 1)}% sozinho")


def main(a):
    if len(a) < 2 or a[1] in ("-h", "--help"):
        print(__doc__)
        return
    cmd, args = a[1], a[2:]
    try:
        if cmd == "caixa30" and len(args) == 3:
            caixa30(*map(num, args))
        elif cmd == "rollover" and len(args) == 1:
            rollover(num(args[0]))
        elif cmd == "parcela" and len(args) == 2:
            parcela(*map(num, args))
        elif cmd == "avulso" and len(args) == 1:
            avulso(num(args[0]))
        elif cmd == "taxa" and len(args) == 1:
            taxa(num(args[0]))
        elif cmd == "ciclos" and len(args) == 1:
            ciclos(num(args[0]))
        elif cmd == "alavancas" and len(args) == 6:
            alavancas(*map(num, args))
        elif cmd == "visitantes100" and len(args) == 8:
            visitantes100(*map(num, args))
        else:
            print(__doc__)
            sys.exit(1)
    except ValueError as err:
        sys.exit(f"Número inválido: {err}")
    except ZeroDivisionError:
        sys.exit("Divisão por zero: confira se algum valor veio zerado.")


if __name__ == "__main__":
    main(sys.argv)
'''

MODULOS['oferta'] = r'''#!/usr/bin/env python3
"""Calculadora da missão Oferta e Preço · AIL.

Uso (rode pelo caminho completo da pasta da skill):
  calc.py oferta valor R P T E
      Índice da Equação de Valor (OF-03). Notas de 1 a 10.
      R = resultado, P = probabilidade percebida (10 = máximo),
      T = tempo, E = esforço (10 = muito demorado, muito trabalhoso).

  calc.py oferta preco VALOR_DEVOLVIDO_MES PRECO_ATUAL
      Preço justo pela régua de valor devolvido (OF-02): cliente ganha 3x o que paga.

  calc.py oferta ltv PRECO_MENSAL MARGEM_BRUTA_% MESES
      Valor do cliente pelo lucro bruto (OF-02).

  calc.py oferta pilha PRECO "Nome do bloco=valor" ["Outro=valor" ...]
      Soma da pilha de valor e razão valor/preço (OF-05).

  calc.py oferta garantia VENDAS REEMBOLSO_% AUMENTO_VENDAS_% NOVO_REEMBOLSO_%
      Vendas líquidas antes e depois de uma garantia (OF-09).

  calc.py oferta impacto FATOR_RESPOSTA FATOR_CONVERSAO FATOR_PRECO
      Efeito multiplicador de uma oferta melhor (OF-02). Só com fatores medidos.

Números: aceita 1800, 1.800, 1.800,50, R$ 1.800 e 1800.5.
Ponto seguido de exatamente 3 dígitos é milhar (1.800 = mil e oitocentos).

Parte do Vibe Project, by @robsonvleite. Licença MIT.
"""
import re
import sys

ANCORA = 3.0  # régua da AIL (a mesma da vp-checkup): cliente ganha pelo menos 3x o que paga


def num(txt):
    s = str(txt).replace("R$", "").replace("%", "").replace(" ", "").strip()
    if "," in s:
        s = s.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"\d{1,3}(\.\d{3})+", s):
        s = s.replace(".", "")
    return float(s)


def br(v, casas=2):
    s = f"{v:,.{casas}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def brl(v):
    return "R$ " + br(v, 2)


def arred50(v):
    return int(round(v / 50.0)) * 50


def valor(r, p, t, e):
    notas = {"Resultado": r, "Probabilidade": p, "Tempo": t, "Esforço": e}
    for k, v in notas.items():
        if not 1 <= v <= 10:
            sys.exit(f"Nota de {k} fora da faixa 1 a 10: {v:g}")
    indice = (r * p) / (t * e)
    # Distância do ideal. Ordem de desempate: Tempo, Esforço, Probabilidade, Resultado (OF-03, passo 3)
    perda = {"Tempo": t - 1, "Esforço": e - 1, "Probabilidade": 10 - p, "Resultado": 10 - r}
    pior = max(perda, key=perda.get)
    print(f"Índice de valor: {br(indice)}  (R {r:g} × P {p:g}) ÷ (T {t:g} × E {e:g})")
    print(f"Alavanca que mais derruba o índice: {pior}")
    s = dict(r=r, p=p, t=t, e=e)
    if pior == "Tempo":
        s["t"] = max(1, t - 3)
    elif pior == "Esforço":
        s["e"] = max(1, e - 3)
    elif pior == "Probabilidade":
        s["p"] = min(10, p + 3)
    else:
        s["r"] = min(10, r + 3)
    novo = (s["r"] * s["p"]) / (s["t"] * s["e"])
    print(f"Simulação: melhorando {pior} em 3 pontos, o índice vai para {br(novo)}")
    print("O índice só compara versões da mesma oferta. Não é nota absoluta nem promessa (adaptação AIL).")


def preco(valor_mes, atual):
    justo = arred50(valor_mes / ANCORA)
    multiplo = valor_mes / atual
    print(f"Valor devolvido por mês: {brl(valor_mes)}")
    print(f"Preço atual: {brl(atual)}  (múltiplo atual: {br(multiplo, 1)}x)")
    print(f"Preço justo (valor ÷ {br(ANCORA, 0)}, múltiplo de 50): {brl(justo)}")
    if justo > atual:
        print(f"Regime: preço desancorado do valor. Espaço para subir {brl(justo - atual)} por mês por cliente.")
    else:
        print("Regime: valor sem prova ou entrega abaixo do preço. Não baixe o preço: meça e prove o resultado (OF-03).")


def ltv(preco_mes, margem, meses):
    lucro = preco_mes * margem / 100
    print(f"Lucro bruto por mês: {brl(lucro)}  ({br(margem, 0)}% de {brl(preco_mes)})")
    print(f"Valor do cliente (LTV pelo lucro bruto): {brl(lucro * meses)} em {br(meses, 0)} meses")


def pilha(preco_v, itens):
    total = 0.0
    print("Pilha de valor:")
    for item in itens:
        if "=" not in item:
            sys.exit(f"Item sem valor: '{item}'. Use \"Nome=valor\".")
        nome, v = item.rsplit("=", 1)
        v = num(v)
        total += v
        print(f"  {nome.strip()}: {brl(v)}")
    print(f"Valor total: {brl(total)}")
    print(f"Preço: {brl(preco_v)}")
    print(f"Razão valor/preço: {br(total / preco_v, 1)}x")


def garantia(vendas, reemb, aumento, novo_reemb):
    liq_antes = vendas * (1 - reemb / 100)
    vendas_dep = vendas * (1 + aumento / 100)
    liq_dep = vendas_dep * (1 - novo_reemb / 100)
    print(f"Sem a garantia: {br(vendas, 0)} vendas, {br(reemb, 1)}% de reembolso = {br(liq_antes, 1)} líquidas")
    print(f"Com a garantia: {br(vendas_dep, 1)} vendas, {br(novo_reemb, 1)}% de reembolso = {br(liq_dep, 1)} líquidas")
    variacao = (liq_dep / liq_antes - 1) * 100
    if abs(variacao) < 0.05:
        veredito = "empata"
    elif variacao > 0:
        veredito = "vale a pena"
    else:
        veredito = "não compensa nesses números"
    print(f"Variação nas vendas líquidas: {variacao:+.1f}% ({veredito})".replace(".", ","))


def impacto(resp, conv, preco_f):
    fator = resp * conv * preco_f
    print(f"Resposta {br(resp)}x × Conversão {br(conv)}x × Preço {br(preco_f)}x = {br(fator)}x de receita com a mesma verba")


def main(a):
    if len(a) < 2 or a[1] in ("-h", "--help"):
        print(__doc__)
        return
    cmd, args = a[1], a[2:]
    try:
        if cmd == "valor" and len(args) == 4:
            valor(*map(num, args))
        elif cmd == "preco" and len(args) == 2:
            preco(*map(num, args))
        elif cmd == "ltv" and len(args) == 3:
            ltv(*map(num, args))
        elif cmd == "pilha" and len(args) >= 2:
            pilha(num(args[0]), args[1:])
        elif cmd == "garantia" and len(args) == 4:
            garantia(*map(num, args))
        elif cmd == "impacto" and len(args) == 3:
            impacto(*map(num, args))
        else:
            print(__doc__)
            sys.exit(1)
    except ValueError as err:
        sys.exit(f"Número inválido: {err}")
    except ZeroDivisionError:
        sys.exit("Divisão por zero: confira se algum valor veio zerado.")


if __name__ == "__main__":
    main(sys.argv)
'''

MODULOS['posicionamento'] = r'''#!/usr/bin/env python3
"""Calculadora da missão Posicionamento · AIL.

Uso (rode pelo caminho completo da pasta da skill):
  calc.py posicionamento minimo META_MENSAL TICKET_MENSAL CONVERSAO_% [CHURN_MENSAL_%]
      Menor mercado viável (PS-02): quantos clientes ativos pagam a meta,
      quantos entram por mês para repor o churn e quantas conversas
      qualificadas isso exige.

  calc.py posicionamento margem CUSTO_POR_UNIDADE PRECO_A PRECO_B [PRECO_C ...]
      Preço como sinal e como motor (PS-10): lucro por unidade em cada preço
      e quantas unidades o preço menor precisa vender para empatar com uma
      unidade do preço maior.

  calc.py posicionamento contribuicao CUSTO_FIXO_DE_MARKETING MARGEM_1 MARGEM_2 [...]
      Contribuição por cliente (PS-11): rateia o custo fixo de marketing,
      mostra quem paga a conta e quanto da margem vem dos 20% maiores.
      Use a margem bruta de cada cliente no mesmo período do custo.

  calc.py posicionamento funil INVESTIMENTO LTV "Etapa=quantidade" [...] ["indicacao=0,3"]
      Conta do funil (PS-15): custo por etapa, conversão entre etapas,
      custo por cliente e comparação com o valor do cliente no tempo (LTV).
      A última etapa é a de clientes fechados. "indicacao" é opcional: quantos
      clientes novos cada cliente traz, em média (soma uma geração ao LTV).

Números: aceita 1800, 1.800, 1.800,50, R$ 1.800 e 1800.5.
Ponto seguido de exatamente 3 dígitos é milhar (1.800 = mil e oitocentos).

Parte do Vibe Project, by @robsonvleite. Licença MIT.
"""
import math
import re
import sys

FOLGA_FUNIL = 3.0  # adaptação AIL: escalar anúncio só com LTV de pelo menos 3x o custo por cliente


def num(txt):
    s = str(txt).replace("R$", "").replace("%", "").replace(" ", "").strip()
    if "," in s:
        s = s.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"\d{1,3}(\.\d{3})+", s):
        s = s.replace(".", "")
    return float(s)


def br(v, casas=2):
    s = f"{v:,.{casas}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def brl(v):
    return ("-R$ " if v < 0 else "R$ ") + br(abs(v), 2)


def minimo(meta, ticket, conv, churn=None):
    if meta <= 0 or ticket <= 0:
        sys.exit("Meta e ticket precisam ser maiores que zero.")
    if not 0 < conv <= 100:
        sys.exit(f"Conversão fora da faixa 0 a 100%: {br(conv, 1)}")
    clientes = math.ceil(meta / ticket)
    base = math.ceil(clientes / (conv / 100))
    print(f"Meta mensal: {brl(meta)}  |  Ticket mensal: {brl(ticket)}")
    print(f"Menor mercado viável: {clientes} clientes ativos")
    print(f"Para montar essa base do zero, com {br(conv, 1)}% de conversão: {base} conversas qualificadas")
    if churn is not None:
        if not 0 <= churn < 100:
            sys.exit(f"Churn fora da faixa 0 a 100%: {br(churn, 1)}")
        repor = clientes * churn / 100
        novos = math.ceil(repor) if repor > 0 else 0
        conversas_mes = math.ceil(novos / (conv / 100)) if novos else 0
        print(f"Churn de {br(churn, 1)}% ao mês: {br(repor, 1)} clientes saem por mês, repor {novos} por mês")
        print(f"Conversas qualificadas por mês só para manter a base: {conversas_mes}")
        print(f"Por ano: {conversas_mes * 12} conversas. O nicho precisa ter decisores alcançáveis nessa escala, "
              "sem repetir os mesmos (adaptação AIL).")
    print("Cada ponto de churn a menos reduz a prospecção necessária. Reter também é posicionamento (missão RT).")


def margem(custo, precos):
    if len(precos) < 2:
        sys.exit("Informe pelo menos dois preços para comparar.")
    precos = sorted(precos)
    topo = precos[-1]
    lucro_topo = topo - custo
    print(f"Custo por unidade: {brl(custo)}")
    for p in precos:
        lucro = p - custo
        if lucro <= 0:
            print(f"  Preço {brl(p)}: prejuízo de {brl(-lucro)} por unidade. Não existe volume que salve.")
            continue
        linha = f"  Preço {brl(p)}: lucro {brl(lucro)} por unidade ({br(lucro / p * 100, 1)}% de margem)"
        if p != topo and lucro_topo > 0:
            linha += f", precisa vender {br(lucro_topo / lucro, 1)} unidades para empatar com 1 a {brl(topo)}"
        print(linha)
    print("A margem do preço maior é a verba que paga experiência, time e marketing. Quem disputa o menor preço vende desconto, não mudança.")


def contribuicao(custo_fixo, margens):
    n = len(margens)
    if n < 2:
        sys.exit("Informe a margem de pelo menos dois clientes.")
    rateio = custo_fixo / n
    ordem = sorted(margens, reverse=True)
    pagam = [m for m in ordem if m >= rateio]
    total = sum(ordem)
    topo = max(1, math.ceil(n * 0.2))
    fatia = sum(ordem[:topo]) / total * 100 if total > 0 else 0
    print(f"Clientes: {n}  |  Custo fixo de marketing: {brl(custo_fixo)}  |  Rateio por cliente: {brl(rateio)}")
    print("Margem por cliente, da maior para a menor:")
    for i, m in enumerate(ordem, 1):
        if m > rateio:
            marca = "paga a conta"
        elif m == rateio:
            marca = "empata com o rateio"
        else:
            marca = "abaixo do rateio"
        print(f"  {i:>2}. {brl(m)}  ({marca})")
    print(f"Clientes que pagam o próprio rateio: {len(pagam)} de {n}")
    quem = "O maior cliente" if topo == 1 else f"Os {topo} maiores"
    verbo = "gera" if topo == 1 else "geram"
    print(f"{quem} ({br(topo / n * 100, 0)}% da base) {verbo} {br(fatia, 1)}% da margem")
    saldo = total - custo_fixo
    print(f"Margem total menos custo fixo: {brl(saldo)}" + ("  (a base não paga o marketing)" if saldo < 0 else ""))
    print("Trate esses clientes de forma diferente: mais presença, mais acesso, convite para liderar (PS-11).")


def funil(investimento, ltv, etapas, indicacao=0.0):
    if len(etapas) < 2:
        sys.exit("Informe pelo menos duas etapas, a última com os clientes fechados.")
    if investimento <= 0 or ltv <= 0:
        sys.exit("Investimento e LTV precisam ser maiores que zero.")
    print(f"Investimento: {brl(investimento)}  |  LTV: {brl(ltv)}")
    anterior = None
    for nome, q in etapas:
        if q <= 0:
            sys.exit(f"Etapa '{nome}' com quantidade zero: o funil quebrou antes dela.")
        linha = f"  {nome}: {br(q, 0)}  (custo por unidade {brl(investimento / q)})"
        if anterior:
            linha += f", conversão da etapa anterior {br(q / anterior * 100, 1)}%"
        print(linha)
        anterior = q
    custo_cliente = investimento / etapas[-1][1]
    ltv_ef = ltv * (1 + indicacao)
    print(f"Custo por cliente: {brl(custo_cliente)}")
    if indicacao:
        print(f"LTV com indicação ({br(indicacao, 2)} cliente novo por cliente, uma geração): {brl(ltv_ef)} (adaptação AIL)")
    razao = ltv_ef / custo_cliente
    print(f"LTV ÷ custo por cliente: {br(razao, 1)}x")
    if razao < 1:
        print("Veredito: o anúncio não se paga. Não compre mais mídia: conserte o funil ou o negócio antes.")
    elif razao < FOLGA_FUNIL:
        print(f"Veredito: se paga, mas com folga curta (abaixo de {br(FOLGA_FUNIL, 0)}x, adaptação AIL). "
              "Corte etapas, alinhe a promessa e aumente o LTV antes de escalar.")
    else:
        print("Veredito: o anúncio se paga com folga. Escale aos poucos e meça cada etapa.")


def main(a):
    if len(a) < 2 or a[1] in ("-h", "--help"):
        print(__doc__)
        return
    cmd, args = a[1], a[2:]
    try:
        if cmd == "minimo" and len(args) in (3, 4):
            minimo(*map(num, args))
        elif cmd == "margem" and len(args) >= 3:
            margem(num(args[0]), [num(x) for x in args[1:]])
        elif cmd == "contribuicao" and len(args) >= 3:
            contribuicao(num(args[0]), [num(x) for x in args[1:]])
        elif cmd == "funil" and len(args) >= 4:
            etapas, indic = [], 0.0
            for i, item in enumerate(args[2:], 1):
                if "=" in item:
                    nome, v = item.rsplit("=", 1)
                    nome = nome.strip()
                else:
                    nome, v = f"Etapa {i}", item
                if nome.lower() in ("indicacao", "indicação"):
                    indic = num(v)
                else:
                    etapas.append((nome, num(v)))
            funil(num(args[0]), num(args[1]), etapas, indic)
        else:
            print(__doc__)
            sys.exit(1)
    except ValueError as err:
        sys.exit(f"Número inválido: {err}")
    except ZeroDivisionError:
        sys.exit("Divisão por zero: confira se algum valor veio zerado.")


if __name__ == "__main__":
    main(sys.argv)
'''

MODULOS['retencao_cs'] = r'''#!/usr/bin/env python3
"""Calculadora da missão Retenção e Receita Recorrente · AIL.

Uso (rode pelo caminho completo da pasta da skill):
  calc.py retencao_cs grr MRR_INICIO CONTRACAO CHURN
      Retenção bruta de receita, GRR (RT-08). Valores em R$ no período.

  calc.py retencao_cs nrr MRR_INICIO EXPANSAO CONTRACAO CHURN
      Retenção líquida de receita, NRR, ao lado do GRR (RT-08).

  calc.py retencao_cs ltv RECEITA_ANO1 NRR_% ANOS
      Valor da safra ano a ano com NRR composto (RT-08, RT-11).
      NRR pode ser um valor só (105) ou um por ano separado por barra (98/110/104).

  calc.py retencao_cs anual RETENCAO_MENSAL_%
      Converte retenção mensal em anual e mostra o churn equivalente (RT-03, RT-08).

  calc.py retencao_cs crescimento INICIO FIM PERIODOS
      Taxa de crescimento simples e composta por período (RT-02).

  calc.py retencao_cs fontes AQUISICAO RETENCAO EXPANSAO
      Peso de cada fonte de crescimento por período (RT-02).
      Cada fonte é uma lista separada por barra, um valor por período: 10/18/25.

  calc.py retencao_cs formula ENTRADAS CR1_% CR2_% CR3_% CR4_% PRECO DESCONTO_%
      Fórmula de crescimento de um movimento e economia unitária (RT-11).

  calc.py retencao_cs plano META_RECEITA PRECO DESCONTO_% CR1_% CR2_% CR3_% CR4_%
      Planejamento reverso: da meta de receita nova até as entradas (RT-11).

  calc.py retencao_cs desconto TAXA_GANHO_% PRECO_CHEIO DESCONTO_%
      Taxa de ganho mínima para tirar o desconto sem perder receita (RT-11).

  calc.py retencao_cs ganhos MELHORIA_% CR1_% CR2_% [CR3_% ...]
      Efeito composto de uma melhoria pequena em todas as conversões (RT-12).

  calc.py retencao_cs reunioes TAXA_GANHO_% REUNIOES
      Conversão média por reunião e efeito de uma reunião a mais ou a menos (RT-12).

  calc.py retencao_cs capacidade HORAS_ANO_COM_CLIENTE HORAS_POR_CONTA_ANO CUSTO_ANUAL_CS TICKET_MENSAL
      Carteira máxima de um CS e custo de retenção por conta (RT-13).

  calc.py retencao_cs sustentabilidade RECEITA_ANO1 NRR_% ANOS CUSTO_AQUISICAO CUSTO_ONBOARDING CUSTO_RETENCAO_ANO CUSTO_EXPANSAO_ANO [TETO_%]
      Custo acumulado de ir ao mercado contra a receita acumulada da safra (RT-13).

Números: aceita 1800, 1.800, 1.800,50, R$ 1.800 e 1800.5.
Ponto seguido de exatamente 3 dígitos é milhar (1.800 = mil e oitocentos).
Percentuais: 95 ou 95% (não use 0,95).

Parte do Vibe Project, by @robsonvleite. Licença MIT.
"""
import math
import re
import sys


def num(txt):
    s = str(txt).replace("R$", "").replace("%", "").replace(" ", "").strip()
    if "," in s:
        s = s.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"\d{1,3}(\.\d{3})+", s):
        s = s.replace(".", "")
    return float(s)


def lista(txt):
    return [num(p) for p in str(txt).split("/") if p.strip() != ""]


def br(v, casas=2):
    s = f"{v:,.{casas}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def brl(v):
    return "R$ " + br(v, 2)


def pct(v, casas=1):
    # Mostra a segunda casa quando ela muda o número (91,25% e não 91,2%).
    if casas == 1 and round(v, 1) != round(v, 2):
        casas = 2
    return br(v, casas) + "%"


def checa_pct(nome, v, maximo=100.0):
    if not 0 < v <= maximo:
        sys.exit(f"{nome} fora da faixa (0 a {br(maximo, 0)}%): {br(v, 2)}")


def grr(inicio, contracao, churn, mostrar=True):
    valor = (inicio - contracao - churn) / inicio * 100
    if mostrar:
        print(f"MRR no início: {brl(inicio)}")
        print(f"Perdido em downgrade: {brl(contracao)}  |  Perdido em cancelamento: {brl(churn)}")
        print(f"GRR: {pct(valor)}  (receita da base que ficou, sem contar expansão)")
    return valor


def nrr(inicio, expansao, contracao, churn):
    g = grr(inicio, contracao, churn)
    valor = (inicio + expansao - contracao - churn) / inicio * 100
    print(f"Expansão no período: {brl(expansao)}")
    print(f"NRR: {pct(valor)}")
    if valor >= 100:
        print("Leitura: a base cresce sozinha, mesmo sem cliente novo.")
    else:
        print("Leitura: a base encolhe. O que entra de cliente novo primeiro tapa o buraco.")
    if valor - g >= 5:
        print("Atenção: boa parte do NRR vem de expansão. Se veio de reajuste, mostre o GRR junto (RT-08).")


def ltv(ano1, nrr_txt, anos):
    taxas = lista(nrr_txt)
    anos = int(anos)
    if anos < 1:
        sys.exit("ANOS precisa ser 1 ou mais.")
    receita = ano1
    total = 0.0
    print("Ano | Receita no início do ano | NRR aplicado | LTV acumulado")
    for a in range(1, anos + 1):
        total += receita
        taxa = taxas[min(a - 1, len(taxas) - 1)]
        print(f"{a:>3} | {brl(receita):>24} | {pct(taxa):>12} | {brl(total)}")
        receita = receita * taxa / 100
    print(f"LTV de {anos} ano(s): {brl(total)}")
    print(f"O 1º ano é {pct(ano1 / total * 100)} do total. O resto depende de entregar impacto todo ano.")


def anual(mensal):
    if mensal <= 1:
        sys.exit("Use percentual: 96 para 96% (não 0,96).")
    checa_pct("Retenção mensal", mensal)
    a = (mensal / 100) ** 12 * 100
    print(f"Retenção mensal: {pct(mensal)}  |  churn mensal: {pct(100 - mensal)}")
    print(f"Retenção anual equivalente: {pct(a)}  |  churn anual: {pct(100 - a)}")
    print(f"De cada 100 clientes de janeiro, cerca de {br(100 - a, 0)} saem até dezembro se nada mudar.")


def crescimento(inicio, fim, periodos):
    if inicio <= 0 or periodos <= 0:
        sys.exit("INICIO e PERIODOS precisam ser maiores que zero.")
    simples = (fim - inicio) / inicio * 100
    composta = ((fim / inicio) ** (1 / periodos) - 1) * 100
    print(f"De {brl(inicio)} para {brl(fim)} em {br(periodos, 0)} período(s)")
    print(f"Crescimento total: {pct(simples)}")
    print(f"Crescimento composto por período: {pct(composta, 2)}")
    print("Lembre do efeito denominador: o mesmo ganho em reais vira % menor quando a base cresce.")


def fontes(aq, ret, exp_):
    a, r, e = lista(aq), lista(ret), lista(exp_)
    n = min(len(a), len(r), len(e))
    if n == 0:
        sys.exit("Informe pelo menos um período em cada fonte.")
    print("Período | Aquisição | Retenção | Expansão | Total | % retenção")
    cruz_r = cruz_e = None
    for i in range(n):
        tot = a[i] + r[i] + e[i]
        pr = r[i] / tot * 100 if tot else 0
        print(f"{i + 1:>7} | {br(a[i]):>9} | {br(r[i]):>8} | {br(e[i]):>8} | {br(tot):>7} | {pct(pr)}")
        if cruz_r is None and r[i] > a[i]:
            cruz_r = i + 1
        if cruz_e is None and e[i] > a[i]:
            cruz_e = i + 1
    print(f"Retenção passou a aquisição no período: {cruz_r if cruz_r else 'ainda não'}")
    print(f"Expansão passou a aquisição no período: {cruz_e if cruz_e else 'ainda não'}")


def formula(entradas, cr1, cr2, cr3, cr4, preco, desc):
    for nome, v in (("CR1", cr1), ("CR2", cr2), ("CR3", cr3), ("CR4", cr4)):
        checa_pct(nome, v)
    leads = entradas * cr1 / 100
    oport = leads * cr2 / 100
    qualif = oport * cr3 / 100
    ganhos = qualif * cr4 / 100
    liquido = preco * (1 - desc / 100)
    receita = ganhos * liquido
    print(f"Entradas {br(entradas, 0)} > leads {br(leads, 1)} > oportunidades {br(oport, 1)} > qualificadas {br(qualif, 1)} > ganhos {br(ganhos, 2)}")
    print(f"Preço líquido: {brl(liquido)}  ({brl(preco)} com {pct(desc)} de desconto)")
    print(f"Receita nova comprometida: {brl(receita)}")
    taxa = cr1 * cr2 * cr3 * cr4 / 1e8
    print(f"Por 1 cliente novo: {br(1 / taxa, 1)} entradas, {br(1 / (cr2 * cr3 * cr4 / 1e6), 1)} leads, {br(1 / (cr4 / 100), 1)} qualificadas")
    print(f"Receita nova por 1.000 entradas: {brl(1000 * taxa * liquido)}")


def plano(meta, preco, desc, cr1, cr2, cr3, cr4):
    for nome, v in (("CR1", cr1), ("CR2", cr2), ("CR3", cr3), ("CR4", cr4)):
        checa_pct(nome, v)
    liquido = preco * (1 - desc / 100)
    ganhos = meta / liquido
    qualif = ganhos / (cr4 / 100)
    oport = qualif / (cr3 / 100)
    leads = oport / (cr2 / 100)
    entradas = leads / (cr1 / 100)
    print(f"Meta de receita nova: {brl(meta)}  |  preço líquido: {brl(liquido)}")
    print(f"Clientes novos necessários: {br(math.ceil(ganhos), 0)}  ({br(ganhos, 2)})")
    print(f"Oportunidades qualificadas: {br(math.ceil(qualif), 0)}")
    print(f"Oportunidades: {br(math.ceil(oport), 0)}")
    print(f"Leads: {br(math.ceil(leads), 0)}")
    print(f"Entradas (visitas, contatos, abordagens): {br(math.ceil(entradas), 0)}")
    print("Se a conta pede entradas que você não tem, melhore as conversões antes de comprar volume (RT-12).")


def desconto(taxa, cheio, desc):
    checa_pct("Taxa de ganho", taxa)
    if not 0 <= desc < 100:
        sys.exit(f"Desconto fora da faixa: {br(desc)}")
    com_desc = cheio * (1 - desc / 100)
    minima = taxa * com_desc / cheio
    print(f"Hoje: taxa de ganho {pct(taxa)} com preço de {brl(com_desc)} ({pct(desc)} de desconto)")
    print(f"Sem desconto, a receita empata se a taxa de ganho ficar em {pct(minima, 2)}")
    print(f"Acima de {pct(minima, 2)}, tirar o desconto rende mais. Teste num grupo antes de mudar a tabela.")


def ganhos(melhoria, crs):
    for i, v in enumerate(crs, 1):
        checa_pct(f"CR{i}", v)
    antes = 1.0
    depois = 1.0
    for v in crs:
        antes *= v / 100
        depois *= min(100.0, v * (1 + melhoria / 100)) / 100
    fator = depois / antes
    print(f"{len(crs)} conversões, cada uma melhorando {pct(melhoria)} sobre o valor atual")
    print(f"Conversão total antes: {pct(antes * 100, 3)}  |  depois: {pct(depois * 100, 3)}")
    print(f"Mesma entrada, {br(fator, 2)}x o resultado ({pct((fator - 1) * 100)} a mais)")
    print("A mesma conta vale para baixo: pequenas quedas juntas derrubam a receita (RT-12).")


def reunioes(taxa, n):
    checa_pct("Taxa de ganho", taxa)
    if n < 1:
        sys.exit("REUNIOES precisa ser 1 ou mais.")
    por = (taxa / 100) ** (1 / n)
    print(f"Taxa de ganho {pct(taxa)} em {br(n, 0)} reuniões = conversão média de {pct(por * 100)} por reunião")
    if n > 1:
        print(f"Com uma reunião a menos (mesma qualidade): taxa de ganho {pct(por ** (n - 1) * 100)}")
    print(f"Com uma reunião a mais (mesma qualidade): taxa de ganho {pct(por ** (n + 1) * 100)}")
    melhor = min(1.0, por * 1.05)
    print(f"Se cada reunião converter 5% melhor ({pct(melhor * 100)}): taxa de ganho {pct(melhor ** n * 100)} (simulação, adaptação AIL)")


def capacidade(horas_ano, horas_conta, custo_cs, ticket):
    if horas_conta <= 0:
        sys.exit("HORAS_POR_CONTA_ANO precisa ser maior que zero.")
    contas = horas_ano / horas_conta
    custo_conta = custo_cs / contas
    receita_conta = ticket * 12
    print(f"Carteira máxima por CS: {br(math.floor(contas), 0)} contas ({br(horas_ano, 0)} h ÷ {br(horas_conta, 1)} h por conta)")
    print(f"Custo de retenção por conta: {brl(custo_conta)} por ano")
    print(f"Receita sob cuidado de um CS cheio: {brl(math.floor(contas) * receita_conta)} por ano")
    print(f"Custo de retenção = {pct(custo_conta / receita_conta * 100)} da receita anual de cada conta")


def sustentabilidade(ano1, nrr_txt, anos, c_aq, c_onb, c_ret, c_exp, teto=None):
    taxas = lista(nrr_txt)
    anos = int(anos)
    receita = ano1
    ltv_ac = 0.0
    custo_ac = 0.0
    atingiu = None
    print("Ano | LTV acumulado | Custo no ano | Custo acumulado | Razão")
    for a in range(1, anos + 1):
        ltv_ac += receita
        custo = c_ret + c_exp + (c_aq + c_onb if a == 1 else 0)
        custo_ac += custo
        razao = custo_ac / ltv_ac * 100
        print(f"{a:>3} | {brl(ltv_ac):>13} | {brl(custo):>12} | {brl(custo_ac):>15} | {pct(razao)}")
        if teto is not None and atingiu is None and razao <= teto:
            atingiu = a
        receita = receita * taxas[min(a - 1, len(taxas) - 1)] / 100
    if teto is not None:
        if atingiu:
            print(f"Teto definido por você: {pct(teto)}. O movimento fica dentro do teto a partir do ano {atingiu}.")
        else:
            print(f"Teto definido por você: {pct(teto)}. O movimento não fica dentro do teto neste horizonte.")
    print("Churn cedo pesa dobrado: a safra que sai no 1º ano leva junto todo o custo de aquisição.")
    print("Custos de retenção e expansão fixos por ano (adaptação AIL). Ajuste se a carteira mudar.")


def main(a):
    if len(a) < 2 or a[1] in ("-h", "--help"):
        print(__doc__)
        return
    cmd, args = a[1], a[2:]
    try:
        if cmd == "grr" and len(args) == 3:
            grr(*map(num, args))
        elif cmd == "nrr" and len(args) == 4:
            nrr(*map(num, args))
        elif cmd == "ltv" and len(args) == 3:
            ltv(num(args[0]), args[1], num(args[2]))
        elif cmd == "anual" and len(args) == 1:
            anual(num(args[0]))
        elif cmd == "crescimento" and len(args) == 3:
            crescimento(*map(num, args))
        elif cmd == "fontes" and len(args) == 3:
            fontes(*args)
        elif cmd == "formula" and len(args) == 7:
            formula(*map(num, args))
        elif cmd == "plano" and len(args) == 7:
            plano(*map(num, args))
        elif cmd == "desconto" and len(args) == 3:
            desconto(*map(num, args))
        elif cmd == "ganhos" and len(args) >= 3:
            ganhos(num(args[0]), [num(x) for x in args[1:]])
        elif cmd == "reunioes" and len(args) == 2:
            reunioes(*map(num, args))
        elif cmd == "capacidade" and len(args) == 4:
            capacidade(*map(num, args))
        elif cmd == "sustentabilidade" and len(args) in (7, 8):
            teto = num(args[7]) if len(args) == 8 else None
            sustentabilidade(num(args[0]), args[1], num(args[2]), *map(num, args[3:7]), teto)
        else:
            print(__doc__)
            sys.exit(1)
    except ValueError as err:
        sys.exit(f"Número inválido: {err}")
    except ZeroDivisionError:
        sys.exit("Divisão por zero: confira se algum valor veio zerado.")


if __name__ == "__main__":
    main(sys.argv)
'''

MODULOS['venda_ao_vivo'] = r'''#!/usr/bin/env python3
"""Calculadora da missão Venda ao Vivo · AIL.

Uso (rode pelo caminho completo da pasta da skill):
  calc.py venda_ao_vivo funil INVESTIMENTO CUSTO_POR_INSCRITO COMPARECIMENTO_% CONVERSAO_% TICKET [FATOR_FOLLOWUP]
      Projeção de inscritos, presentes, vendas e receita de uma live ou webinário (VV-08).
      CONVERSAO_% é sobre quem está presente na hora da oferta.
      FATOR_FOLLOWUP (opcional, padrão 1) multiplica as vendas pelo efeito de replay
      e repescagem. Use 1 até ter dado próprio.

  calc.py venda_ao_vivo meta RECEITA_ALVO CUSTO_POR_INSCRITO COMPARECIMENTO_% CONVERSAO_% TICKET
      Quantos inscritos e quanto investimento são necessários para bater uma receita.

Números: aceita 1800, 1.800, 1.800,50, R$ 1.800 e 1800.5.

Parte do Vibe Project, by @robsonvleite. Licença MIT.
"""
import math
import re
import sys


def num(txt):
    s = str(txt).replace("R$", "").replace("%", "").replace(" ", "").strip()
    if "," in s:
        s = s.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"\d{1,3}(\.\d{3})+", s):
        s = s.replace(".", "")
    return float(s)


def br(v, casas=2):
    s = f"{v:,.{casas}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def brl(v):
    return "R$ " + br(v, 2)


def funil(invest, cpi, comp, conv, ticket, fator=1.0):
    inscritos = invest / cpi
    presentes = inscritos * comp / 100
    vendas_live = presentes * conv / 100
    vendas = vendas_live * fator
    receita = vendas * ticket
    print(f"Investimento: {brl(invest)}  ·  custo por inscrito: {brl(cpi)}")
    print(f"Inscritos: {br(inscritos, 0)}")
    print(f"Presentes ({br(comp, 1)}%): {br(presentes, 0)}")
    print(f"Vendas na sessão ({br(conv, 1)}% dos presentes): {br(vendas_live, 1)}")
    if fator != 1:
        print(f"Vendas com replay e repescagem (x{br(fator, 2)}): {br(vendas, 1)}")
    print(f"Receita: {brl(receita)}  ·  retorno sobre o investimento: {br(receita / invest, 2)}x")
    print(f"Custo por venda: {brl(invest / vendas) if vendas else 'sem vendas'}")


def meta(alvo, cpi, comp, conv, ticket):
    vendas = math.ceil(alvo / ticket)
    presentes = math.ceil(vendas / (conv / 100))
    inscritos = math.ceil(presentes / (comp / 100))
    invest = inscritos * cpi
    print(f"Receita alvo: {brl(alvo)}  ·  ticket {brl(ticket)}")
    print(f"Vendas necessárias: {br(vendas, 0)}")
    print(f"Presentes necessários ({br(conv, 1)}% de conversão): {br(presentes, 0)}")
    print(f"Inscritos necessários ({br(comp, 1)}% de comparecimento): {br(inscritos, 0)}")
    print(f"Investimento estimado em inscrição: {brl(invest)}")


def main(a):
    if len(a) < 2 or a[1] in ("-h", "--help"):
        print(__doc__)
        return
    cmd, args = a[1], a[2:]
    try:
        if cmd == "funil" and len(args) in (5, 6):
            vals = list(map(num, args))
            funil(*vals)
        elif cmd == "meta" and len(args) == 5:
            meta(*map(num, args))
        else:
            print(__doc__)
            sys.exit(1)
    except ValueError as err:
        sys.exit(f"Número inválido: {err}")
    except ZeroDivisionError:
        sys.exit("Divisão por zero: confira se algum valor veio zerado.")


if __name__ == "__main__":
    main(sys.argv)
'''


def main(argv):
    if len(argv) < 2 or argv[1] not in MODULOS:
        print(__doc__)
        sys.exit(1)
    missao = argv[1]
    ns = {"__name__": "ail_calc_" + missao}
    exec(compile(MODULOS[missao], "calc.py " + missao, "exec"), ns)
    ns["main"](["calc.py " + missao] + argv[2:])


if __name__ == "__main__":
    main(sys.argv)
