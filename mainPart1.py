import pandas as pd
from aco_logic import ACO_TSP
from visualization_utils_parte1 import plot_evolution, update_video_frame, save_video, plot_best_route
import matplotlib.pyplot as plt
import numpy as np

# 1. Configurações Iniciais
dist_matrix = pd.read_csv('distancia_matrix.csv', header=None).values
aco = ACO_TSP(dist_matrix, num_ants=20)
history = []
best_dist_global = float('inf')
convergence_iter = 0
best_route_global = []
frames_list = []

# Coordenadas circulares apenas para visualização [8]
nodes = len(dist_matrix)
coords = np.array([[np.cos(2*np.pi*i/nodes), np.sin(2*np.pi*i/nodes)] for i in range(nodes)])

fig, ax = plt.subplots()

# 2. Loop de 2000 Iterações [1]
for i in range(2000):
    routes, lengths = aco.run_iteration()
    current_best_idx = np.argmin(lengths)
    current_best = lengths[current_best_idx]
    
    if current_best < best_dist_global:
        best_dist_global = current_best
        convergence_iter = i
        best_route_global = routes[current_best_idx]
    
    history.append(best_dist_global)
    
    # Atualiza vídeo a cada 10 iterações [8]
    if i % 10 == 0:
        update_video_frame(ax, coords, aco.pheromone, i, best_dist_global, frames_list)
        plt.pause(0.01)

plt.close()

# 3. Salva o vídeo
save_video(frames_list, 'animation_aco.gif')

# 4. Resultados Finais [8]
print(f"Menor distância: {best_dist_global}")
print(f"Convergência atingida na iteração: {convergence_iter}")
print(f"Melhor caminho encontrado: {best_route_global}")

# 5. Plota e salva o gráfico de evolução
plot_evolution(history)

# 6. Plota e salva o melhor caminho
plot_best_route(coords, best_route_global, best_dist_global, dist_matrix)