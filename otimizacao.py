# Preparação
algoritmo_A = np.random.normal(loc=120, scale=15, size=100)
algoritmo_B = np.random.normal(loc=115, scale=20, size=100)

# Estatística Descritiva
def resumo(dados):
    return {
        "média": np.mean(dados),
        "mediana": np.median(dados),
        "desvio_padrão": np.std(dados, ddof=1),
        "cv": (np.std(dados, ddof=1) / np.mean(dados)) * 100
    }

print("Resumo Algoritmo A:", resumo(algoritmo_A))
print("Resumo Algoritmo B:", resumo(algoritmo_B))

# Teste t
t_stat, p_val = stats.ttest_ind(algoritmo_A, algoritmo_B, equal_var=False)

# Simulação futura
sim_A = np.random.normal(loc=np.mean(algoritmo_A), scale=np.std(algoritmo_A), size=1000)
sim_B = np.random.normal(loc=np.mean(algoritmo_B), scale=np.std(algoritmo_B), size=1000)

prob_B_mais_rapido = np.mean(sim_B < sim_A)
print("Probabilidade de B ser mais rápido:", prob_B_mais_rapido)
