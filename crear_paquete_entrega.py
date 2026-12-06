"""Crea un ZIP publicable con lista explícita de archivos y sin credenciales."""

from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED


BASE = Path(__file__).resolve().parent
DESTINO = BASE / "entrega_publicable.zip"
ARCHIVOS = [
    ".gitignore", "README.md", "AVANCE_SOLUCION.md", "Enunciado.txt", "Genera audios.txt",
    "tarea_final_audio.ipynb", "generar_audios.py", "transcribir_audios.py",
    "generar_pdf_tarea_final.py", "crear_paquete_entrega.py", "diseno_pdf.css",
    "logo.png", "requirements.txt",
    "datos/metadatos_audios.csv", "datos/referencias_audios.csv",
    "resultados/01_comentarios_extraidos.csv",
    "resultados/Ruben_Cabrera-TareaFinal.pdf",
    "resultados/transcripciones_audios.csv", "resultados/transcripciones_notebook.csv",
    "resultados/predicciones_audios.csv", "resultados/metricas_audios.csv",
    "resultados/terminos_tfidf_audios.csv", "resultados/resumen_tarea_final.json",
]
ARCHIVOS += [str(ruta.relative_to(BASE)) for ruta in sorted((BASE / "datos" / "audios").glob("AUD-*.mp3"))]


def main():
    assert len([p for p in ARCHIVOS if p.startswith("datos/audios/")]) == 10
    for nombre in ARCHIVOS:
        assert (BASE / nombre).is_file(), nombre
    with ZipFile(DESTINO, "w", ZIP_DEFLATED) as paquete:
        for nombre in ARCHIVOS:
            paquete.write(BASE / nombre, f"TareaFinal/{nombre}")
    with ZipFile(DESTINO) as paquete:
        nombres = paquete.namelist()
        assert all("/env" not in nombre and "modelos_asr" not in nombre for nombre in nombres)
        assert paquete.testzip() is None
    print("Paquete:", DESTINO)
    print("Archivos:", len(ARCHIVOS))
    print("Bytes:", DESTINO.stat().st_size)


if __name__ == "__main__":
    main()
