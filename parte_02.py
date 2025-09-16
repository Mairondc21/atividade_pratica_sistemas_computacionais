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
