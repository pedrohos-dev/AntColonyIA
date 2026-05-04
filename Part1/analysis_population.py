import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from aco_logic import ACO_TSP
import warnings
warnings.filterwarnings('ignore')

def run_aco_with_convergence(dist_matrix, num_ants, max_iterations=2000, convergence_patience=50):
    """
    Executa o ACO com detecção de convergência.
    Retorna: (melhor_distância, iterações_até_convergência)
    """
    aco = ACO_TSP(dist_matrix, num_ants=num_ants, alpha=1.0, beta=5.0, rho=0.5, q=100.0)
    
    best_dist_global = float('inf')
    convergence_counter = 0
    convergence_iter = 0
    
    for iteration in range(max_iterations):
        routes, lengths = aco.run_iteration()
        current_best = min(lengths)
        
        if current_best < best_dist_global:
            best_dist_global = current_best
            convergence_counter = 0  # Reset counter quando encontra melhor solução
        else:
            convergence_counter += 1
        
        # Verifica convergência
        if convergence_counter >= convergence_patience:
            convergence_iter = iteration
            return best_dist_global, convergence_iter
    
    # Se não convergiu, retorna na última iteração
    return best_dist_global, max_iterations

def analyze_population_impact(dist_matrix, ant_populations=[3, 5, 10, 20, 40, 80], runs_per_population=10):
    """
    Analisa o impacto do tamanho da colônia no desempenho do ACO.
    """
    results = {
        'num_ants': [],
        'mean_distance': [],
        'std_distance': [],
        'mean_iterations': [],
        'std_iterations': []
    }
    
    print("=" * 80)
    print("ANÁLISE DE IMPACTO DO TAMANHO DA COLÔNIA NO ACO-TSP")
    print("=" * 80)
    print(f"\nParâmetros: alpha=1.0, beta=5.0, rho=0.5, Q=100.0")
    print(f"Execuções por população: {runs_per_population}")
    print(f"Paciência de convergência: 50 iterações\n")
    
    for num_ants in ant_populations:
        print(f"Testando com {num_ants} formigas...", end=" ", flush=True)
        
        distances = []
        iterations = []
        
        for run in range(runs_per_population):
            best_dist, conv_iter = run_aco_with_convergence(dist_matrix, num_ants)
            distances.append(best_dist)
            iterations.append(conv_iter)
        
        mean_dist = np.mean(distances)
        std_dist = np.std(distances)
        mean_iter = np.mean(iterations)
        std_iter = np.std(iterations)
        
        results['num_ants'].append(num_ants)
        results['mean_distance'].append(mean_dist)
        results['std_distance'].append(std_dist)
        results['mean_iterations'].append(mean_iter)
        results['std_iterations'].append(std_iter)
        
        print(f"✓ (Distância: {mean_dist:.2f}±{std_dist:.2f}, Iter: {mean_iter:.1f})")
    
    return results

def print_results_table(results):
    """
    Imprime os resultados em formato de tabela.
    """
    print("\n" + "=" * 80)
    print("TABELA DE RESULTADOS")
    print("=" * 80)
    
    df = pd.DataFrame({
        'Formigas': results['num_ants'],
        'Distância Média': [f"{x:.2f}" for x in results['mean_distance']],
        'Desvio Padrão': [f"{x:.2f}" for x in results['std_distance']],
        'Iterações Médias': [f"{x:.1f}" for x in results['mean_iterations']]
    })
    
    print(df.to_string(index=False))
    print("=" * 80)

def plot_results(results):
    """
    Cria os dois gráficos de análise.
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
    
    # Gráfico A: Distância vs Número de Formigas
    ax1.errorbar(results['num_ants'], results['mean_distance'], 
                 yerr=results['std_distance'], 
                 fmt='o-', linewidth=2, markersize=10, capsize=5, capthick=2,
                 color='#2E86AB', ecolor='#A23B72', label='Média ± Desvio Padrão')
    ax1.set_xlabel('Número de Formigas', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Distância Final Média', fontsize=12, fontweight='bold')
    ax1.set_title('Gráfico A: Impacto do Tamanho da Colônia na Distância', 
                  fontsize=13, fontweight='bold')
    ax1.grid(True, alpha=0.3)
    ax1.legend(fontsize=11)
    ax1.set_xticks(results['num_ants'])
    
    # Gráfico B: Iterações até Convergência vs Número de Formigas
    ax2.errorbar(results['num_ants'], results['mean_iterations'],
                 yerr=results['std_iterations'],
                 fmt='s-', linewidth=2, markersize=10, capsize=5, capthick=2,
                 color='#F18F01', ecolor='#C73E1D', label='Média ± Desvio Padrão')
    ax2.set_xlabel('Número de Formigas', fontsize=12, fontweight='bold')
    ax2.set_ylabel('Iterações até Convergência', fontsize=12, fontweight='bold')
    ax2.set_title('Gráfico B: Velocidade de Convergência vs Tamanho da Colônia',
                  fontsize=13, fontweight='bold')
    ax2.grid(True, alpha=0.3)
    ax2.legend(fontsize=11)
    ax2.set_xticks(results['num_ants'])
    
    plt.tight_layout()
    plt.savefig('analise_populacao.png', dpi=150, bbox_inches='tight')
    print("\nGráficos salvos como 'analise_populacao.png'")
    plt.show()

def analyze_results(results):
    """
    Fornece análise crítica dos resultados.
    """
    print("\n" + "=" * 80)
    print("ANÁLISE CRÍTICA DOS RESULTADOS")
    print("=" * 80)
    
    # Encontrar melhor configuração
    best_idx = np.argmin(results['mean_distance'])
    worst_idx = np.argmax(results['mean_distance'])
    
    print(f"\n1. MELHOR DESEMPENHO EM QUALIDADE:")
    print(f"   - Número de formigas: {results['num_ants'][best_idx]}")
    print(f"   - Distância média: {results['mean_distance'][best_idx]:.2f}")
    print(f"   - Desvio padrão: {results['std_distance'][best_idx]:.2f}")
    
    print(f"\n2. PIOR DESEMPENHO EM QUALIDADE:")
    print(f"   - Número de formigas: {results['num_ants'][worst_idx]}")
    print(f"   - Distância média: {results['mean_distance'][worst_idx]:.2f}")
    print(f"   - Desvio padrão: {results['std_distance'][worst_idx]:.2f}")
    
    # Convergência mais rápida
    fastest_idx = np.argmin(results['mean_iterations'])
    slowest_idx = np.argmax(results['mean_iterations'])
    
    print(f"\n3. CONVERGÊNCIA MAIS RÁPIDA:")
    print(f"   - Número de formigas: {results['num_ants'][fastest_idx]}")
    print(f"   - Iterações médias: {results['mean_iterations'][fastest_idx]:.1f}")
    
    print(f"\n4. CONVERGÊNCIA MAIS LENTA:")
    print(f"   - Número de formigas: {results['num_ants'][slowest_idx]}")
    print(f"   - Iterações médias: {results['mean_iterations'][slowest_idx]:.1f}")
    
    # Análise de tendência
    print(f"\n5. ANÁLISE DE TENDÊNCIA:")
    
    # Correlação entre número de formigas e qualidade
    corr_quality = np.corrcoef(results['num_ants'], results['mean_distance'])[0, 1]
    print(f"   - Correlação (formigas vs distância): {corr_quality:.3f}")
    if corr_quality < -0.5:
        print(f"     → Forte correlação negativa: mais formigas = melhor qualidade")
    elif corr_quality > 0.5:
        print(f"     → Forte correlação positiva: mais formigas = pior qualidade")
    else:
        print(f"     → Correlação fraca: tamanho da colônia tem impacto limitado")
    
    # Correlação entre número de formigas e velocidade
    corr_speed = np.corrcoef(results['num_ants'], results['mean_iterations'])[0, 1]
    print(f"   - Correlação (formigas vs iterações): {corr_speed:.3f}")
    if corr_speed < -0.5:
        print(f"     → Mais formigas = convergência mais rápida")
    elif corr_speed > 0.5:
        print(f"     → Mais formigas = convergência mais lenta")
    else:
        print(f"     → Tamanho da colônia tem impacto limitado na velocidade")
    
    # Análise de estabilidade (desvio padrão)
    print(f"\n6. ANÁLISE DE ESTABILIDADE:")
    most_stable = np.argmin(results['std_distance'])
    least_stable = np.argmax(results['std_distance'])
    
    print(f"   - Mais estável: {results['num_ants'][most_stable]} formigas (σ={results['std_distance'][most_stable]:.2f})")
    print(f"   - Menos estável: {results['num_ants'][least_stable]} formigas (σ={results['std_distance'][least_stable]:.2f})")
    
    # Conclusão
    print(f"\n7. CONCLUSÃO:")
    print(f"   - Trade-off entre qualidade e velocidade observado")
    print(f"   - Recomendação: {results['num_ants'][best_idx]} formigas oferece melhor")
    print(f"     equilíbrio entre qualidade da solução e uso computacional")
    
    print("=" * 80 + "\n")

if __name__ == '__main__':
    # Carrega matriz de distâncias
    dist_matrix = pd.read_csv('distancia_matrix.csv', header=None).values
    
    # Executa análise
    ant_populations = [3, 5, 10, 20, 40, 80]
    results = analyze_population_impact(dist_matrix, ant_populations=ant_populations, runs_per_population=10)
    
    # Exibe resultados
    print_results_table(results)
    analyze_results(results)
    
    # Gera gráficos
    plot_results(results)
