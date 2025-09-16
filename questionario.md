# Questionário Final — Respostas 

1. **Qual a vantagem de usar o coeficiente de variação em vez do desvio padrão?**
   O **coeficiente de variação (CV)** padroniza a variabilidade pela média (CV = s/𝜇), permitindo **comparar dispersões entre séries em escalas diferentes**. Já o **desvio padrão (s)** é absoluto e não comparável entre métricas com ordens de grandeza distintas.

2. **Por que é importante testar a normalidade antes de aplicar o teste t?**
   O teste t assume que as amostras vêm de populações aproximadamente **normais** (especialmente com n pequeno). **Violação forte da normalidade** pode inflar erro tipo I/II. Se a normalidade falhar (ou houver muitos outliers), considerar **transformações** ou **testes não-paramétricos** (ex.: Mann-Whitney).

3. **O que significa obter um valor-p de 0,07? Como você interpretaria?**
   Com α = 0,05, **não rejeitamos H₀** (evidência insuficiente). Porém, p=0,07 sugere **tendência**; pode motivar **mais dados**, análise de **poder** e avaliação de **relevância prática**.

4. **Como o intervalo de confiança ajuda na tomada de decisão?**
   O **IC** fornece uma **faixa plausível** para o parâmetro (ex.: média). Se o **IC da diferença** entre métodos **não contém 0**, há evidência de diferença. A **largura** indica **precisão** da estimativa.

5. **Em que casos o teste de Mann-Whitney é mais apropriado que o teste t?**
   Quando **normalidade/homoscedasticidade** são questionáveis, há **outliers** severos, dados são **ordinais** ou com **assimetria** acentuada. É um teste **não-paramétrico** para comparar localizações (medianas).

6. **Qual a diferença entre significância estatística e relevância prática?**
   **Significância estatística**: resultado improvável sob H₀ (p < α).
   **Relevância prática**: **impacto real** (efeito útil no negócio/sistema). É possível ter p<0,05 com **efeito pequeno** e irrelevante na prática.

7. **Como a simulação pode complementar a análise estatística?**
   Permite **avaliar cenários futuros**, **quantificar incerteza** (ex.: distribuição de diferenças), estimar **probabilidades operacionais** (ex.: “B mais rápido que A”) e **testar políticas** antes de implementação real.

8. **Quais limitações existem ao usar dados simulados?**
   Dependem de **suposições** (distribuições, independência, parâmetros). **Modelos mal calibrados** geram **viés**. Podem **subestimar variabilidade** real e **ignorar correlações** ou **efeitos de fila/rede**.

9. **Como você garantiria que sua amostra é representativa?**
   **Amostragem aleatória**, **estratificação** por perfis de carga, **tamanho amostral** adequado (cálculo de poder), **randomização temporal**, e **controle de viés** (mesmos ambientes, seeds, hardware).

10. **Que cuidados devem ser tomados ao interpretar gráficos estatísticos?**
    Verificar **escalas** (não truncar eixos indevidamente), **outliers**, **tamanho de bin** no histograma, **faixas de IC** nos gráficos, **amplitude do boxplot**, e evitar **conclusões causais** a partir de mera correlação visual.
