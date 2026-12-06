"""Transcribe MP3 reales con Whisper y mide errores frente al guion TTS.

La transcripción se calcula leyendo cada archivo MP3. Las referencias textuales
se consultan únicamente después de transcribir, para evaluar la tasa de error.
"""

import csv
import re
import subprocess
import unicodedata
from pathlib import Path

from faster_whisper import WhisperModel
import numpy as np


BASE = Path(__file__).resolve().parent
DATOS = BASE / "datos"
MODELOS = BASE / "modelos_asr"
SALIDA = BASE / "resultados" / "transcripciones_audios.csv"


def leer_csv(ruta):
    with ruta.open(encoding="utf-8-sig", newline="") as archivo:
        return list(csv.DictReader(archivo))


def normalizar(texto):
    texto = unicodedata.normalize("NFD", texto.lower())
    texto = "".join(c for c in texto if unicodedata.category(c) != "Mn")
    return re.findall(r"[a-z0-9]+", texto)


def distancia_palabras(a, b):
    anterior = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        actual = [i]
        for j, y in enumerate(b, 1):
            actual.append(min(actual[j - 1] + 1, anterior[j] + 1, anterior[j - 1] + (x != y)))
        anterior = actual
    return anterior[-1]


def cargar_audio(ruta):
    """Decodifica MP3 a mono de 16 kHz; evita la incompatibilidad de PyAV 19."""
    proceso = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(ruta), "-f", "f32le", "-ac", "1", "-ar", "16000", "pipe:1"],
        check=True,
        capture_output=True,
    )
    return np.frombuffer(proceso.stdout, dtype=np.float32).copy()


def main():
    metadatos = leer_csv(DATOS / "metadatos_audios.csv")
    referencias = {r["id_comentario"]: r["texto_referencia"] for r in leer_csv(DATOS / "referencias_audios.csv")}
    MODELOS.mkdir(exist_ok=True)
    modelo = WhisperModel("base", device="cpu", compute_type="int8", download_root=str(MODELOS))
    filas = []
    for fila in metadatos:
        identificador = fila["id_comentario"]
        audio = DATOS / "audios" / f"{identificador}.mp3"
        senal = cargar_audio(audio)
        segmentos, info = modelo.transcribe(senal, language="es", beam_size=5)
        transcripcion = " ".join(s.text.strip() for s in segmentos).strip()
        referencia = referencias[identificador]
        palabras_referencia = normalizar(referencia)
        errores = distancia_palabras(palabras_referencia, normalizar(transcripcion))
        filas.append({
            "id_comentario": identificador,
            "archivo_audio": str(audio.relative_to(BASE)),
            "duracion_s": round(info.duration, 2),
            "idioma": "es",
            "transcripcion": transcripcion,
            "palabras_referencia": len(palabras_referencia),
            "errores_palabra": errores,
            "wer": round(errores / len(palabras_referencia), 4),
        })
        print(identificador, f"WER={filas[-1]['wer']:.1%}", transcripcion, flush=True)
    SALIDA.parent.mkdir(exist_ok=True)
    with SALIDA.open("w", encoding="utf-8-sig", newline="") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=list(filas[0]))
        escritor.writeheader()
        escritor.writerows(filas)
    print("Transcripciones guardadas en", SALIDA)


if __name__ == "__main__":
    main()
