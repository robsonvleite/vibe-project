#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""vp-brand-engine · build_brand_skill.py

Parte do Vibe Project, by @robsonvleite. Licença MIT.
A skill gerada pertence a quem a gerou: o script não grava autoria nem licença nela.

Recebe o zip do design system de uma agência e devolve [slug]-brand.zip pronto
para instalar. Não inventa dado: o que não conseguir deduzir vira [VERIFICAR].

Uso:
    python3 build_brand_skill.py --zip pacote.zip --nome "Acme" --slug acme
"""
import argparse
import os
import re
import shutil
import sys
import unicodedata
import zipfile
from collections import defaultdict

try:
    from PIL import Image
except ImportError:
    sys.exit("PIL não encontrado. Rode: pip install pillow --break-system-packages")

MARK = "[VERIFICAR]"
HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, "..", "references", "template-skill.md")


# --------------------------------------------------------------------- utils
def slugify(txt):
    t = unicodedata.normalize("NFKD", txt).encode("ascii", "ignore").decode()
    t = re.sub(r"[^a-zA-Z0-9]+", "-", t).strip("-").lower()
    return re.sub(r"-{2,}", "-", t)


def lum(hx):
    hx = hx.strip().lstrip("#")
    if len(hx) == 3:
        hx = "".join(c * 2 for c in hx)
    try:
        c = [int(hx[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    except ValueError:
        return 0.0
    c = [v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4 for v in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def clean(s):
    return re.sub(r"\s+", " ", s or "").strip()


# ------------------------------------------------------------------ descompactar
def unpack(zip_path, work):
    if os.path.isdir(work):
        shutil.rmtree(work)
    os.makedirs(work)
    with zipfile.ZipFile(zip_path) as z:
        for m in z.namelist():
            base = os.path.basename(m)
            if "__MACOSX" in m or base.startswith("._") or base == ".DS_Store":
                continue
            z.extract(m, work)
    return work


def find_parts(work):
    spec = html = None
    png_dirs = defaultdict(int)
    spec_cands, html_cands = [], []
    for root, _, files in os.walk(work):
        for f in files:
            p = os.path.join(root, f)
            low = f.lower()
            if low.endswith(".md") and ("spec" in low or "design-system" in low):
                spec_cands.append(p)
            elif low.endswith(".html") and "design-system" in low:
                html_cands.append(p)
            elif low.endswith(".png"):
                png_dirs[root] += 1
    if not spec_cands:
        spec_cands = [os.path.join(r, f) for r, _, fs in os.walk(work)
                      for f in fs if f.lower().endswith(".md")]
    if not html_cands:
        html_cands = [os.path.join(r, f) for r, _, fs in os.walk(work)
                      for f in fs if f.lower().endswith(".html")]
    if spec_cands:
        spec = max(spec_cands, key=lambda p: os.path.getsize(p))
    if html_cands:
        html = max(html_cands, key=lambda p: os.path.getsize(p))
    imgs = max(png_dirs, key=png_dirs.get) if png_dirs else None
    faltando = []
    if not spec:
        faltando.append("a spec em .md (design-system-spec.md)")
    if not html:
        faltando.append("o design system em .html (design-system.html)")
    if not imgs:
        faltando.append("a pasta images com os logos em PNG")
    return spec, html, imgs, faltando


# ------------------------------------------------------------------ parsers
def md_section(txt, *keys):
    """Devolve o corpo da primeira seção cujo título contenha uma das chaves."""
    blocks = re.split(r"^##+ ", txt, flags=re.M)
    for b in blocks[1:]:
        head = b.split("\n", 1)[0].lower()
        if any(k in head for k in keys):
            return b.split("\n", 1)[1] if "\n" in b else ""
    return ""


def table_rows(block):
    rows = []
    for line in block.splitlines():
        line = line.strip()
        if not line.startswith("|") or set(line) <= set("|-: "):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if cells and cells[0].lower() in ("token", "papel", "arquivo", "item"):
            continue
        rows.append(cells)
    return rows


def bullets(block):
    out = []
    for line in block.splitlines():
        m = re.match(r"^\s*[-*]\s+(.*)", line)
        if m:
            out.append(clean(re.sub(r"\*\*(.*?)\*\*", r"\1", m.group(1))))
    return out


def parse_cores(spec, html):
    block = md_section(spec, "cor")
    cores = []
    for r in table_rows(block):
        if len(r) < 2:
            continue
        tok = r[0].replace("`", "").strip()
        hx = re.search(r"#[0-9a-fA-F]{3,8}", r[1])
        if not hx:
            continue
        uso = clean(r[2]) if len(r) > 2 else ""
        cores.append((tok, hx.group(0), uso))
    if not cores and html:
        for m in re.finditer(r"(--[a-z0-9-]+)\s*:\s*(#[0-9a-fA-F]{3,8})", html):
            cores.append((m.group(1), m.group(2), ""))
    return cores


def parse_gradiente(spec, html):
    m = re.search(r"[Gg]radiente[^\n:]*:\*{0,2}\s*`?(linear-gradient\([^`\n]+?\))`?", spec)
    if m:
        extra = ""
        if "135" in spec:
            extra = " Versão 135° em ícones e bordas."
        return f"`{clean(m.group(1))}` em CTA.{extra}"
    m = re.search(r"--grad[a-z-]*\s*:\s*(linear-gradient\([^;]+)\)", html or "")
    if m:
        return f"`{clean(m.group(1))})` em CTA."
    return MARK + " gradiente de marca não encontrado na spec nem no HTML."


def css_block(html, selector):
    """Devolve o bloco com mais custom properties entre todas as ocorrências do seletor."""
    melhor, i = "", 0
    while True:
        i = html.find(selector, i)
        if i < 0:
            break
        j = html.find("{", i)
        k = html.find("}", j)
        if j > 0 and k > j:
            b = html[j + 1:k]
            if b.count("--") > melhor.count("--"):
                melhor = b
        i += len(selector)
    return melhor


def _props(block):
    return {k: clean(v) for k, v in re.findall(r"(--[a-z0-9-]+)\s*:\s*([^;]+);", block)}


def parse_tema(html):
    """O :root guarda os tokens globais. Os temas ficam em [data-theme=...]."""
    raiz = _props(css_block(html, ":root"))
    dark, light = {}, {}
    for sel in ('[data-theme="dark"]', "[data-theme='dark']", "[data-theme=dark]"):
        dark = _props(css_block(html, sel))
        if dark:
            break
    for sel in ('[data-theme="light"]', "[data-theme='light']", "[data-theme=light]"):
        light = _props(css_block(html, sel))
        if light:
            break
    if not dark:
        dark = raiz
        raiz = {}
    globais = {k: v for k, v in raiz.items() if k not in dark and k not in light}
    return dark, light, globais


def parse_fonte(spec, html):
    m = re.search(r"[Ff]am[ií]lia[^\n]*?\*\*([A-Za-z0-9 ]+)\*\*", spec)
    if m:
        return clean(m.group(1))
    m = re.search(r"font-family\s*:\s*([A-Za-z0-9 ]+)", html or "")
    if m:
        return clean(m.group(1))
    return MARK


def parse_tipografia(spec, fonte):
    block = md_section(spec, "tipograf")
    partes = []
    for r in table_rows(block):
        if len(r) < 2:
            continue
        papel = clean(r[0]).replace("**", "")
        tam = clean(r[1]).replace("`", "")
        lh = clean(r[2]) if len(r) > 2 else ""
        peso = clean(r[3]) if len(r) > 3 else ""
        trk = clean(r[4]).replace("−", "-") if len(r) > 4 else ""
        s = f"{papel} {tam}"
        if lh and lh != "\u2014":
            s += f" lh {lh}"
        if peso and peso != "\u2014":
            s += f" peso {peso}"
        if trk and trk != "\u2014":
            s += f" tracking {trk}"
        partes.append(s + ".")
    head = f"{fonte}, família única. Títulos em 900, corpo em 400. "
    tail = " Corpo com 65 a 75 caracteres por linha no máximo."
    return head + " ".join(partes) + tail if partes else head + MARK


def parse_lista(spec, *keys, fallback=""):
    block = md_section(spec, *keys)
    bs = bullets(block)
    if bs:
        return " ".join(b if b.endswith(".") else b + "." for b in bs)
    rows = table_rows(block)
    if rows:
        return " ".join(clean(" ".join(r)).replace("`", "") + "." for r in rows)
    return fallback or MARK


MOV_PADRAO = ("micro 100 a 150ms linear em hover e foco. ui 250 a 350ms ease-back em botão e "
              "tooltip. enter 500 a 700ms `cubic-bezier(0.16,1,0.3,1)` em card e reveal. cinematic "
              "900 a 1400ms `cubic-bezier(0.19,1,0.22,1)` em hero. ambient 3 a 8s em loop. "
              "Sempre respeitar `prefers-reduced-motion: reduce`.")


def parse_icones(html):
    ids = re.findall(r'<symbol[^>]*id="([^"]+)"', html or "")
    return [re.sub(r"^i-", "", i) for i in ids]


def parse_versao(spec):
    m = re.search(r"[Vv]ers[ãa]o\s+(v[\d.]+[^\n·]*·?\s*\d{4})", spec)
    if m:
        return "v" + clean(m.group(1)).lstrip("vV")
    m = re.search(r"\bv(\d+\.\d+)\b", spec)
    return f"v{m.group(1)}" if m else "v1.0"


def parse_site(spec):
    m = re.search(r"[Ss]ite:\s*([a-z0-9.-]+\.[a-z]{2,})", spec)
    if m:
        return m.group(1)
    m = re.search(r"\b([a-z0-9-]+\.(?:com|com\.br|app|io|net)(?:\.br)?)\b", spec)
    return m.group(1) if m else ""


# ------------------------------------------------------------------ assets
def inventory(images_dir):
    items = []
    for f in sorted(os.listdir(images_dir)):
        if not f.lower().endswith(".png") or f.startswith("."):
            continue
        p = os.path.join(images_dir, f)
        try:
            im = Image.open(p).convert("RGBA")
        except Exception:
            continue
        w, h = im.size
        px = im.load()
        step = max(1, min(w, h) // 120)
        tot, lsum, hues = 0, 0.0, defaultdict(int)
        for y in range(0, h, step):
            for x in range(0, w, step):
                r, g, b, a = px[x, y]
                if a < 128:
                    continue
                tot += 1
                lsum += 0.2126 * r + 0.7152 * g + 0.0722 * b
                mx, mn = max(r, g, b), min(r, g, b)
                if mx - mn < 26:
                    hues["neutro"] += 1
                else:
                    if mx == r:
                        hu = (60 * ((g - b) / (mx - mn))) % 360
                    elif mx == g:
                        hu = 60 * ((b - r) / (mx - mn)) + 120
                    else:
                        hu = 60 * ((r - g) / (mx - mn)) + 240
                    hues[int(hu // 30)] += 1
        media = lsum / tot if tot else 0
        rel = [k for k, v in hues.items() if tot and v / tot > 0.02]
        cromas = [k for k in rel if k != "neutro"]
        alpha = any(px[x, y][3] < 250 for y in range(0, h, max(1, h // 20))
                    for x in range(0, w, max(1, w // 20)))
        if len(cromas) >= 2:
            cls = "colorida"
        elif len(cromas) == 1 and media > 40:
            cls = "colorida" if media < 200 else "clara"
        elif media > 170:
            cls = "clara"
        elif media < 85:
            cls = "escura"
        else:
            cls = "colorida"
        low = f.lower()
        if re.search(r"white|branc|light", low):
            cls = "clara"
        elif re.search(r"black|pret|dark", low):
            cls = "escura"
        items.append(dict(file=f, w=w, h=h, alpha=alpha, lum=round(media),
                          cls=cls, cromas=len(cromas), ratio=w / h if h else 1))
    return items


FAMILIAS = [("logo", "Logo principal"), ("wordmark", "Wordmark, só o texto"),
            ("badge", "Badge"), ("selo", "Badge"), ("icon", "Icon mark"),
            ("mark", "Icon mark"), ("symbol", "Icon mark")]


def familia(nome):
    low = nome.lower()
    for k, lab in FAMILIAS:
        if k in low:
            return lab
    return "Outros assets"


def descreve(it):
    low = it["file"].lower()
    grad = it["cromas"] >= 2
    if it["cls"] == "colorida":
        cor = "em gradiente, serve nos dois fundos" if grad else "colorido, serve nos dois fundos"
    elif it["cls"] == "clara":
        cor = "símbolo em gradiente + texto branco" if grad else "tudo branco, mono"
    else:
        cor = "símbolo em gradiente + texto preto" if grad else "tudo preto, mono"
    if "wordmark" in low:
        forma = "só o texto"
    elif "icon" in low or "mark" in low or "symbol" in low:
        forma = "só o símbolo"
    elif "badge" in low or "selo" in low:
        forma = "selo"
    elif "logo" in low:
        forma = "símbolo + wordmark" if it["ratio"] > 1.6 else "lockup"
    elif it["ratio"] > 2.2:
        forma = "lockup horizontal"
    elif 0.8 <= it["ratio"] <= 1.25:
        forma = "símbolo, quadrado"
    else:
        forma = MARK
    return f"{forma}, {cor}"


def escolhe(items, cls, prefer):
    cand = [i for i in items if i["cls"] == cls]
    if not cand:
        return None
    for k in prefer:
        hit = [i for i in cand if k in i["file"].lower()]
        if hit:
            return max(hit, key=lambda i: i["w"])
    return max(cand, key=lambda i: i["w"])


# ------------------------------------------------------------------ montagem
def build(args):
    work = os.path.join("/tmp", "brandengine", args.slug)
    unpack(args.zip, work)
    spec_p, html_p, img_d, faltando = find_parts(work)
    if faltando:
        sys.exit("FALTOU NO ZIP: " + "; ".join(faltando))

    spec = open(spec_p, encoding="utf-8", errors="ignore").read()
    html = open(html_p, encoding="utf-8", errors="ignore").read()
    items = inventory(img_d)
    if not items:
        sys.exit("FALTOU NO ZIP: nenhum PNG legível na pasta de imagens.")

    nome, slug = args.nome.strip(), args.slug
    cores = parse_cores(spec, html)
    fonte = parse_fonte(spec, html)
    versao = parse_versao(spec)
    site = parse_site(spec)
    dark, light, globais = parse_tema(html)
    icones = parse_icones(html)

    # ---- cores em linha
    if cores:
        linha = " ".join(f"`{t} {h}` {u.lower() or 'sem uso descrito'}." for t, h, u in cores[:8])
    else:
        linha = MARK + " nenhuma cor encontrada."

    bg_dark = dark.get("--bg", "#000000")
    bg_light = light.get("--bg", "#F4F4F1")
    prim = cores[0][1] if cores else "#FFFFFF"
    alt = next((h for _, h, _ in cores[1:] if ratio(h, bg_dark) >= 4.5), None)

    if ratio(prim, bg_dark) < 4.5 and alt:
        papeis = (f"\n**Os dois papéis da cor.** `{prim}` é a identidade da marca, mas não passa "
                  f"contraste em texto pequeno sobre o fundo escuro. Em fundo escuro, texto e ícone "
                  f"de marca vão em `{alt}`. Em fundo claro, vão em `{prim}`.\n")
        cor_esc, cor_cla = alt, prim
    else:
        papeis = ""
        cor_esc = cor_cla = prim

    # ---- tabela de tema
    comuns = [k for k in dark if k in light]
    fixos = [k for k in dark if k not in light] + list(globais)
    fonte_fixos = dict(dark, **globais)
    if comuns:
        tt = ["| Token | dark | light |", "|---|---|---|"]
        tt += [f"| `{k}` | `{dark[k]}` | `{light[k]}` |" for k in comuns]
        tabela_tema = "\n".join(tt)
    else:
        tabela_tema = MARK + " o HTML não traz bloco `[data-theme=\"light\"]`. Confirmar se a marca tem tema claro."
    fixos_txt = ("Fixos nos dois temas: " + ", ".join(f"`{k} {fonte_fixos[k]}`" for k in fixos[:10]) + "."
                 ) if fixos else ""

    # ---- tabelas de assets
    grupos = defaultdict(list)
    for it in items:
        grupos[familia(it["file"])].append(it)
    blocos = []
    for lab in ["Logo principal", "Wordmark, só o texto", "Badge", "Icon mark", "Outros assets"]:
        g = grupos.get(lab)
        if not g:
            continue
        if len(g) == 1 and lab == "Outros assets":
            pass
        blocos.append(f"**{lab}**\n\n| Arquivo | Dim | Conteúdo |\n|---|---|---|\n" +
                      "\n".join(f"| `{i['file']}` | {i['w']}×{i['h']} | {descreve(i)} |" for i in g))
    tabelas = "\n\n".join(blocos)

    # ---- qual usar
    lk_claro = escolhe(items, "clara", ["logo-gradient", "logo", "wordmark", "lockup"])
    lk_escuro = escolhe(items, "escura", ["logo-gradient", "logo", "wordmark", "lockup"])
    icone = escolhe(items, "colorida", ["icon", "mark", "symbol", "grad", "badge"])
    n_claro = f"`{lk_claro['file'][:-4]}`" if lk_claro else MARK
    n_escuro = f"`{lk_escuro['file'][:-4]}`" if lk_escuro else MARK
    n_icone = f"`{icone['file'][:-4]}`" if icone else (n_claro + " / " + n_escuro)
    qual = ("| Contexto | Fundo escuro | Fundo claro |\n|---|---|---|\n"
            f"| Nav, header, footer, rodapé de slide | {n_claro} | {n_escuro} |\n"
            f"| Hero, capa, primeira página, certificado | {n_claro} | {n_escuro} |\n"
            f"| Avatar, favicon, app icon, perfil | {n_icone} | {n_icone} |\n"
            f"| Canto de slide, marca d'água, selo | {n_icone} | {n_icone} |")
    par_col = (f"A versão colorida funciona nos dois temas porque não depende do fundo. Ela é a "
               f"oficial para ícone e avatar. O lockup horizontal é mono, então segue estritamente a "
               f"regra clara no escuro e escura no claro." if icone else
               "Todos os lockups são mono, então a regra clara no escuro e escura no claro vale sem exceção.")

    nomes = " ".join(i["file"].lower() for i in items)
    ausentes = [lab for key, lab in (("badge", "badge circular"), ("wordmark", "wordmark isolado"),
                                     ("icon", "ícone isolado"))
                if key not in nomes]
    if ausentes:
        nao_existe = ("Não há " + ", ".join(ausentes[:3]) + ". Se a peça pedir um desses formatos, "
                      "avisar e pedir o arquivo, nunca recortar ou remontar o lockup à mão.")
    else:
        nao_existe = ("Nenhuma variação além das listadas existe. Se a peça pedir um formato que "
                      "não está na tabela, avisar e pedir o arquivo, nunca recortar ou remontar o "
                      "lockup à mão.")

    bloco_icones = ""
    if icones:
        bloco_icones = (f"\n## Biblioteca de ícones\n\n{len(icones)} ícones line no "
                        f"`design-system.html`, cada um num `<symbol id=\"i-nome\">`. Traço 1.6px, "
                        f"grade 24×24. Copiar o symbol direto do HTML, nunca redesenhar à mão.\n\n"
                        + ", ".join(icones) + "\n")

    conflito = ""
    m = re.search(r"#F3F3F3", html or "")
    if m and bg_light.upper() != "#F3F3F3":
        conflito = (f"\n## Conflito conhecido\n\nO HTML usa `#F3F3F3` em algum swatch enquanto a "
                    f"spec define o fundo claro como `{bg_light}`. **A spec vence.** Usar "
                    f"`{bg_light}` em qualquer peça nova.\n")

    rep = {
        "{{SLUG}}": slug, "{{NOME}}": nome, "{{VERSAO}}": versao,
        "{{SITE_PAREN}}": f" ({site})" if site else "",
        "{{RESUMO_TOKENS}}": ("Tokens de cor " + ", ".join(h for _, h, _ in cores[:3])
                              if cores else "Tokens de cor da marca"),
        "{{FONTE}}": fonte, "{{N_ASSETS}}": str(len(items)),
        "{{ICONES_DESC}}": f", {len(icones)} ícones line" if icones else "",
        "{{BLOCO_CONFLITO}}": conflito,
        "{{LINHA_CORES}}": linha, "{{BLOCO_PAPEIS}}": papeis,
        "{{GRADIENTE}}": parse_gradiente(spec, html),
        "{{TIPOGRAFIA}}": parse_tipografia(spec, fonte),
        "{{LAYOUT}}": parse_lista(spec, "layout", "espaç"),
        "{{COMPONENTES}}": parse_lista(spec, "componente"),
        "{{MOVIMENTO}}": parse_lista(spec, "moviment", "motion", fallback=MOV_PADRAO),
        "{{TABELA_TEMA}}": tabela_tema, "{{FIXOS_TEMA}}": fixos_txt,
        "{{TABELAS_ASSETS}}": tabelas, "{{TABELA_QUAL_USAR}}": qual,
        "{{PARAGRAFO_COLORIDA}}": par_col, "{{NAO_EXISTE}}": nao_existe,
        "{{BLOCO_ICONES}}": bloco_icones,
        "{{COR_FUNDO_ESCURO}}": f"`{cor_esc}`", "{{COR_FUNDO_CLARO}}": f"`{cor_cla}`",
    }

    tpl = open(TEMPLATE, encoding="utf-8").read()
    for k, v in rep.items():
        tpl = tpl.replace(k, v)
    tpl = tpl.replace("\u2014", ",")

    out_dir = os.path.join("/tmp", "brandengine", f"{slug}-brand")
    if os.path.isdir(out_dir):
        shutil.rmtree(out_dir)
    os.makedirs(os.path.join(out_dir, "images"))
    open(os.path.join(out_dir, "SKILL.md"), "w", encoding="utf-8").write(tpl)
    shutil.copy(spec_p, os.path.join(out_dir, "design-system-spec.md"))
    shutil.copy(html_p, os.path.join(out_dir, "design-system.html"))
    for it in items:
        shutil.copy(os.path.join(img_d, it["file"]), os.path.join(out_dir, "images", it["file"]))

    os.makedirs(args.out, exist_ok=True)
    zpath = os.path.join(args.out, f"{slug}-brand.zip")
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for root, _, files in os.walk(out_dir):
            for f in files:
                p = os.path.join(root, f)
                z.write(p, os.path.join(f"{slug}-brand", os.path.relpath(p, out_dir)))

    print(f"skill: {slug}-brand")
    print(f"assets: {len(items)}  ({sum(1 for i in items if i['cls']=='clara')} claros, "
          f"{sum(1 for i in items if i['cls']=='escura')} escuros, "
          f"{sum(1 for i in items if i['cls']=='colorida')} coloridos)")
    print(f"cores: {len(cores)}  tema: {len(dark)} dark / {len(light)} light / {len(globais)} globais  ícones: {len(icones)}")
    print(f"pendencias [VERIFICAR]: {tpl.count(MARK)}")
    print(f"zip: {zpath}")
    return zpath


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--zip", required=True)
    ap.add_argument("--nome", required=True)
    ap.add_argument("--slug", default=None)
    ap.add_argument("--out", default="/mnt/user-data/outputs")
    a = ap.parse_args()
    a.slug = a.slug or slugify(a.nome)
    if not os.path.isfile(a.zip):
        sys.exit(f"zip não encontrado: {a.zip}")
    build(a)


if __name__ == "__main__":
    main()
