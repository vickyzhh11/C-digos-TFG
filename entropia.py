import math
from collections import Counter

def entropia(texto):
    if not texto:
        return 0.0

    frecuencias = Counter(texto)
    longitud = len(texto)

    return -sum(
        (n / longitud) * math.log2(n / longitud)
        for n in frecuencias.values()
    )

with open("iodine_dominios_nuevo.txt", encoding="utf-8") as archivo:
    dominios = [linea.strip() for linea in archivo if linea.strip()]

valores = [entropia(dominio) for dominio in dominios]

print("Dominios analizados:", len(dominios))
print("Entropía media:", round(sum(valores) / len(valores), 4))
print("Entropía mínima:", round(min(valores), 4))
print("Entropía máxima:", round(max(valores), 4))