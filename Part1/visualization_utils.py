import matplotlib.pyplot as plt
import numpy as np
import imageio
import os
from io import BytesIO

def plot_evolution(history):
    plt.figure(figsize=(10, 5))
    plt.plot(history)
    plt.title("Evolução da Melhor Distância")
    plt.xlabel("Iteração")
    plt.ylabel("Distância")
    plt.xlim(0, len(history))
    plt.xticks(range(0, len(history), 250))  # Marcas de 250 em 250
    plt.grid(True)
    
    # Salva a imagem
    plt.savefig('evolucao_distancia.png', dpi=150, bbox_inches='tight')
    print("Gráfico salvo como 'evolucao_distancia.png'")
    
    plt.show()

def update_video_frame(ax, coords, pheromone, iteration, best_dist, frames_list):
    ax.clear()
    max_phero = np.max(pheromone)
    num_nodes = len(coords)
    
    # Desenha arestas em escala de cinza conforme feromônio [8]
    for i in range(num_nodes):
        for j in range(i + 1, num_nodes):
            # Escala: 0 = branco, Max = preto
            intensity = 1 - (pheromone[i, j] / max_phero if max_phero > 0 else 0)
            ax.plot([coords[i,0], coords[j,0]], [coords[i,1], coords[j,1]], 
                    color=str(intensity), alpha=0.6, linewidth=1)
    
    ax.scatter(coords[:,0], coords[:,1], color='red', s=100)
    
    # Adiciona identificação visual das cidades (A até T)
    for i in range(num_nodes):
        city_label = chr(65 + i)  # 65 = ASCII de 'A'
        ax.text(coords[i,0], coords[i,1], city_label, 
                fontsize=10, fontweight='bold', ha='center', va='center',
                color='white', bbox=dict(boxstyle='circle', facecolor='blue', alpha=0.7))
    
    ax.set_title(f"Iteração {iteration} - Melhor: {best_dist:.2f}")
    ax.set_aspect('equal')
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    
    # Captura frame para vídeo usando savefig em buffer
    fig = ax.get_figure()
    buf = BytesIO()
    fig.savefig(buf, format='png', dpi=80, bbox_inches='tight')
    buf.seek(0)
    image = imageio.imread(buf)
    frames_list.append(image)

def save_video(frames_list, filename='animation.gif'):
    """Salva os frames como vídeo/gif"""
    if frames_list:
        imageio.mimwrite(filename, frames_list, fps=10)
        print(f"Vídeo salvo como '{filename}'")

def plot_best_route(coords, best_route, best_dist, dist_matrix):
    """Plota e salva a imagem do melhor caminho encontrado"""
    fig, ax = plt.subplots(figsize=(12, 12))
    num_nodes = len(coords)
    
    # Desenha todas as arestas em cinza claro
    for i in range(num_nodes):
        for j in range(i + 1, num_nodes):
            ax.plot([coords[i,0], coords[j,0]], [coords[i,1], coords[j,1]], 
                    color='lightgray', alpha=0.3, linewidth=0.5)
    
    # Desenha o melhor caminho em vermelho com setas indicando direção
    for i in range(len(best_route)-1):
        start = best_route[i]
        end = best_route[i+1]
        ax.annotate('', xy=(coords[end,0], coords[end,1]), xytext=(coords[start,0], coords[start,1]),
                    arrowprops=dict(arrowstyle='->', color='red', lw=3, mutation_scale=30))
    
    # Fecha o ciclo com seta
    start = best_route[-1]
    end = best_route[0]
    ax.annotate('', xy=(coords[end,0], coords[end,1]), xytext=(coords[start,0], coords[start,1]),
                arrowprops=dict(arrowstyle='->', color='red', lw=3, mutation_scale=30))
    
    # Desenha as cidades
    ax.scatter(coords[:,0], coords[:,1], color='darkblue', s=300, zorder=5, edgecolors='black', linewidth=2)
    
    # Adiciona rótulos das cidades (A até T)
    for i in range(num_nodes):
        city_label = chr(65 + i)
        ax.text(coords[i,0], coords[i,1], city_label, 
                fontsize=14, fontweight='bold', ha='center', va='center',
                color='white', bbox=dict(boxstyle='circle', facecolor='darkblue', alpha=0.95, edgecolor='white', linewidth=2))
    
    # Destaca o nó inicial em verde (ponto de partida)
    ax.scatter(coords[best_route[0],0], coords[best_route[0],1], 
              color='limegreen', s=400, marker='*', zorder=6, edgecolors='darkgreen', linewidth=2, label='Início')
    
    # Adiciona sequência do caminho no título
    route_sequence = ''.join([chr(65 + node) for node in best_route])
    
    ax.set_title(f"Melhor Caminho Encontrado\nDistância: {best_dist:.2f}\nSequência: {route_sequence}", 
                 fontsize=14, fontweight='bold')
    ax.set_xlabel("X", fontsize=12)
    ax.set_ylabel("Y", fontsize=12)
    ax.set_aspect('equal')
    ax.grid(True, alpha=0.3)
    ax.legend(loc='upper right', fontsize=10)
    
    # Salva a imagem
    plt.savefig('melhor_caminho.png', dpi=150, bbox_inches='tight')
    print("Melhor caminho salvo como 'melhor_caminho.png'")
    
    plt.show()