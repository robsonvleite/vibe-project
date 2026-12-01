#!/usr/bin/env python3
"""Relatório de custo de tokens do Claude Code, em português.

Roda o ccusage (npx) três vezes, por dia, por sessão e por mês, e imprime um
resumo curto. O custo é o preço de API dos tokens: para quem usa assinatura,
é quanto sairia se fosse pago por token, não o que foi cobrado.

Uso: report.py [--dias N] [--sessoes N] [--meses N]
"""
import argparse
import datetime as dt
import glob
import json
import os
import subprocess
import sys

PROJECTS = os.path.expanduser('~/.claude/projects')


def ccusage(*args):
    # Sem --offline de propósito: a tabela embutida não conhece modelos novos,
    # que sairiam com custo zero ou errado. Online, ele busca o preço atual.
    cmd = ['npx', '-y', 'ccusage@latest', *args, '--json']
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
    if r.returncode != 0:
        sys.exit(f'ERRO ao rodar ccusage: {r.stderr.strip()[:400]}')
    return json.loads(r.stdout)


def usd(v):
    return f'US$ {v:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')


def tok(n):
    for lim, suf in ((1e9, ' bi'), (1e6, ' mi'), (1e3, ' mil')):
        if n >= lim:
            return f'{n / lim:.1f}'.replace('.', ',') + suf
    return str(int(n))


def sessao_atual():
    """ID e projeto da conversa em curso: o transcript mais recente do diretório atual."""
    pasta = os.path.join(PROJECTS, os.getcwd().replace('/', '-'))
    arquivos = glob.glob(os.path.join(pasta, '*.jsonl')) or glob.glob(os.path.join(PROJECTS, '*', '*.jsonl'))
    if not arquivos:
        return None
    return os.path.splitext(os.path.basename(max(arquivos, key=os.path.getmtime)))[0]


def projeto_da_sessao(sid):
    achados = glob.glob(os.path.join(PROJECTS, '*', f'{sid}.jsonl'))
    if not achados:
        return '?'
    nome = os.path.basename(os.path.dirname(achados[0]))
    home = os.path.expanduser('~').replace('/', '-')
    nome = nome.replace(home, '').lstrip('-')
    return nome.replace('Localhost-', '') or '~'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--days', '--dias', dest='dias', type=int, default=7)
    ap.add_argument('--sessions', '--sessoes', dest='sessoes', type=int, default=5)
    ap.add_argument('--months', '--meses', dest='meses', type=int, default=3)
    a = ap.parse_args()

    hoje = dt.date.today()
    ini_mes = hoje.replace(day=1)
    ini_dias = hoje - dt.timedelta(days=a.dias - 1)
    ini_meses = (ini_mes - dt.timedelta(days=31 * (a.meses - 1))).replace(day=1)
    f = lambda d: d.strftime('%Y%m%d')

    # Dia e mês vêm também quebrados por agente (Claude, Codex); vale a linha "all".
    so_total = lambda xs: [x for x in xs if x.get('agent', 'all') == 'all'] or xs
    daily = so_total(ccusage('daily', '--since', f(ini_dias))['daily'])
    monthly = so_total(ccusage('monthly', '--since', f(ini_meses))['monthly'])
    sessions = ccusage('session', '--since', f(ini_mes))['session']

    atual = sessao_atual()
    s_atual = next((s for s in sessions if s.get('period') == atual), None)
    dia_hoje = next((d for d in daily if d.get('period') == hoje.isoformat()), None)
    mes_atual = next((m for m in monthly if m.get('period') == hoje.strftime('%Y-%m')), None)

    out = ['CUSTO DE TOKENS (preço de API; na assinatura, é o que sairia se fosse pago por token)', '']
    out.append('RESUMO')
    out.append(f'  Esta sessão   {usd(s_atual["totalCost"]) if s_atual else "sem dados ainda":>14}'
               + (f'   {tok(s_atual["totalTokens"])} tokens' if s_atual else ''))
    out.append(f'  Hoje          {usd(dia_hoje["totalCost"]) if dia_hoje else usd(0):>14}')
    out.append(f'  Este mês      {usd(mes_atual["totalCost"]) if mes_atual else usd(0):>14}')

    out += ['', f'POR DIA (últimos {a.dias})']
    for d in sorted(daily, key=lambda x: x['period'], reverse=True):
        data = dt.date.fromisoformat(d['period']).strftime('%d/%m')
        out.append(f'  {data}   {usd(d["totalCost"]):>14}   {tok(d["totalTokens"])} tokens')

    out += ['', f'POR SESSÃO (as {a.sessoes} mais caras entre as ativas no mês; custo total de cada uma)']
    top = sorted(sessions, key=lambda s: s.get('totalCost', 0), reverse=True)[:a.sessoes]
    if s_atual and s_atual not in top:
        top.append(s_atual)
    for s in top:
        quando = s.get('metadata', {}).get('lastActivity', '')[:10]
        quando = dt.date.fromisoformat(quando).strftime('%d/%m') if quando else '--/--'
        marca = '  ← esta' if s is s_atual else ''
        out.append(f'  {usd(s["totalCost"]):>14}   {quando}   {projeto_da_sessao(s["period"])[:34]:<34} {s["period"][:8]}{marca}')

    out += ['', f'POR MÊS (últimos {a.meses})']
    for m in sorted(monthly, key=lambda x: x['period'], reverse=True):
        ano, mes = m['period'].split('-')
        out.append(f'  {mes}/{ano}   {usd(m["totalCost"]):>14}   {tok(m["totalTokens"])} tokens')

    print('\n'.join(out))


if __name__ == '__main__':
    main()
