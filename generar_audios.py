"""Genera las muestras de audio de 'Genera audios.txt' en datos/audios.

La voz sintética usa gTTS. El texto de referencia se guarda aparte para
evaluación; la predicción debe usar únicamente la transcripción del MP3.
"""

import ast
import csv
from pathlib import Path

from gtts import gTTS


BASE = Path(__file__).resolve().parent
SALIDA = BASE / "datos"
AUDIOS = SALIDA / "audios"


def leer_muestras():
    codigo = (BASE / "Genera audios.txt").read_text(encoding="utf-8")
    codigo = "\n".join(linea for linea in codigo.splitlines() if not linea.startswith("%"))
    for nodo in ast.parse(codigo).body:
        if isinstance(nodo, ast.Assign) and any(
            isinstance(destino, ast.Name) and destino.id == "muestras" for destino in nodo.targets
        ):
            return ast.literal_eval(nodo.value)
    raise ValueError("No se encontró la lista 'muestras' en Genera audios.txt")


def guardar_csv(ruta, filas, columnas):
    with ruta.open("w", encoding="utf-8-sig", newline="") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=columnas)
        escritor.writeheader()
        escritor.writerows(filas)


def main():
    AUDIOS.mkdir(parents=True, exist_ok=True)
    metadatos, referencias = [], []
    for identificador, fecha, curso, sentimiento, aspecto, familia, particion, texto in leer_muestras():
        ruta_audio = AUDIOS / f"{identificador}.mp3"
        if not ruta_audio.is_file() or ruta_audio.stat().st_size == 0:
            gTTS(text=texto, lang="es").save(str(ruta_audio))
        metadatos.append({
            "id_comentario": identificador, "fecha": fecha, "curso": curso,
            "sentimiento": sentimiento, "aspecto": aspecto,
            "familia": familia, "particion": particion,
        })
        referencias.append({"id_comentario": identificador, "texto_referencia": texto})
        print(identificador, ruta_audio.stat().st_size, "bytes")
    guardar_csv(SALIDA / "metadatos_audios.csv", metadatos, list(metadatos[0]))
    guardar_csv(SALIDA / "referencias_audios.csv", referencias, list(referencias[0]))
    print(f"Listo: {len(metadatos)} MP3 y metadatos en {SALIDA}")


if __name__ == "__main__":
    main()
