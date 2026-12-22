"""Confere apenas os formatos DXF e CSV da R01. Não modifica arquivos."""
import argparse
import csv
import math
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / "projeto" / "R01"


def exigir(condicao, mensagem):
    if not condicao:
        raise ValueError(mensagem)


def perfil(nome, quantidade, largura, altura):
    linhas = (BASE / nome).read_text(encoding="utf-8").splitlines()
    exigir(len(linhas) % 2 == 0, "DXF truncado")
    pares = [(int(k), v.strip()) for k, v in zip(linhas[::2], linhas[1::2])]
    unidade = pares.index((9, "$INSUNITS")) + 1
    exigir(pares[unidade] == (70, "4"), "O DXF deve usar mm")
    tipo = (0, "LWPOLYLINE")
    exigir(pares.count(tipo) == 1, "Esperado um único contorno")
    i = pares.index(tipo) + 1
    dados = pares[i:next(j for j in range(i, len(pares)) if pares[j][0] == 0)]
    exigir(int(dict(dados)[70]) & 1, "Contorno aberto")
    exigir(not any(k == 42 and float(v) for k, v in dados), "Arcos não previstos")
    x, y = [[float(v) for k, v in dados if k == chave] for chave in (10, 20)]
    exigir(len(x) == len(y) == quantidade == int(dict(dados)[90]), "Revisar vértices")
    for eixo, limite in [(x, largura), (y, altura)]:
        exigir(min(eixo) == 0 and abs(max(eixo) - limite) < 0.001, "Dimensão divergente")
    pontos = list(zip(x, y))
    return abs(sum(a*d - b*c for (a,b), (c,d) in zip(pontos, pontos[1:] + pontos[:1]))) / 2


def numero(valor):
    n = float(valor.replace(",", "."))
    if not math.isfinite(n) or n < 0:
        raise argparse.ArgumentTypeError("Informe um número finito não negativo.")
    return n


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ocupado", type=numero, help="Deslocamento interno total em litros")
    parser.add_argument("--meta", type=numero, default=40.0, help="Meta líquida em litros")
    args = parser.parse_args()
    if args.meta == 0 or (args.meta != 40 and args.ocupado is None):
        parser.error("Use uma meta positiva e informe --ocupado para simular outra meta.")
    with (BASE / "Cortes_MDF15.csv").open(encoding="utf-8-sig", newline="") as f:
        pecas = list(csv.DictReader(f, delimiter=";"))
    exigir(sorted(p["ID"] for p in pecas) == list("ABCDEFGHIJ"), "Revisar grupos de peças")
    for p in pecas:
        exigir(int(p["Quantidade"]) == (2 if p["ID"] in "AHJ" else 1), "Revisar quantidades")
        exigir(int(p["Espessura (mm)"]) == 15, "Espessura divergente")
    perfil("A_Lateral_2x.dxf", 10, 340, 1480)
    area = perfil("J_Divisoria_2x.dxf", 5, 308.441558, 470)
    exigir(abs(area - 95152.5974) < 0.001, "Área interna divergente")
    bruto = area * 442 / 1_000_000
    print(f"R01 | 13 peças | área de J {area:.4f} mm² | vão 442 mm | bruto {bruto:.3f} L")
    if args.ocupado is None:
        print(f"Para 40 L líquidos, o deslocamento teria de ser {bruto-40:.3f} L.")
        return
    vao = (args.meta + args.ocupado) * 1_000_000 / area
    livre = (970 - 30 - vao) / 2
    if livre <= 0:
        parser.error("O vão pretendido não deixa espaço para os compartimentos laterais.")
    print(f"Simulação | líquido no vão de 442 mm {bruto-args.ocupado:.3f} L")
    print(f"Meta {args.meta:g} L | vão necessário {vao:.1f} mm | cada lateral {livre:.1f} mm")
    print("Conferir as folgas dos componentes e a posição das divisórias antes de fabricar.")


if __name__ == "__main__":
    main()
