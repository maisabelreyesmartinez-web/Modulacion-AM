# Sistema de Modulación en Amplitud (AM)

## Descripción

Este proyecto implementa un sistema de modulación en amplitud (AM) utilizando Python. Su objetivo es analizar el comportamiento de una señal modulada y observar los efectos del ruido, la atenuación y la distorsión.

## Objetivos

- Generar una señal de información de baja frecuencia.
- Crear una señal portadora de alta frecuencia.
- Implementar la modulación AM.
- Analizar las señales en los dominios del tiempo y la frecuencia.
- Simular diferentes condiciones de transmisión.
- Comparar los resultados obtenidos mediante gráficas.

## Tecnologías utilizadas

- Python
- NumPy
- Matplotlib
- Visual Studio Code

## Parámetros de la simulación

- Frecuencia de información: 50 Hz.
- Frecuencia de portadora: 1000 Hz.
- Índice de modulación: 0.7.
- Frecuencia de muestreo: 10000 Hz.
- Factor de atenuación: 0.5.

## Escenarios analizados

1. Señal original.
2. Señal portadora.
3. Señal modulada en amplitud.
4. Espectro de frecuencia de la señal AM.
5. Señal AM con ruido.
6. Espectro de la señal con ruido.
7. Señal atenuada.
8. Señal distorsionada.
9. Espectro de la señal distorsionada.

## Resultados esperados

La modulación AM permite representar la información mediante variaciones en la amplitud de una portadora. El ruido altera la señal recibida, la atenuación reduce su amplitud y la distorsión modifica su forma de onda.

El análisis espectral permite observar la portadora y las bandas laterales generadas por la modulación.

## Ejecución

Instalar las dependencias:

```bash
uv add numpy matplotlib
```

Ejecutar el programa:

```bash
uv run python modulacion_am.py
```

## Conclusión

La simulación permite estudiar cómo las condiciones de transmisión afectan una señal modulada en amplitud y comprender la utilidad del análisis temporal y espectral en los sistemas de comunicación.
