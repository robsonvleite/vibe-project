#!/usr/bin/env python3
"""
vp-checkup · render.py
Parte do Vibe Project, by @robsonvleite. Licenca MIT.

Uso:  python3 scripts/render.py dados.json "/caminho/de/saida.pdf"

O dados.json contem SOMENTE respostas cruas do usuario (numeros que ele ve
no painel) e os textos de leitura. Todo valor derivado - valor entregue,
multiplo, preco justo, gap, custo anual, concentracao, barras e projecao,
e calculado aqui. Nunca preencha um derivado no JSON.
"""
import json, os, subprocess, sys, tempfile
from math import ceil
from datetime import date

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# --- premissas do metodo (as duas unicas coisas que o usuario nao informa) ---
ANCORA = 3.0            # regua conservadora de preco justo
CUSTO_HORA = 25.0       # R$/hora de equipe do cliente
DESPERDICIO = 0.10      # fatia da verba que deixa de queimar
ATEND_POR_FECHAMENTO = 2.0   # horas de atendimento poupadas por fechamento reativado
PISO_RECEITA = 0.10     # piso de receita nova quando o usuario nao acompanha
PERMANENCIA_PADRAO = 12 # meses, quando ele nunca perdeu cliente
PISO_REPRECIFICACAO = 1.5    # o cenario corrigido nunca cobra menos que 1,5x o de hoje
FATIA_NOVOS = 0.40           # entradas por canal ativo em 12 meses, sobre a carteira atual
MIN_NOVOS = 5
VERSAO = "2.1.0"
ICON_IND = ('<svg viewBox="0 0 24 24"><circle cx="8" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/>'
            '<path d="M2.5 19c0-3.2 2.5-5 5.5-5s5.5 1.8 5.5 5"/><path d="M14 14.4c.9-.3 1.9-.4 3-.4 2.6 0 4.5 1.6 4.5 4.5"/></svg>')
ICON_OUT = ('<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="2"/><path d="M7.8 7.8a6 6 0 000 8.4"/>'
            '<path d="M16.2 7.8a6 6 0 010 8.4"/><path d="M4.9 4.9a10 10 0 000 14.2"/><path d="M19.1 4.9a10 10 0 010 14.2"/></svg>')
POR_EXTENSO = ["Nenhum", "Um", "Dois", "Três", "Quatro", "Cinco"]

MESES = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun",
         "Jul", "Ago", "Set", "Out", "Nov", "Dez"]


def brl(v):
    return "R$\u00a0" + f"{round(v):,}".replace(",", ".")


def kbrl(v):
    return "R$\u00a0" + f"{v/1000:.1f}".replace(".", ",") + "k"


def li(itens):
    return "".join(f"<li>{x}</li>" for x in itens)


def linhas(itens):
    """itens: [(nome, desc, valor)] - descarta os zerados."""
    out = [x for x in itens if x[2] > 0]
    if not out:
        out = [("Não medido hoje", "Sem número informado, fica fora da conta", 0)]
    return ("".join(f'<tr><td>{n}<div class="d">{d}</div></td>'
                    f'<td class="r">{brl(v)}</td></tr>' for n, d, v in out),
            sum(v for _, _, v in out))


def pct(v):
    return f"{v:.0f}%"


def x(v, casas=1):
    return f"{v:.{casas}f}".replace(".", ",") + "x"


def escala_multiplo(mult):
    """Régua da capa: zonas 0-1x, 1-3x, 3x+ e o marcador da operação."""
    topo = max(6.0, ceil(mult * 1.15))
    z1, z2 = 1 / topo * 100, 2 / topo * 100
    z3 = 100 - z1 - z2
    pos = min(max(mult / topo * 100, 0.4), 99.6)
    lado = "mk rt" if pos > 80 else "mk"
    ticks = [0, 1, 3, int(topo)]
    tk = "".join(f'<span style="left:{t/topo*100:.2f}%">{t}x</span>' for t in ticks)
    return (f'<div class="scale"><div class="trk"><i class="z1" style="width:{z1:.2f}%"></i>'
            f'<i class="z2" style="width:{z2:.2f}%"></i><i class="z3" style="width:{z3:.2f}%"></i></div>'
            f'<div class="{lado}" style="left:{pos:.2f}%;top:0"><span>Você · {x(mult)}</span></div>'
            f'<div class="tk">{tk}</div></div>')


def linha_do_tempo(meses, padrao):
    total = 12 * max(1, ceil(meses / 12))
    cheias = min(int(round(meses)), total)
    passo = 1 if total == 12 else 3
    cels = "".join(
        f'<div class="{"on" if i < cheias else ""}">{(i + 1) if (i + 1) % passo == 0 or passo == 1 else ""}</div>'
        for i in range(total))
    grade = f'<div class="tl" style="grid-template-columns:repeat({total},1fr)">{cels}</div>'
    if padrao:
        nota = ("Você nunca perdeu um cliente, então o cálculo usa 12 meses de permanência. "
                "Cada célula acesa é um mês pago.")
    elif cheias < 12:
        nota = (f"Cada célula acesa é um mês pago. O cliente médio sai no mês {cheias}: "
                f"{12 - cheias} meses do ano ficam sem esse contrato.")
    else:
        nota = f"Cada célula acesa é um mês pago. O cliente médio fica {meses:g} meses."
    return grade, nota


def barras_valor(val_cli, ticket):
    ancora = ticket * ANCORA
    topo = max(val_cli, ticket, ancora) or 1
    itens = [("Valor comprovado", val_cli, "a"),
             ("Preço cobrado", ticket, "b"),
             (f"Âncora de {ANCORA:.0f}x", ancora, "c")]
    html = '<div class="vb">' + "".join(
        f'<div class="rw"><span>{n}</span><div class="tr"><div class="f {c}" '
        f'style="width:{max(v / topo * 100, 0.6):.2f}%"></div></div><b>{brl(v)}</b></div>'
        for n, v, c in itens) + "</div>"
    if val_cli >= ancora:
        nota = (f"A âncora é o valor que sustenta o preço de hoje. O valor comprovado já passa "
                f"dela: quem ficou para trás foi o preço, não a entrega.")
    else:
        nota = (f"A âncora é o valor que sustenta o preço de hoje. Faltam {brl(ancora - val_cli)} "
                f"de valor comprovado por cliente para chegar nela.")
    return html, nota


def medidor(on):
    return '<div class="meter">' + "".join(
        f'<i class="{"on" if i < on else ""}"></i>' for i in range(10)) + "</div>"


def notas_risco(conc, igual, pv, pe):
    if igual:
        nc = "A carteira paga parecido: nenhum contrato pesa mais que os outros."
    elif conc >= 25:
        nc = f"do faturamento em um contrato só. Se ele sair, {pct(conc)} do mês vai junto."
    else:
        nc = f"do faturamento no maior contrato. A carteira não depende de um cliente só."
    if pv >= 100:
        nv = "Nenhuma venda fecha sem você na conversa."
    elif pv >= 50:
        nv = "A maior parte das vendas ainda depende de você na conversa."
    elif pv > 0:
        nv = "A maior parte das vendas já fecha sem você."
    else:
        nv = "Nenhuma venda depende de você."
    if pe >= 100:
        ne = "Toda entrega passa pela sua mão."
    elif pe >= 50:
        ne = "Mais da metade das entregas ainda passa por você."
    elif pe > 0:
        ne = "O time executa. Uma parte das decisões ainda volta para você."
    else:
        ne = "A entrega roda inteira sem você."
    return nc, nv, ne


def demanda(ind, horas):
    ind = max(0, min(5, int(ind)))
    tiles = '<div class="tiles">' + "".join(
        f'<div class="tile ind">{ICON_IND}<b>Indicação</b><span>cliente {i + 1}</span></div>' if i < ind else
        f'<div class="tile">{ICON_OUT}<b>Outra origem</b><span>cliente {i + 1}</span></div>'
        for i in range(5)) + "</div>"
    fora = 5 - ind
    if ind == 5:
        frase = "Cinco de cinco por indicação. Nenhum veio de um canal que você liga e desliga."
    elif ind == 0:
        frase = "Nenhum por indicação. As cinco entradas vieram de outra origem."
    elif fora == 1:
        frase = f"{POR_EXTENSO[ind]} de cinco por indicação. Só um veio de outra origem."
    else:
        frase = (f"{POR_EXTENSO[ind]} de cinco por indicação. Os outros "
                 f"{POR_EXTENSO[fora].lower()} vieram de outra origem.")
    nota_score = ("nenhuma das últimas cinco entradas veio de fora da indicação" if fora == 0
                  else "das últimas cinco entradas vieram de fora da indicação")
    nota_prosp = ("nenhuma hora da semana reservada para buscar cliente" if float(horas) == 0
                  else "horas da semana reservadas para buscar cliente")
    return tiles, frase, nota_score, nota_prosp


def ordem_html(ordem, titulos):
    ids = [p.strip() for p in ordem.replace("->", "→").split("→") if p.strip()]
    if sorted(ids) != ["01", "02", "03"]:
        ids = ["01", "03", "02"]
    passos = []
    for i, g in enumerate(ids):
        passos.append(f'<div class="card"><div class="k">{i + 1}º · gargalo {g}</div>'
                      f'<h3>{titulos[g]}</h3></div>')
    html = ('<div class="flow">' + '<div class="ar">→</div>'.join(passos) + "</div>")
    nota = ("preço primeiro, porque financia os outros dois" if ids[0] == "01" else "")
    return html, nota


def grafico_projecao(proj, ns, ticket, alvo):
    topo = max(proj) or 1
    rot = ["Hoje", "Mês 3", "Mês 6", "Mês 12"]
    cols, xl = "", ""
    for i, v in enumerate(proj):
        h = max(v / topo * 100 * 0.84, 2)
        if i == 0:
            cor = "background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.22)"
            cv = "color:rgba(255,255,255,.75)"
        else:
            cor = "background:linear-gradient(180deg,#FFA01A,#AA1818)"
            cv = "color:#FFA01A"
        cols += (f'<div class="col"><div class="cv" style="{cv}">{kbrl(v)}</div>'
                 f'<div class="cb" style="height:{h:.1f}%;{cor}"></div></div>')
        tk = ticket if i == 0 else alvo
        xl += f'<div><b>{rot[i]}</b>{ns[i]} × {brl(tk)}</div>'
    linhas = "".join(f'<div class="gl" style="bottom:{p}%"></div>' for p in (25, 50, 75))
    return f'<div class="chart">{linhas}{cols}</div><div class="xl">{xl}</div>'


def composicao(perf, efic):
    tot = perf + efic
    if tot <= 0:
        return ('<div class="comp"><i class="zr"></i></div>', "nenhum valor comprovado hoje")
    pp = perf / tot * 100
    html = '<div class="comp">'
    if perf > 0:
        html += f'<i class="pf" style="width:{pp:.2f}%"></i>'
    if efic > 0:
        html += f'<i class="ef" style="width:{100 - pp:.2f}%"></i>'
    html += "</div>"
    txt = (f'<span style="color:#fff">Performance {pct(pp)}</span> · '
           f'<span class="o">Eficiência {pct(100 - pp)}</span>')
    return html, txt


def carteira(n, ticket, maior, igual):
    fat = n * ticket
    if n <= 0:
        return "", ""
    if igual or n == 1:
        vals = [(ticket, False)] * n
        txt = f"{n} contratos de {brl(ticket)}"
    else:
        resto = max(fat - maior, 0) / (n - 1)
        vals = [(maior, True)] + [(resto, False)] * (n - 1)
        txt = f"maior contrato + {n - 1} na média de {brl(resto)}"
    largura = 686 - 40
    html = '<div class="carteira">'
    for v, mx in vals:
        w = v / fat * 100 if fat else 0
        rot = brl(v) if w / 100 * largura >= 78 else ""
        html += f'<i class="{"mx" if mx else ""}" style="flex:0 0 calc({w:.3f}% - 3px)">{rot}</i>'
    html += "</div>"
    return html, txt


def calcular(d):
    n = int(d["n_clientes"])
    ticket = float(d["ticket"])
    padrao = float(d["meses_permanencia"]) == 0
    meses = float(d["meses_permanencia"]) or PERMANENCIA_PADRAO

    tk_venda = float(d["ticket_venda"])
    receita_nova = float(d["vendas_mes"]) * tk_venda
    desc_receita = f'{int(d["vendas_mes"])} fechamentos por mês × {brl(tk_venda)}'
    if receita_nova == 0 and float(d.get("faturamento_cliente", 0)) > 0:
        receita_nova = float(d["faturamento_cliente"]) * PISO_RECEITA
        desc_receita = (f'Piso de {int(PISO_RECEITA*100)}% sobre {brl(float(d["faturamento_cliente"]))} '
                        f'de faturamento do cliente: a atribuição não é acompanhada hoje')
    perf_rows, perf_sub = linhas([
        ("Receita nova gerada", desc_receita, receita_nova),
        ("Recuperação de base",
         f'{int(d["vendas_reativacao"])} reativações por mês × {brl(tk_venda)}',
         float(d["vendas_reativacao"]) * tk_venda),
    ])

    verba = float(d["verba_mes"])
    reativados = float(d["vendas_reativacao"])
    efic_rows, efic_sub = linhas([
        ("Verba que parou de queimar",
         f'{int(DESPERDICIO*100)}% de {brl(verba)} de mídia sem retorno',
         verba * DESPERDICIO),
        ("Atendimento poupado",
         f'{int(reativados)} reativações × {ATEND_POR_FECHAMENTO:g} h × {brl(CUSTO_HORA)} por hora',
         reativados * ATEND_POR_FECHAMENTO * CUSTO_HORA),
    ])

    val_cli = perf_sub + efic_sub
    val_mes, fat_mes = val_cli * n, ticket * n
    mult = val_cli / ticket if ticket else 0
    preco_justo = round(val_cli / ANCORA / 50) * 50
    gap_mes = max(0.0, (preco_justo - ticket) * n)

    maior = float(d["maior_cliente"]) or ticket
    pct_vendas = (10 - int(d["vendas_sem_dono"])) * 10
    pct_entregas = (10 - int(d["entregas_sem_dono"])) * 10

    # --- cenario corrigido -------------------------------------------------
    # O preco alvo nunca fica abaixo do praticado hoje: quando o valor nao e
    # medido, o multiplo desaba e a ancora sozinha mandaria BAIXAR o preco.
    ticket_alvo = max(preco_justo, ticket * PISO_REPRECIFICACAO)
    novos_12 = max(MIN_NOVOS, ceil(n * FATIA_NOVOS))
    novos_6 = max(2, ceil(novos_12 * 0.4))

    proj = [fat_mes, ticket_alvo * n, ticket_alvo * (n + novos_6),
            ticket_alvo * (n + novos_12)]
    topo = max(proj) or 1
    delta_pct = (proj[3] / fat_mes - 1) * 100 if fat_mes else 0
    ganho_mes = (ticket_alvo - ticket) * n
    nao_entra_ano = (proj[3] - fat_mes) * 12

    hoje = date.today()

    igual = float(d["maior_cliente"]) == 0 or maior == ticket
    conc = maior / fat_mes * 100 if fat_mes else 0
    nota_conc, nota_vendas, nota_entregas = notas_risco(conc, igual, pct_vendas, pct_entregas)
    tl_html, tl_nota = linha_do_tempo(meses, padrao)
    vb_html, vb_nota = barras_valor(val_cli, ticket)
    tiles, frase, nota_score, nota_prosp = demanda(d["indicacoes"], d["horas_prospeccao"])
    g1_tit = "Preço desancorado do valor" if preco_justo > ticket else "Valor entregue sem prova"
    ord_html, ord_nota = ordem_html(d.get("ordem", "01 → 03 → 02"),
                                    {"01": g1_tit, "02": d["gargalo2_tit"], "03": d["gargalo3_tit"]})
    ns = [n, n, n + novos_6, n + novos_12]
    if mult >= ANCORA:
        cover = ("Esse número é a distância entre o valor que a sua operação devolve todo mês e o "
                 "preço que você colocou nela. Acima de 3x, o preço ficou baixo para o que a "
                 "entrega vale.")
    elif mult >= 1:
        cover = ("Esse número é a distância entre o valor que a sua operação devolve todo mês e o "
                 "preço que você colocou nela. Entre 1x e 3x, o valor existe, mas não tem folga "
                 "para defender o preço na renovação.")
    else:
        cover = ("Esse número é a distância entre o valor que a sua operação consegue comprovar "
                 "todo mês e o preço que você colocou nela. Abaixo de 1x, o cliente vê menos valor "
                 "do que paga, e cada renovação vira negociação de preço.")

    t = {
        "COMPOSICAO_HTML": composicao(perf_sub, efic_sub)[0],
        "COMPOSICAO_TXT": composicao(perf_sub, efic_sub)[1],
        "CARTEIRA_HTML": carteira(n, ticket, maior, igual)[0],
        "CARTEIRA_TXT": carteira(n, ticket, maior, igual)[1],
        "VERSAO": VERSAO, "COVER_LEAD": cover, "SCALE_HTML": escala_multiplo(mult),
        "TIMELINE_HTML": tl_html, "TIMELINE_NOTE": tl_nota,
        "VALBARS_HTML": vb_html, "VALBARS_NOTE": vb_nota,
        "NOTA_CONC": nota_conc, "NOTA_VENDAS": nota_vendas, "NOTA_ENTREGAS": nota_entregas,
        "DOTS_VENDAS": medidor(pct_vendas // 10), "DOTS_ENTREGAS": medidor(pct_entregas // 10),
        "TILES_HTML": tiles, "DEMANDA_FRASE": frase,
        "NOTA_SCORE": nota_score, "NOTA_PROSPEC": nota_prosp,
        "ORDEM_HTML": ord_html, "ORDEM_NOTE": (f" · {ord_nota}" if ord_nota else ""), "NOVOS_M12": str(novos_12),
        "PROJ_CHART_HTML": grafico_projecao(proj, ns, ticket, ticket_alvo),
        "DIR": SKILL_DIR,
        "MARCA": d["marca"], "MES_ANO": f"{MESES[hoje.month-1]} {hoje.year}",
        "NICHO_CURTO": d["nicho_curto"], "N_CLIENTES": str(n),
        "TICKET": brl(ticket),
        "PERMANENCIA": f"{meses:g} meses", "LTV": brl(ticket * meses),
        "PERF_ROWS": perf_rows, "PERF_SUB": brl(perf_sub),
        "EFIC_ROWS": efic_rows, "EFIC_SUB": brl(efic_sub),
        "PREMISSAS": (f"Premissas do cálculo: {int(DESPERDICIO*100)}% de desperdício sobre a verba "
                      f"gerenciada, {ATEND_POR_FECHAMENTO:g} h de atendimento por fechamento reativado e "
                      f"hora de equipe a {brl(CUSTO_HORA)}. Todas deliberadamente conservadoras."),
        "VAL_CLIENTE": brl(val_cli), "VAL_MES": brl(val_mes), "FAT_MES": brl(fat_mes),
        "MULTIPLO": f"{mult:.1f}".replace(".", ",") + "x",
        "MULTIPLO_EXATO": f"{mult:.2f}".replace(".", ",") + "x",
        "PRECO_JUSTO": brl(preco_justo), "TICKET_ALVO": brl(ticket_alvo),
        "GAP_MES": brl(ganho_mes), "CUSTO_ANO": brl(nao_entra_ano),
        "PROJ_DELTA": f"+{delta_pct:.0f}%",
        "NOVOS_M6": str(novos_6), "NOVOS_M12": str(novos_12),
        "K_MESA": "Deixa na mesa" if gap_mes > 0 else "Pode entrar / mês",
        "DESC_MESA": ("deixados na mesa todo mês, só no gargalo de preço" if gap_mes > 0
                      else "por mês que a mesma carteira geraria no cenário corrigido"),
        "CUSTO_DESC": ("de receita que deixa de entrar nos próximos 12 meses, comparando o "
                       "cenário corrigido com o de hoje. Não inclui o que a operação atual "
                       "já perde em cliente que não entrou."),
        "CONCENTRACAO": f"{maior/fat_mes*100:.0f}%" if fat_mes else "0%",
        "MAIOR_CLI_MES": brl(maior) + " / mês",
        "PCT_VENDAS": f"{pct_vendas}%", "PCT_ENTREGAS": f"{pct_entregas}%",
        "DOIS_SAEM": f"{min(100, 2/n*100):.0f}% do MRR",
        "DEMANDA_SCORE": f"{5 - int(d['indicacoes'])} / 5",
        "HORAS_PROSPEC": f"{float(d['horas_prospeccao']):g} h",
        "PROJ_M0": kbrl(proj[0]), "PROJ_M3": kbrl(proj[1]),
        "PROJ_M6": kbrl(proj[2]), "PROJ_M12": kbrl(proj[3]),
        "H_M0": f"{proj[0]/topo*100:.0f}", "H_M3": f"{proj[1]/topo*100:.0f}",
        "H_M6": f"{proj[2]/topo*100:.0f}", "H_M12": f"{proj[3]/topo*100:.0f}",
        "N_M6": str(n + novos_6), "N_M12": str(n + novos_12),
        "LI_FORCAS": li(d["forcas"]), "LI_GAPS": li(d["gaps"]),
        "LI_CONTROLA": li(d["controla"]), "LI_NAO_CONTROLA": li(d["nao_controla"]),
        "LEITURA_RETRATO": d["leitura_retrato"], "LEITURA_RISCO": d["leitura_risco"],
        "LEITURA_DEMANDA": d["leitura_demanda"],
        "GARGALO1_TXT": (
            (f'Você devolve {brl(val_cli)} por cliente e cobra {brl(ticket)}. '
             f'Mesmo numa âncora conservadora de {ANCORA:.0f}x, o preço justo da sua entrega '
             f'atual está em torno de {brl(preco_justo)} por cliente. O gap não é opinião de '
             f'mercado: é a sua própria conta.')
            if preco_justo > ticket else
            (f'Você cobra {brl(ticket)} por cliente e só consegue comprovar {brl(val_cli)} de '
             f'valor devolvido. Não é que a entrega valha pouco: é que ela não é medida, então '
             f'não existe número na mesa para defender o preço. Enquanto isso, a renovação '
             f'depende de percepção, e percepção não se negocia.')),
        "GARGALO1_TIT": g1_tit,
        "GARGALO2_TIT": d["gargalo2_tit"], "GARGALO2_TXT": d["gargalo2_txt"],
        "GARGALO3_TIT": d["gargalo3_tit"], "GARGALO3_TXT": d["gargalo3_txt"],
        "ORDEM": d.get("ordem", "01 → 03 → 02"),
    }
    return t


def render(html, saida):
    tmp = os.path.join(tempfile.mkdtemp(), "diag.html")
    open(tmp, "w", encoding="utf-8").write(html)
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page(viewport={"width": 794, "height": 1115})
            pg.goto("file://" + tmp)
            pg.wait_for_selector("body[data-fit]", state="attached", timeout=15000)
            pg.wait_for_timeout(300)
            cheias = pg.evaluate("Array.from(document.querySelectorAll('.pg')).map((p, i) => "
                                 "p.dataset.overflow ? i + 1 : 0).filter(Boolean)")
            if cheias:
                print("AVISO: texto longo demais nas páginas " + ", ".join(map(str, cheias)) +
                      ". Encurte as leituras, gaps ou gargalos dessas páginas e rode de novo.",
                      file=sys.stderr)
            pg.pdf(path=saida, width="210mm", height="295mm", print_background=True)
            b.close()
    except ImportError:
        subprocess.run(["chromium", "--headless", "--no-sandbox", "--no-pdf-header-footer",
                        f"--print-to-pdf={saida}", "file://" + tmp], check=True)


def main():
    dados = json.load(open(sys.argv[1], encoding="utf-8"))
    saida = sys.argv[2]
    html = open(os.path.join(SKILL_DIR, "assets", "template.html"), encoding="utf-8").read()
    for k, v in calcular(dados).items():
        html = html.replace("{{" + k + "}}", str(v))
    if "{{" in html:
        import re
        print("TOKEN NAO PREENCHIDO:", set(re.findall(r"\{\{[A-Z0-9_]+\}\}", html)), file=sys.stderr)
        sys.exit(1)
    render(html, saida)
    print("OK", saida)


if __name__ == "__main__":
    main()
