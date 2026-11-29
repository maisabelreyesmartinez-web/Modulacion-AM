
import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# 1. PARAMETROS DE LA SIMULACION
# ==========================================

fs = 10000       # Frecuencia de muestreo (Hz)
duracion = 0.1   # Duracion de la simulacion (segundos)
fm = 50          # Frecuencia de la informacion (Hz)
fc = 1000        # Frecuencia de la portadora (Hz)
Ac = 1.0         # Amplitud de la portadora
mu = 0.7         # Indice de modulacion: 70 %

# Vector de tiempo
t = np.arange(0, duracion, 1 / fs)


# ==========================================
# 2. GENERAR LA SENAL DE INFORMACION
# ==========================================

mensaje = np.cos(2 * np.pi * fm * t)


# ==========================================
# 3. GENERAR LA PORTADORA
# ==========================================

portadora = Ac * np.cos(2 * np.pi * fc * t)


# ==========================================
# 4. MODULACION EN AMPLITUD
# ==========================================

senal_am = Ac * (1 + mu * mensaje) * np.cos(
    2 * np.pi * fc * t
)


# ==========================================
# 5. GRAFICAR LAS TRES SENALES
# ==========================================

fig, ejes = plt.subplots(3, 1, figsize=(12, 9))

ejes[0].plot(t, mensaje)
ejes[0].set_title("Senal de informacion")
ejes[0].set_ylabel("Amplitud")
ejes[0].grid(True)

ejes[1].plot(t, portadora)
ejes[1].set_title("Senal portadora")
ejes[1].set_ylabel("Amplitud")
ejes[1].grid(True)

ejes[2].plot(t, senal_am)
ejes[2].set_title("Senal modulada AM")
ejes[2].set_xlabel("Tiempo (segundos)")
ejes[2].set_ylabel("Amplitud")
ejes[2].grid(True)

plt.tight_layout()
plt.show()


# ==========================================
# 6. MOSTRAR LOS PARAMETROS
# ==========================================

print("=== SISTEMA DE MODULACION AM ===")
print(f"Frecuencia de informacion: {fm} Hz")
print(f"Frecuencia de portadora: {fc} Hz")
print(f"Indice de modulacion: {mu}")
print(f"Porcentaje de modulacion: {mu * 100:.0f}%")
print("Simulacion finalizada correctamente.")
