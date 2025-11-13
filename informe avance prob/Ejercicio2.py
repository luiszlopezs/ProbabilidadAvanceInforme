import numpy as np
import scipy.stats as st

# Datos: número de llamadas por día (12 días)
llamadas = np.array([3,2,4,3,5,2,3,4,3,2,4,3])
n = len(llamadas)

# Estimador MLE para λ es la media muestral
lmbda_hat = np.mean(llamadas)

# Error estándar aproximado (varianza ≈ λ/n)
se = np.sqrt(lmbda_hat / n)

# Valor z para 95% de confianza
z = st.norm.ppf(0.975)

# Margen de error e intervalo
me = z * se
ic = (lmbda_hat - me, lmbda_hat + me)

print("\n=== Ejercicio 2 ===")
print(f"λ estimado (MLE): {lmbda_hat:.4f}")
print(f"Error estándar: {se:.4f}")
print(f"Margen de error: {me:.4f}")
print(f"Intervalo de confianza 95%: {ic}")
