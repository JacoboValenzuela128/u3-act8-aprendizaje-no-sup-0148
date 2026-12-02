# Arath Valenzuela NC:0148
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import os

print("=================================================================")
print("PASO 1 Y 2: ENTORNO CONFIGURADO Y LIBRERÍAS IMPORTADAS")
print("=================================================================")
print("Librerías cargadas correctamente: pandas, numpy, matplotlib, seaborn, scikit-learn.\n")

print("=================================================================")
print("PASO 3: GENERACIÓN Y CARGA DEL DATASET (canciones_spotify.csv)")
print("=================================================================")
# Creamos la carpeta 'datos' si no existe
os.makedirs("datos", exist_ok=True)

# Ejercicio No 55: Perfiles de canciones en Spotify por características de audio
datos_musica = {
    "Track_ID": [f"TRK-{i:03d}" for i in range(1, 13)],
    "Tempo_BPM": [65, 70, 60, 72, 138, 145, 140, 150, 105, 112, 100, 115],
    "Energia_0_100": [18, 22, 15, 25, 92, 96, 90, 98, 58, 62, 55, 65],
    "Genero_Musical": [
        "Lo-Fi / Chill", "Acústico", "Clásica", "Lo-Fi / Chill",
        "EDM / Techno", "Metal", "Drum & Bass", "EDM / Techno",
        "Pop", "Reggaetón", "Indie Pop", "Pop"
    ]
}

df = pd.DataFrame(datos_musica)
df.to_csv("datos/canciones_spotify.csv", index=False)
print("Archivo 'datos/canciones_spotify.csv' generado exitosamente.")
print("\n--- DATOS ORIGINALES DE CANCIONES (Primeros 6 registros) ---")
print(df.head(6))

print("\n=================================================================")
print("PASO 4: ESTANDARIZACIÓN Y ENTRENAMIENTO DEL MODELO K-MEANS")
print("=================================================================")
# Seleccionamos solo las variables numéricas para entrenar el modelo
X = df[["Tempo_BPM", "Energia_0_100"]]

# Estandarizamos los datos (Media = 0, Desviación estándar = 1)
scaler = StandardScaler()
X_escalado = scaler.fit_transform(X)

# Definimos 3 grupos (clusters) de perfiles musicales
modelo_kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)

# Entrenamos el modelo y asignamos cada canción a un grupo
df["Segmento"] = modelo_kmeans.fit_predict(X_escalado)

print("Variables estandarizadas y modelo entrenado con 3 clústeres.")
print("\n--- CANCIONES AGRUPADAS POR EL MODELO ---")
print(df[["Track_ID", "Tempo_BPM", "Energia_0_100", "Segmento"]])

print("\n=================================================================")
print("PASO 5: SISTEMA DE RECOMENDACIÓN MUSICAL ACTIVO")
print("=================================================================")
# Diccionario de recomendaciones de playlists según el segmento detectado
catalogo_recomendaciones = {
    0: "Playlist 'Adrenalina Pura & Entrenamiento Intenso' (EDM, Metal y Drum & Bass)",
    1: "Playlist 'Enfoque Profundo & Relajación' (Lo-Fi, Acústico y Clásica)",
    2: "Playlist 'Éxitos del Momento & Vibra Urbana' (Pop, Reggaetón e Indie)"
}

# Mapeamos la recomendación según el segmento asignado
df["Playlist_Recomendada"] = df["Segmento"].map(catalogo_recomendaciones)

for _, fila in df.iterrows():
    print(f"Canción {fila['Track_ID']} (Grupo {fila['Segmento']}) -> Recomendar: {fila['Playlist_Recomendada']}")

print("\n=================================================================")
print("PASO 6: GENERANDO GRÁFICA DE SEGMENTACIÓN")
print("=================================================================")
print("Mostrando ventana con el gráfico de dispersión...")

plt.figure(figsize=(9, 6))
sns.scatterplot(
    data=df,
    x="Tempo_BPM",
    y="Energia_0_100",
    hue="Segmento",
    palette="viridis",
    s=150
)

plt.title("Segmentación de Canciones en Spotify por Audio - NC:0148", fontsize=14)
plt.xlabel("Tempo (BPM)", fontsize=11)
plt.ylabel("Nivel de Energía (0 - 100)", fontsize=11)
plt.legend(title="Clúster Asignado")
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()

print("\nArath Valenzuela NC:0148")