
import csv
import math
from collections import Counter

def entropia(texto):
    frecuencias = Counter(texto)
    n = len(texto)

    if n == 0:
        return 0.0

    return -sum(
        (f / n) * math.log2(f / n)
        for f in frecuencias.values()
    )

with open("iodine_dominios_nuevo.txt", encoding="utf-8") as archivo:
    dominios = archivo.read().splitlines()

with open("iodine_caracteristicas.csv", "w", newline="", encoding="utf-8") as archivo:
    writer = csv.writer(archivo)

    writer.writerow([
        "id",
        "dominio",
        "longitud",
        "entropia",
        "etiqueta"
    ])

    for i, dominio in enumerate(dominios, 1):
        writer.writerow([
            i,
            dominio,
            len(dominio),
            round(entropia(dominio), 4),
            "iodine_lab"
        ])

print("CSV generado:", len(dominios), "registros")
