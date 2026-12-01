#!/usr/bin/env python3
"""Portão de direitos · AIL.

Compara cada card com o texto da fonte e reprova:
  1. qualquer sequência de 8 ou mais palavras iguais à fonte (cópia literal);
  2. card com corpo acima de 4.500 caracteres (card não pode substituir o livro).

Uso:
  checa_direitos.py FONTE.txt CAMINHO [CAMINHO ...]
  CAMINHO pode ser um card .md ou uma pasta (lida recursivamente).

Limite do script: pega cópia literal, não pega tradução. Card em português
contra livro em inglês quase sempre passa, mesmo traduzido. A releitura manual
lado a lado continua obrigatória (veja update/UPDATE.md, passo 7).

Sai com código 1 se algum card reprovar.
Parte do Vibe Project, by @robsonvleite. Licença MIT.
"""
import re
import sys
import unicodedata
from pathlib import Path

N = 8
LIMITE = 4500


def normaliza(texto):
    texto = unicodedata.normalize("NFKD", texto.lower())
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    return re.findall(r"[a-z0-9]+", texto)


def ngrams(palavras, n=N):
    return {" ".join(palavras[i:i + n]) for i in range(len(palavras) - n + 1)}


MARCADOR = re.compile(r"^<!-- card ([A-Z]{2}-\d\d) -->\s*$", re.M)
PADRAO_ARQ = re.compile(r"^[A-Z]{2}-\d\d-a-[A-Z]{2}-\d\d\.md$")


def cards_do_arquivo(md):
    """Divide um arquivo de cards em [(ID, corpo)]. Sem marcador, o arquivo todo é um card."""
    achados = list(MARCADOR.finditer(md))
    if not achados:
        return [("?", md)]
    saida = []
    for i, m in enumerate(achados):
        fim = achados[i + 1].start() if i + 1 < len(achados) else len(md)
        trecho = md[m.end():fim].strip("\n").split("\n", 1)
        corpo = trecho[1] if len(trecho) > 1 and trecho[0].startswith("meta:") else "\n".join(trecho)
        saida.append((m.group(1), corpo))
    return saida


def arquivos(caminhos):
    """Só arquivos de cards (XX-00-a-XX-03.md). INDICE.md e outros ficam de fora."""
    for c in caminhos:
        p = Path(c)
        if p.is_dir():
            yield from sorted(q for q in p.rglob("*.md") if PADRAO_ARQ.match(q.name))
        elif p.suffix == ".md":
            yield p


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        sys.exit(1)
    fonte = Path(argv[1]).read_text(encoding="utf-8", errors="ignore")
    grams_fonte = ngrams(normaliza(fonte))
    reprovados = 0
    total = 0
    for arq in arquivos(argv[2:]):
      for cid, texto in cards_do_arquivo(arq.read_text(encoding="utf-8")):
        total += 1
        problemas = []
        if len(texto) > LIMITE:
            problemas.append(f"corpo com {len(texto)} caracteres (limite {LIMITE})")
        iguais = sorted(ngrams(normaliza(texto)) & grams_fonte)
        if iguais:
            problemas.append(f"{len(iguais)} sequência(s) de {N}+ palavras iguais à fonte, ex.: \"{iguais[0]}\"")
        if problemas:
            reprovados += 1
            print(f"REPROVADO  {arq} {cid}")
            for pr in problemas:
                print(f"           {pr}")
        else:
            print(f"ok         {arq} {cid}  ({len(texto)} caracteres)")
    print(f"\n{total} card(s) verificados, {reprovados} reprovado(s).")
    if total == 0:
        print("Nenhum card encontrado.")
        sys.exit(1)
    sys.exit(1 if reprovados else 0)


if __name__ == "__main__":
    main(sys.argv)
