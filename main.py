
import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# 1. PARAMETROS DE LA SIMULACION
# ==========================================

fs = 10000
duracion = 0.1
fm = 50
fc = 1000
Ac = 1.0
mu = 0.7

t = np.arange(0, duracion, 1 / fs)


# ==========================================
# 2. GENERAR LAS SENALES
# ==========================================

# Senal de informacion
mensaje = np.cos(2 * np.pi * fm * t)

# Senal portadora
portadora = Ac * np.cos(2 * np.pi * fc * t)

# Modulación en amplitud
senal_am = Ac * (1 + mu * mensaje) * portadora


# ==========================================
# 3. SIMULAR RUIDO
# ==========================================

np.random.seed(42)

ruido = np.random.normal(0, 0.25, len(t))
senal_ruidosa = senal_am + ruido


# ==========================================
# 4. SIMULAR ATENUACION
# ==========================================

factor_atenuacion = 0.5
senal_atenuada = factor_atenuacion * senal_am


# ==========================================
# 5. SIMULAR DISTORSION
# ==========================================

# Recorte de amplitud para representar
# una distorsion no lineal
senal_distorsionada = np.clip(senal_am, -1.0, 1.0)


# ==========================================
# 6. CALCULAR EL ESPECTRO DE FRECUENCIA
# ==========================================

def calcular_espectro(senal):
    cantidad = len(senal)

    # Transformada rapida de Fourier
    transformada = np.fft.rfft(senal)

    # Eje de frecuencias
    frecuencias = np.fft.rfftfreq(
        cantidad, d=1 / fs
    )

    # Amplitud normalizada
    amplitud = np.abs(transformada) * 2 / cantidad
    amplitud[0] /= 2

    return frecuencias, amplitud


f_am, espectro_am = calcular_espectro(senal_am)
f_ruido, espectro_ruido = calcular_espectro(senal_ruidosa)
f_at, espectro_atenuado = calcular_espectro(senal_atenuada)
f_dist, espectro_distorsionado = calcular_espectro(
    senal_distorsionada
)


# ==========================================
# 7. GRAFICAR LOS RESULTADOS
# ==========================================

fig, ejes = plt.subplots(3, 3, figsize=(16, 11))

# Primera fila: senales principales
ejes[0, 0].plot(t, mensaje)
ejes[0, 0].set_title("1. Senal de informacion")

ejes[0, 1].plot(t, portadora)
ejes[0, 1].set_title("2. Senal portadora")

ejes[0, 2].plot(t, senal_am)
ejes[0, 2].set_title("3. Senal modulada AM")

# Segunda fila: espectro y ruido
ejes[1, 0].plot(f_am, espectro_am)
ejes[1, 0].set_title("4. Espectro de la senal AM")
ejes[1, 0].set_xlim(0, 1300)

ejes[1, 1].plot(t, senal_ruidosa)
ejes[1, 1].set_title("5. Senal AM con ruido")

ejes[1, 2].plot(f_ruido, espectro_ruido)
ejes[1, 2].set_title("6. Espectro con ruido")
ejes[1, 2].set_xlim(0, 1300)

# Tercera fila: atenuacion y distorsion
ejes[2, 0].plot(t, senal_atenuada)
ejes[2, 0].set_title("7. Senal atenuada")

ejes[2, 1].plot(t, senal_distorsionada)
ejes[2, 1].set_title("8. Senal distorsionada")

ejes[2, 2].plot(f_dist, espectro_distorsionado)
ejes[2, 2].set_title("9. Espectro distorsionado")
ejes[2, 2].set_xlim(0, 3000)

# Configurar las etiquetas de las graficas
for fila in ejes:
    for eje in fila:
        eje.set_xlabel("Tiempo (s) o frecuencia (Hz)")
        eje.set_ylabel("Amplitud")
        eje.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()


# ==========================================
# 8. MOSTRAR LOS RESULTADOS
# ==========================================

print("===== SISTEMA DE MODULACION AM =====")
print(f"Frecuencia de informacion: {fm} Hz")
print(f"Frecuencia de portadora: {fc} Hz")
print(f"Indice de modulacion: {mu}")
print(f"Porcentaje de modulacion: {mu * 100:.0f}%")
print(f"Factor de atenuacion: {factor_atenuacion}")
print("Desviacion estandar del ruido: 0.25")
print("Simulacion finalizada correctamente.")

