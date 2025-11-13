import numpy as np
import scipy.stats as st

# Datos de la muestra
muestra = np.array([48,52,50,47,51,49,53,46,54,50])
n = len(muestra)

# Media muestral (estimación puntual)
media = np.mean(muestra)

# Desviación estándar muestral
s = np.std(muestra, ddof=1)

# Error estándar
se = s / np.sqrt(n)

# Valor crítico t (95% confianza, n-1 grados de libertad)
t = st.t.ppf(0.975, df=n-1)

# Margen de error
me = t * se

# Intervalo de confianza
ic = (media - me, media + me)

print("=== Ejercicio 1 ===")
print(f"Media muestral: {media:.2f}")
print(f"Desviación estándar muestral: {s:.3f}")
print(f"Error estándar: {se:.3f}")
print(f"Valor t crítico: {t:.3f}")
print(f"Margen de error: {me:.3f}")
print(f"Intervalo de confianza 95%: {ic}")
