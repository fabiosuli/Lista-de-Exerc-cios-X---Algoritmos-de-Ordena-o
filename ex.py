import time
import random
import statistics
import sys
import matplotlib.pyplot as plt
import numpy as np

sys.setrecursionlimit(200000)

# Algoritmo

def bubble_sort(arr):
    a = arr[:]
    n = len(a)
    trocas = 0
    for i in range(n):
        for j in range(0, n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                trocas += 1
    return a, trocas

def merge_sort(arr):
    movs = [0]
    def _merge(a):
        if len(a) <= 1:
            return a
        mid = len(a) // 2
        L = _merge(a[:mid])
        R = _merge(a[mid:])
        result = []
        i = j = 0
        while i < len(L) and j < len(R):
            if L[i] <= R[j]:
                result.append(L[i]); i += 1
            else:
                result.append(R[j]); j += 1
            movs[0] += 1
        while i < len(L):
            result.append(L[i]); i += 1; movs[0] += 1
        while j < len(R):
            result.append(R[j]); j += 1; movs[0] += 1
        return result
    return _merge(arr[:]), movs[0]

def quick_sort(arr):
    trocas = [0]
    def _quick(a, lo, hi):
        if lo < hi:
            p = partition(a, lo, hi)
            _quick(a, lo, p - 1)
            _quick(a, p + 1, hi)
    def partition(a, lo, hi):
        mid = (lo + hi) // 2
        if a[lo] > a[mid]:
            a[lo], a[mid] = a[mid], a[lo]; trocas[0] += 1
        if a[lo] > a[hi]:
            a[lo], a[hi] = a[hi], a[lo]; trocas[0] += 1
        if a[mid] > a[hi]:
            a[mid], a[hi] = a[hi], a[mid]; trocas[0] += 1
        pivot = a[mid]
        a[mid], a[hi - 1] = a[hi - 1], a[mid]; trocas[0] += 1
        i = lo
        for j in range(lo, hi):
            if a[j] <= pivot:
                a[i], a[j] = a[j], a[i]; trocas[0] += 1
                i += 1
        a[i], a[hi] = a[hi], a[i]; trocas[0] += 1
        return i
    a = arr[:]
    _quick(a, 0, len(a) - 1)
    return a, trocas[0]

# Benchmark

random.seed(42)
tamanhos = [1000, 10000, 100000]
vetores = {n: [random.randint(1, 1000000) for _ in range(n)] for n in tamanhos}

algoritmos = {
    'Bubble Sort': bubble_sort,
    'Merge Sort': merge_sort,
    'Quick Sort': quick_sort,
}

resultados = {}

for nome, func in algoritmos.items():
    resultados[nome] = {}
    for n in tamanhos:
        if nome == 'Bubble Sort' and n == 100000:
            print(f"{nome} n={n}: N/C (estimado >5min)")
            resultados[nome][n] = None
            continue
        vetor = vetores[n]
        tempos = []
        trocas = 0
        for _ in range(3):
            t0 = time.perf_counter()
            _, trocas = func(vetor)
            tempos.append(round(time.perf_counter() - t0, 6))
        media = round(statistics.mean(tempos), 6)
        desvio = round(statistics.stdev(tempos), 6)
        resultados[nome][n] = {'t1': tempos[0], 't2': tempos[1], 't3': tempos[2],
                                'media': media, 'desvio': desvio, 'trocas': trocas}
        print(f"{nome} n={n}: tempos={tempos} media={media}s desvio={desvio} trocas={trocas:,}")


# Graficos

cores = {'Bubble Sort': '#D85A30', 'Merge Sort': '#1D9E75', 'Quick Sort': '#7F77DD'}
marcadores = {'Bubble Sort': 'o', 'Merge Sort': 's', 'Quick Sort': 'D'}

fig, axes = plt.subplots(1, 3, figsize=(16, 5))
fig.suptitle('Comparação de Algoritmos de Ordenação', fontsize=13, fontweight='bold')

# Grafico 1: tempo linear
ax = axes[0]
for nome in algoritmos:
    xs = [n for n in tamanhos if resultados[nome][n] is not None]
    ys = [resultados[nome][n]['media'] for n in tamanhos if resultados[nome][n] is not None]
    ax.plot(xs, ys, marker=marcadores[nome], color=cores[nome], label=nome, linewidth=2, markersize=7)
ax.set_title('Tempo médio (linear)')
ax.set_xlabel('Tamanho do vetor (n)')
ax.set_ylabel('Tempo (s)')
ax.legend()
ax.grid(True, alpha=0.3)

# Grafico 2: escala log-log
ax = axes[1]
for nome in algoritmos:
    xs = [n for n in tamanhos if resultados[nome][n] is not None]
    ys = [resultados[nome][n]['media'] for n in tamanhos if resultados[nome][n] is not None]
    ax.plot(xs, ys, marker=marcadores[nome], color=cores[nome], label=nome, linewidth=2, markersize=7)
ax.set_title('Tempo médio (log-log)')
ax.set_xlabel('Tamanho do vetor (n)')
ax.set_ylabel('Tempo (s)')
ax.set_xscale('log')
ax.set_yscale('log')
ax.legend()
ax.grid(True, alpha=0.3, which='both')

# Grafico 3: trocas barras agrupadas
ax = axes[2]
sizes_validos = [1000, 10000]
x = np.arange(len(sizes_validos))
w = 0.25
for idx, nome in enumerate(algoritmos):
    vals = [resultados[nome][n]['trocas'] for n in sizes_validos if resultados[nome][n] is not None]
    ax.bar(x + (idx - 1) * w, vals, w, label=nome, color=cores[nome], alpha=0.85)
ax.set_title('Trocas/movimentações\n(n=1.000 e n=10.000)')
ax.set_xlabel('Tamanho')
ax.set_ylabel('Quantidade')
ax.set_xticks(x)
ax.set_xticklabels(['1.000', '10.000'])
ax.legend()
ax.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.show()