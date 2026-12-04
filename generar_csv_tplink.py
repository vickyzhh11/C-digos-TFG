import csv
import math
from collections import Counter

def entropia(texto):
    frecuencias = Counter(texto)
    n = len(texto)
    return -sum((f/n) * math.log2(f/n) for f in frecuencias.values())

with open("tplink_dominios.txt", encoding="utf-8") as f:
    dominios = f.read().splitlines()

with open("tplink_caracteristicas.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["id", "dominio", "longitud", "entropia", "etiqueta"])

    for i, dominio in enumerate(dominios, 1):
        writer.writerow([
            i,
            dominio,
            len(dominio),
            round(entropia(dominio), 4),
            "unsw_tplink"
        ])