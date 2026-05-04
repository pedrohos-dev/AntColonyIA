import matplotlib.pyplot as plt

def plot_analise_evaporacao(taxas_evaporacao, medias_dist, desvios_dist, medias_iter):
    """
    Gera os entregáveis da Parte 3: Gráficos A e B baseados nas taxas de evaporação.
    """
    
    # Gráfico A: Média e Desvio Padrão da Distância Final [2]
    plt.figure(figsize=(10, 5))
    # O uso de errorbar atende ao requisito de exibir média e desvio padrão no eixo Y [2]
    plt.errorbar(taxas_evaporacao, medias_dist, yerr=desvios_dist, fmt='-o', capsize=5, 
                 color='blue', ecolor='red', label='Média +/- Desvio Padrão')
    plt.title("Gráfico A: Distância Final vs Taxa de Evaporação")
    plt.xlabel("Taxa de Evaporação (ρ)")
    plt.ylabel("Média da Distância de Convergência")
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.legend()
    plt.show()

    # Gráfico B: Velocidade de Convergência [2]
    plt.figure(figsize=(10, 5))
    # Eixo Y representando a média de iterações até a convergência [2]
    plt.plot(taxas_evaporacao, medias_iter, '-ro', markersize=8)
    plt.title("Gráfico B: Velocidade de Convergência vs Taxa de Evaporação")
    plt.xlabel("Taxa de Evaporação (ρ)")
    plt.ylabel("Média de Iterações para Convergir")
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.show()

def exibir_matriz_terminal(resultados):
    """
    Exibe os resultados no terminal em formato de matriz conforme exigido [2, 7].
    Colunas: Taxa de Evaporação; Média Distância; Desvio Padrão; Média Iterações.
    """
    print("\n" + "="*70)
    print(f"{'Taxa Evap.':<15} | {'Média Dist.':<15} | {'Desvio Padrão':<15} | {'Média Iter.'}")
    print("-" * 70)
    for res in resultados:
        print(f"{res['taxa_evap']:<15.2f} | {res['m_dist']:<15.2f} | {res['std_dist']:<15.2f} | {res['m_iter']:.1f}")
    print("="*70 + "\n")
