"""Linha de comando: demo (gera dados e roda), robo (processa a pasta de entrada) e medir."""

from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path

from . import __version__
from .conciliar import conciliar, precisao
from .gerar import gerar
from .ofx import escrever_ofx
from .robo import escrever_csv, rodar_uma_vez, vigiar


def medir(n: int = 60, seed: int = 7) -> dict:
    pedidos, extrato, gabarito = gerar(n, seed)
    return precisao(conciliar(pedidos, extrato), gabarito)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="rpa-conciliacao")
    ap.add_argument("--version", action="version", version=f"rpa-conciliacao {__version__}")
    sub = ap.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("demo", help="gera um lote fictício na pasta de entrada")
    d.add_argument("--entrada", default="entrada")
    d.add_argument("--n", type=int, default=60)
    d.add_argument("--formato", choices=("csv", "ofx"), default="csv", help="formato do extrato gerado")
    r = sub.add_parser("robo", help="processa os pares da pasta de entrada")
    r.add_argument("--entrada", default="entrada")
    r.add_argument("--saida", default="saida")
    r.add_argument("--vigiar", type=float, metavar="SEGUNDOS", help="fica rodando e confere a pasta a cada N segundos")
    r.add_argument("--ciclos", type=int, help="com --vigiar: para depois de N conferências (padrão: até Ctrl+C)")
    sub.add_parser("medir", help="precisão e cobertura no lote sintético com gabarito")
    a = ap.parse_args(argv)
    if a.cmd == "robo" and a.vigiar is not None and not (0 < a.vigiar < math.inf):
        print("Erro: --vigiar precisa ser um número maior que 0 segundos (nan e inf não valem).", file=sys.stderr)
        return 2
    if a.cmd == "robo" and a.ciclos is not None and (a.vigiar is None or a.ciclos < 1):
        print("Erro: --ciclos precisa ser 1 ou mais e só vale junto com --vigiar.", file=sys.stderr)
        return 2
    for opcao, valor in (("--entrada", getattr(a, "entrada", None)), ("--saida", getattr(a, "saida", None))):
        if valor is not None and Path(valor).is_file():
            print(f"Erro: {opcao} precisa ser uma pasta, mas {valor} é um arquivo.", file=sys.stderr)
            return 2
        if valor is not None and any(p.is_file() for p in Path(valor).parents):
            print(f"Erro: {opcao} passa por um arquivo ({valor}); informe um caminho dentro de uma pasta.",
                  file=sys.stderr)
            return 2
    if a.cmd == "demo" and a.n < 1:
        print("Erro: --n precisa ser 1 ou mais.", file=sys.stderr)
        return 2

    if a.cmd == "demo":
        pedidos, extrato, _ = gerar(a.n)
        pasta = Path(a.entrada)
        escrever_csv(pasta / "outubro.pedidos.csv", pedidos, ("id", "cliente", "valor", "data"))
        if a.formato == "ofx":
            escrever_ofx(pasta / "outubro.extrato.ofx", extrato)
        else:
            escrever_csv(pasta / "outubro.extrato.csv", extrato, ("id", "data", "descricao", "valor"))
        print(f"Lote fictício gravado em {pasta}/ ({len(pedidos)} pedidos, {len(extrato)} lançamentos).")
    elif a.cmd == "robo":
        if a.vigiar:
            n = vigiar(Path(a.entrada), Path(a.saida), a.vigiar, a.ciclos)
            print(f"Vigia encerrado: {n} lote(s) processado(s).")
            return 0
        if not Path(a.entrada).is_dir():
            print(f"Erro: pasta de entrada não encontrada: {a.entrada} (crie com `rpa-conciliacao demo`).",
                  file=sys.stderr)
            return 2
        res = rodar_uma_vez(Path(a.entrada), Path(a.saida))
        for x in res:
            print(f"{x['lote']}: {x['conciliado']} conciliados, {x['revisar']} a revisar, {x['sem_pedido']} sem pedido")
        if not res:
            print(f"Nada processado (veja {Path(a.saida) / 'robo.jsonl'}).")
    else:
        m = medir()
        print(f"precisão {m['precisao']:.1%} | cobertura {m['cobertura']:.1%} | conciliados {m['conciliados']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
