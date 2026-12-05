#!/usr/bin/env python3
"""Bolso de Energia: custo mensal por aparelho + ranking de vilões."""
import argparse
import csv
from pathlib import Path

HERE = Path(__file__).parent


def main() -> int:
    ap = argparse.ArgumentParser(description="Bolso de Energia")
    ap.add_argument("csv", nargs="?", default=str(HERE / "exemplo.csv"))
    ap.add_argument("--tarifa", type=float, default=0.85, help="R$ por kWh")
    args = ap.parse_args()

    linhas = []
    with open(args.csv, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            kwh = float(row["watts"]) / 1000 * float(row["horas_por_dia"]) * float(row["dias_por_mes"])
            linhas.append((row["nome"].strip(), kwh, kwh * args.tarifa))

    linhas.sort(key=lambda x: -x[1])
    total_kwh = sum(x[1] for x in linhas)
    total_r = sum(x[2] for x in linhas)

    print(f"{'Aparelho':<28} {'kWh/mês':>10} {'R$/mês':>10}")
    for nome, kwh, r in linhas:
        selo = "  <-- VILÃO" if linhas.index((nome, kwh, r)) < 3 else ""
        print(f"{nome:<28} {kwh:>10.1f} {r:>10.2f}{selo}")
    economia = sum(x[2] for x in linhas[:3]) * 0.20
    print(f"\nTotal estimado: {total_kwh:.1f} kWh | R$ {total_r:.2f} (tarifa R$ {args.tarifa:.2f}/kWh)")
    print(f"Cortar 20% dos 3 vilões economiza ~R$ {economia:.2f}/mês")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
