import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from aco_logic import ACO_TSP # Importa a lógica já criada

# 1. Parâmetros Fixos (Fonte: Slides 39-40)
POPULACOES = [3, 5, 10, 20, 40, 80]
EXECUCOES_POR_POP = 10
MAX_ITERACOES = 2000 # Limite de segurança
ALPHA = 1.0
BETA = 5.0
RHO = 0.5
Q = 100.0

dist_matrix = pd.read_csv('distancia_matrix.csv', header=None).values
resultados_finais = []

print(f"{'Formigas':<10} | {'Média Dist.':<12} | {'Desvio Padrão':<14} | {'Média Iter.'}")
print("-" * 55)

for m in POPULACOES:
    distancias_finais = []
    iteracoes_convergencia = []
    
    for execucao in range(EXECUCOES_POR_POP):
        aco = ACO_TSP(dist_matrix, num_ants=m, alpha=ALPHA, beta=BETA, rho=RHO, q=Q)
        
        melhor_dist_global = float('inf')
        contador_estabilidade = 0
        it_convergencia = 0
        
        for it in range(MAX_ITERACOES):
            routes, lengths = aco.run_iteration()
            min_it = min(lengths)
            
            if min_it < melhor_dist_global:
                melhor_dist_global = min_it
                it_convergencia = it
                contador_estabilidade = 0
            else:
                contador_estabilidade += 1
            
            # Condição de Convergência: Estabilizar por 50 iterações (Fonte: Slide 39)
            if contador_estabilidade >= 50:
                break
        
        distancias_finais.append(melhor_dist_global)
        iteracoes_convergencia.append(it_convergencia)
    
    # Coleta de métricas (Fonte: Slide 39)
    media_dist = np.mean(distancias_finais)
    std_dist = np.std(distancias_finais)
    media_iter = np.mean(iteracoes_convergencia)
    
    resultados_finais.append({
        'formigas': m,
        'media_dist': media_dist,
        'std_dist': std_dist,
        'media_iter': media_iter
    })
    
    print(f"{m:<10} | {media_dist:<12.2f} | {std_dist:<14.2f} | {media_iter:.1f}")

# 2. Geração dos Entregáveis (Gráficos)
df = pd.DataFrame(resultados_finais)

# Gráfico A: Média e Desvio Padrão da Distância Final
plt.figure(figsize=(10, 5))
plt.errorbar(df['formigas'], df['media_dist'], yerr=df['std_dist'], fmt='-o', capsize=5)
plt.title("Gráfico A: Distância Final vs Tamanho da Colônia")
plt.xlabel("Número de Formigas")
plt.ylabel("Média da Distância (com Desvio Padrão)")
plt.grid(True)
plt.show()

# Gráfico B: Média de Iterações até a Convergência
plt.figure(figsize=(10, 5))
plt.plot(df['formigas'], df['media_iter'], '-ro')
plt.title("Gráfico B: Velocidade de Convergência vs Tamanho da Colônia")
plt.xlabel("Número de Formigas")
plt.ylabel("Média de Iterações para Convergir")
plt.grid(True)
plt.show()