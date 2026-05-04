import matplotlib.pyplot as plt

def plot_analise_populacao(populacoes, medias_dist, desvios_dist, medias_iter):
    """
    Gera os entregáveis da Parte 2: Gráficos A e B baseados nas populações.
    """
    
    # Gráfico A: Média e Desvio Padrão da Distância Final [2]
    plt.figure(figsize=(10, 5))
    # O uso de errorbar atende ao requisito de exibir média e desvio padrão no eixo Y [2]
    plt.errorbar(populacoes, medias_dist, yerr=desvios_dist, fmt='-o', capsize=5, 
                 color='blue', ecolor='red', label='Média +/- Desvio Padrão')
    plt.title("Gráfico A: Distância Final vs Tamanho da Colônia")
    plt.xlabel("Número de Formigas (População)")
    plt.ylabel("Média da Distância de Convergência")
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.legend()
    plt.show()

    # Gráfico B: Velocidade de Convergência [2]
    plt.figure(figsize=(10, 5))
    # Eixo Y representando a média de iterações até a convergência [2]
    plt.plot(populacoes, medias_iter, '-ro', markersize=8)
    plt.title("Gráfico B: Velocidade de Convergência vs Tamanho da Colônia")
    plt.xlabel("Número de Formigas (População)")
    plt.ylabel("Média de Iterações para Convergir")
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.show()

def exibir_matriz_terminal(resultados):
    """
    Exibe os resultados no terminal em formato de matriz conforme exigido [2, 7].
    Colunas: Qtd Formigas; Média Distância; Desvio Padrão; Média Iterações.
    """
    print("\n" + "="*70)
    print(f"{'Qtd Formigas':<15} | {'Média Dist.':<15} | {'Desvio Padrão':<15} | {'Média Iter.'}")
    print("-" * 70)
    for res in resultados:
        print(f"{res['pop']:<15} | {res['m_dist']:<15.2f} | {res['std_dist']:<15.2f} | {res['m_iter']:.1f}")
    print("="*70 + "\n")