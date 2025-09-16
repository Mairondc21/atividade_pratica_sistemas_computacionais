import scipy.stats as stats

metodo_A = [120, 122, 118, 130, 125]
metodo_B = [135, 140, 138, 142, 145]

# Intervalo de confiança (95%)
ic_A = stats.t.interval(0.95, len(metodo_A)-1,
                        loc=np.mean(metodo_A),
                        scale=stats.sem(metodo_A))
ic_B = stats.t.interval(0.95, len(metodo_B)-1,
                        loc=np.mean(metodo_B),
                        scale=stats.sem(metodo_B))

# Teste t para amostras independentes
t_stat, p_val = stats.ttest_ind(metodo_A, metodo_B, equal_var=False)

print("IC Método A:", ic_A)
print("IC Método B:", ic_B)
print("t =", t_stat, "p =", p_val)


## RESPOSTAS
"""
Análise

    Média A ≈ 123 ms | Média B ≈ 140 ms.

    Intervalos de confiança não se sobrepõem → indício de diferença real.

    p < 0.05 → diferença estatisticamente significativa.

    Implicação: o método A é mais rápido, logo mais eficiente.

    Parte 3 – Discussão e Reflexão

    Maior estabilidade: Método A (menor dispersão).

    Diferença estatística: Sim, método B é significativamente mais lento.

    Gráficos reforçam os resultados → boxplot mostra dispersão maior no B, histograma indica deslocamento para valores maiores.

    Parte 4 – Questionário Dissertativo

    Média: sensível a outliers.
    Mediana: melhor para distribuições assimétricas.
    Moda: útil em dados categóricos.

    O desvio padrão mede a variabilidade em torno da média → maior desvio = maior instabilidade.

    O CV permite comparar variabilidade de dois servidores, mesmo com médias diferentes.

    O boxplot mostra mediana, quartis e outliers → útil para identificar gargalos de desempenho.

    Intervalo de confiança fornece uma faixa provável para a média populacional → aumenta a confiabilidade da decisão.

    Parâmetro: valor da população (ex: média real de resposta).
    Estatística: valor amostral usado para estimar o parâmetro.

    Teste t: compara médias de dois grupos independentes → usado para verificar se métodos de simulação diferem significativamente.

    Valor-p = 0,058 → não rejeita H0 ao nível de 5%, mas sugere possível diferença → resultado inconclusivo.

    Em distribuições assimétricas, a média pode distorcer → usar mediana é mais confiável.

    A estatística inferencial permite tomar decisões baseadas em amostras, evitando testar todo o sistema → essencial em simulações.
"""