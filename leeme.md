# Unidad 3 - Actividad 8: Sistema de Recomendación con Aprendizaje No Supervisado (K-Means)

* **Alumno:** Arath Valenzuela
* **Número de Control:** 0148
* **Ejercicio asignado:** No. 55 — Perfiles de canciones en Spotify por características de audio

### Visualización e Interpretación de Resultados

![alt text](image.png)

#### ¿Qué demuestra la gráfica?
El diagrama de dispersión generado (`Segmentación de Canciones en Spotify por Audio - NC:0148`) evidencia tres hallazgos principales sobre el comportamiento del modelo K-Means:

1. **Correlación positiva entre Tempo y Energía:** Se observa una tendencia diagonal ascendente; conforme aumenta la velocidad de la canción (`Tempo BPM` en el eje X), se incrementa proporcionalmente su intensidad (`Nivel de Energía` en el eje Y).
2. **Separación clara de 3 perfiles musicales (sin traslapes):** El algoritmo logró dividir las 12 pistas en tres grupos perfectamente definidos de 4 canciones cada uno, demostrando que el aprendizaje no supervisado pudo deducir los estilos musicales únicamente a partir de sus métricas de audio:
   * **Clúster 1 (Verde azulado — Inferior izquierda):** Canciones lentas (`60–72 BPM`) y de baja energía (`15–25`), correspondientes a géneros relajados como *Lo-Fi, Acústico y Clásica*.
   * **Clúster 2 (Amarillo — Centro):** Canciones de ritmo moderado (`100–115 BPM`) y energía media (`55–65`), que agrupan géneros comerciales como *Pop, Reggaetón e Indie Pop*.
   * **Clúster 0 (Morado — Superior derecha):** Canciones rápidas (`138–150 BPM`) y de muy alta energía (`90–98`), características de géneros intensos como *EDM, Metal y Drum & Bass*.
3. **Efectividad del motor de recomendación:** Al quedar cada clúster bien delimitado en el plano, el sistema asigna de forma precisa y automática la playlist adecuada para cada pista sin intervención manual.

## Resultados en terminal 
### Generación y carga del dataset
![alt text](image-1.png)
### Entrenamiento del modelo
![alt text](image-2.png)
### Sistema de recomendacion musical activo 
![alt text](image-3.png)
---

## Estructura del Proyecto

```text
U3-ACT8-APRENDIZAJE.../
├── .venv-0148/                  # Entorno virtual aislado de Python
├── datos/
│   └── canciones_spotify.csv    # Dataset generado automáticamente por el script
├── leeme-0148.md                # Documentación paso a paso de la práctica
├── recomendador-0148.py         # Código fuente del modelo K-Means y visualización
└── requirements.txt             # Dependencias del proyecto