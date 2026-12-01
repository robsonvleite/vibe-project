#!/usr/bin/env python3
"""Validador de estrutura · AIL (formato 2.x).

Confere:
  - frontmatter do SKILL.md (name, version, description até 1.024 caracteres,
    sem prefixo de versão);
  - total de arquivos da skill dentro do limite de upload (200; alerta acima de 180);
  - nenhum travessão (U+2014 ou U+2013) em arquivos de texto da skill;
  - cada arquivo de cards (XX-00-a-XX-03.md) com 1 a 4 cards, marcador
    <!-- card ID --> e linha meta completa, IDs dentro do intervalo do nome
    do arquivo, ID único, corpo de até 4.500 caracteres por card;
  - cada card listado no INDICE.md da missão apontando para o arquivo certo;
  - cada pasta de missão com cards tem INDICE.md, e o CATALOGO.md aponta para ela;
  - todo ID citado no CATALOGO.md, nos INDICE.md e nos cards existe;
  - cada arquivo citado num INDICE.md existe;
  - cada calculadora citada nos cards (scripts/calc.py MISSAO) existe;
  - cada autor de card aparece no FONTES.md;
  - nenhuma pasta fonte/ ou trabalho/ dentro da skill.

Uso: valida_skill.py CAMINHO_DA_SKILL
Parte do Vibe Project, by @robsonvleite. Licença MIT.
"""
import re
import sys
from pathlib import Path

CAMPOS_CARD = ["id", "nome", "termo_original", "missao", "origem", "card_versao"]
TRAVESSOES = (chr(0x2014), chr(0x2013))
LIMITE = 4500
LIMITE_ARQUIVOS = 200
ALERTA_ARQUIVOS = 180
CARDS_POR_ARQUIVO = 4
PADRAO_ARQ = re.compile(r"^([A-Z]{2})-(\d\d)-a-([A-Z]{2})-(\d\d)\.md$")
MARCADOR = re.compile(r"^<!-- card ([A-Z]{2}-\d\d) -->\s*$", re.M)


def frontmatter(texto):
    if not texto.startswith("---"):
        return {}
    partes = texto.split("---", 2)
    if len(partes) < 3:
        return {}
    dados = {}
    for linha in partes[1].splitlines():
        if ":" in linha and not linha.startswith(" "):
            k, v = linha.split(":", 1)
            dados[k.strip()] = v.strip().strip("'\"")
    return dados


def blocos(texto):
    """Devolve [(id_do_marcador, meta_dict, corpo)] de um arquivo de cards."""
    achados = list(MARCADOR.finditer(texto))
    saida = []
    for i, m in enumerate(achados):
        fim = achados[i + 1].start() if i + 1 < len(achados) else len(texto)
        trecho = texto[m.end():fim].strip("\n")
        linhas = trecho.split("\n", 1)
        meta = {}
        if linhas and linhas[0].startswith("meta:"):
            for par in linhas[0][5:].split(" | "):
                if "=" in par:
                    k, v = par.split("=", 1)
                    meta[k.strip()] = v.strip()
            corpo = linhas[1] if len(linhas) > 1 else ""
        else:
            corpo = trecho
        saida.append((m.group(1), meta, corpo))
    return saida


def main(argv):
    raiz = Path(argv[1] if len(argv) > 1 else ".").resolve()
    erros = []
    avisos = []

    skill = raiz / "SKILL.md"
    if not skill.exists():
        sys.exit(f"SKILL.md não encontrado em {raiz}")
    fm = frontmatter(skill.read_text(encoding="utf-8"))
    versao = fm.get("version", "")
    desc = fm.get("description", "").replace('\\"', '"')
    if fm.get("name") != "vp-ail":
        erros.append("SKILL.md: name precisa ser vp-ail")
    if not re.fullmatch(r"\d+\.\d+\.\d+", versao):
        erros.append(f"SKILL.md: version inválida ({versao!r})")
    if len(desc) > 1024:
        erros.append(f"SKILL.md: description com {len(desc)} caracteres (limite 1.024)")
    if re.match(r"\[\d+\.\d+\.\d+\]", desc):
        erros.append("SKILL.md: description não leva prefixo de versão")

    arquivos = [a for a in raiz.rglob("*") if a.is_file() and "__pycache__" not in a.parts]
    if len(arquivos) > LIMITE_ARQUIVOS:
        erros.append(f"{len(arquivos)} arquivos na skill (limite de upload {LIMITE_ARQUIVOS})")
    elif len(arquivos) > ALERTA_ARQUIVOS:
        avisos.append(f"{len(arquivos)} arquivos: perto do limite de {LIMITE_ARQUIVOS}")

    for arq in raiz.rglob("*"):
        if arq.is_dir() and arq.name in ("fonte", "trabalho"):
            erros.append(f"pasta proibida dentro da skill: {arq.relative_to(raiz)}")
        if arq.is_file() and arq.suffix in (".md", ".py", ".txt"):
            for n, linha in enumerate(arq.read_text(encoding="utf-8").splitlines(), 1):
                if any(t in linha for t in TRAVESSOES):
                    erros.append(f"travessão em {arq.relative_to(raiz)}:{n}")

    catalogo = (raiz / "CATALOGO.md").read_text(encoding="utf-8")
    fontes = (raiz / "FONTES.md").read_text(encoding="utf-8")
    calc = raiz / "scripts" / "calc.py"
    calculadoras = set(re.findall(r"^MODULOS\['([a-z_]+)'\]", calc.read_text(encoding="utf-8"), re.M)) if calc.exists() else set()

    ids = {}
    for pasta in sorted(p for p in (raiz / "missoes").iterdir() if p.is_dir()):
        arqs = sorted(p for p in pasta.glob("*.md") if p.name != "INDICE.md")
        if not arqs:
            continue
        rel_pasta = pasta.relative_to(raiz)
        indice_arq = pasta / "INDICE.md"
        if not indice_arq.exists():
            erros.append(f"{rel_pasta}: falta INDICE.md")
            indice = ""
        else:
            indice = indice_arq.read_text(encoding="utf-8")
            for nome in set(re.findall(r"\|\s*([A-Z]{2}-\d\d-a-[A-Z]{2}-\d\d\.md)\s*\|", indice)):
                if not (pasta / nome).exists():
                    erros.append(f"{rel_pasta}/INDICE.md cita arquivo inexistente: {nome}")
        if f"{rel_pasta}/INDICE.md" not in catalogo:
            erros.append(f"CATALOGO.md não aponta para {rel_pasta}/INDICE.md")
        for arq in arqs:
            rel = arq.relative_to(raiz)
            m = PADRAO_ARQ.match(arq.name)
            if not m:
                erros.append(f"{rel}: nome fora do padrão XX-00-a-XX-03.md")
                continue
            ini, fim = int(m.group(2)), int(m.group(4))
            cards = blocos(arq.read_text(encoding="utf-8"))
            if not 1 <= len(cards) <= CARDS_POR_ARQUIVO:
                erros.append(f"{rel}: {len(cards)} cards (de 1 a {CARDS_POR_ARQUIVO})")
            for marcador, meta, corpo in cards:
                faltando = [c for c in CAMPOS_CARD if not meta.get(c)]
                if faltando:
                    erros.append(f"{rel} {marcador}: meta sem {', '.join(faltando)}")
                    continue
                cid = meta["id"]
                if cid != marcador:
                    erros.append(f"{rel}: marcador {marcador} com meta id {cid}")
                if cid[:2] != m.group(1) or not ini <= int(cid[3:]) <= fim:
                    erros.append(f"{rel}: {cid} fora do intervalo do arquivo")
                if cid in ids:
                    erros.append(f"{rel}: ID {cid} repetido (também em {ids[cid]})")
                ids[cid] = rel
                if len(corpo) > LIMITE:
                    erros.append(f"{rel} {cid}: corpo com {len(corpo)} caracteres (limite {LIMITE})")
                if not re.search(rf"\|\s*{cid}\s*\|.*\|\s*{re.escape(arq.name)}\s*\|", indice):
                    erros.append(f"{rel}: {cid} ausente do INDICE.md ou apontando para outro arquivo")
                for missao in re.findall(r"scripts/calc\.py ([a-z_]+)", corpo):
                    if missao not in calculadoras:
                        erros.append(f"{rel} {cid}: cita calculadora inexistente {missao}")
                for origem in meta["origem"].split(";"):
                    autor = origem.split(",")[0].strip()
                    if autor and autor not in fontes:
                        erros.append(f"{rel} {cid}: autor '{autor}' não está no FONTES.md")

    citaveis = [raiz / "CATALOGO.md"] + sorted((raiz / "missoes").rglob("*.md"))
    for arq in citaveis:
        texto = arq.read_text(encoding="utf-8")
        texto = re.sub(r"[A-Z]{2}-\d\d-a-[A-Z]{2}-\d\d\.md", "", texto)
        for cid in sorted(set(re.findall(r"\b([A-Z]{2}-\d\d)\b", texto))):
            if cid not in ids and cid != "XX-00":
                erros.append(f"{arq.relative_to(raiz)} cita {cid}, que não existe")

    if erros:
        print("REPROVADO")
        for e in erros:
            print(f"  {e}")
        sys.exit(1)
    for a in avisos:
        print(f"aviso  {a}")
    print(f"ok  vp-ail {versao}: {len(ids)} cards em {len(arquivos)} arquivos, description com {len(desc)} caracteres")


if __name__ == "__main__":
    main(sys.argv)
