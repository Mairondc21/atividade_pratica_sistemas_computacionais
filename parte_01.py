import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

# Dados simulados
tempos_resposta = [120, 122, 118, 130, 125, 140, 115, 119, 123, 135]

# Tendência central
media = np.mean(tempos_resposta)
mediana = np.median(tempos_resposta)
moda = stats.mode(tempos_resposta, keepdims=True)[0][0]

# Dispersão
variancia = np.var(tempos_resposta, ddof=1)
desvio_padrao = np.std(tempos_resposta, ddof=1)
amplitude = np.max(tempos_resposta) - np.min(tempos_resposta)
cv = (desvio_padrao / media) * 100

print("Média:", media)
print("Mediana:", mediana)
print("Moda:", moda)
print("Variância:", variancia)
print("Desvio padrão:", desvio_padrao)
print("Amplitude:", amplitude)
print("Coef. Variação (%):", cv)

# Gráficos
plt.hist(tempos_resposta, bins=5, color="skyblue", edgecolor="black")
plt.title("Histograma - Tempos de Resposta")
plt.xlabel("Tempo (ms)")
plt.ylabel("Frequência")
plt.show()

plt.boxplot(tempos_resposta)
plt.title("Boxplot - Tempos de Resposta")
plt.ylabel("Tempo (ms)")
plt.show()


# Média ≈ 124.7 ms, Mediana = 122.5, Moda = 115.

# CV ≈ 6,9%, indicando baixa variabilidade → sistema estável.

# Boxplot: não há outliers extremos.

# Histograma: distribuição relativamente simétrica em torno da média.