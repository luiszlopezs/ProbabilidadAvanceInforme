import numpy as np
import scipy.stats as st

# Datos del problema (media y desviación conocidas)
media_muestral = 8.12
s = 0.85
n = 150

# Error estándar
se = s / np.sqrt(n)

# Valor t (95% confianza, df = 149)
t = st.t.ppf(0.975, df=n-1)

# Margen de error
me = t * se

# Intervalo de confianza
ic = (media_muestral - me, media_muestral + me)

print("\n=== Ejercicio 3 ===")
print(f"Media muestral: {media_muestral}")
print(f"Desviación estándar: {s}")
print(f"Tamaño de muestra: {n}")
print(f"Error estándar: {se:.4f}")
print(f"Valor t crítico: {t:.4f}")
print(f"Margen de error: {me:.4f}")
print(f"Intervalo de confianza 95%: {ic}")
