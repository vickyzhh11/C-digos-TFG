"""Comparacion exploratoria de longitud y entropia de consultas DNS.

Ejecutar desde la carpeta que contiene iodine_caracteristicas.csv y UNSW/.
Dependencias: matplotlib, numpy.
"""
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ARCHIVOS = {
    'Iodine': Path('iodine_caracteristicas.csv'),
    'TP-Link': Path('UNSW/tplink_caracteristicas.csv'),
}
SALIDA = Path('resultados_comparacion')
SALIDA.mkdir(exist_ok=True)

datos = {}
for nombre, ruta in ARCHIVOS.items():
    with ruta.open(newline='', encoding='utf-8') as f:
        filas = list(csv.DictReader(f))
    if not filas:
        raise ValueError(f'Archivo sin registros: {ruta}')
    datos[nombre] = {
        'longitudes': np.array([int(f['longitud']) for f in filas]),
        'entropias': np.array([float(f['entropia']) for f in filas]),
    }
    print(f'{nombre}: {len(filas)} consultas')

def histograma(clave, titulo, etiqueta_x, nombre_archivo):
    todos = np.concatenate([v[clave] for v in datos.values()])
    # Intervalos comunes para ambos conjuntos; longitud discreta, entropia continua.
    if clave == 'longitudes':
        bins = np.arange(todos.min() - 0.5, todos.max() + 10.5, 10)
    else:
        bins = np.linspace(todos.min(), todos.max(), 26)
    fig, ax = plt.subplots(figsize=(10, 6))
    for nombre, valores in datos.items():
        ax.hist(valores[clave], bins=bins, alpha=0.55, density=True,
                label=nombre, edgecolor='black', linewidth=0.4)
    ax.set(title=titulo, xlabel=etiqueta_x, ylabel='Densidad de probabilidad')
    ax.legend()
    ax.grid(axis='y', alpha=0.25)
    fig.tight_layout()
    destino = SALIDA / nombre_archivo
    fig.savefig(destino, dpi=300, bbox_inches='tight')
    plt.close(fig)
    print(f'Grafica guardada: {destino}')

histograma('longitudes', 'Distribucion de longitudes DNS',
           'Longitud del dominio (caracteres)', 'longitudes_dns.png')
histograma('entropias', 'Distribucion de entropia DNS',
           'Entropia de Shannon (bits/caracter)', 'entropia_dns.png')

print('\nRESUMEN ESTADISTICO')
for nombre, valores in datos.items():
    print(f'\n{nombre}')
    for clave, etiqueta in [('longitudes', 'Longitud'), ('entropias', 'Entropia')]:
        arr = valores[clave]
        print(f'{etiqueta}: media={np.mean(arr):.4f}, mediana={np.median(arr):.4f}')
print('\nAnalisis finalizado correctamente.')
