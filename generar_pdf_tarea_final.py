"""Exporta el notebook ejecutado de audio a HTML y PDF con diseño académico."""

from base64 import b64encode
from pathlib import Path
import subprocess


BASE = Path(__file__).resolve().parent
NOTEBOOK = BASE / "tarea_final_audio.ipynb"
CSS = BASE / "diseno_pdf.css"
LOGO = BASE / "logo.png"
SALIDA = BASE / "resultados"
HTML = SALIDA / "tarea_final_audio.html"
PDF = SALIDA / "Ruben_Cabrera-TareaFinal.pdf"


def portada():
    logo = b64encode(LOGO.read_bytes()).decode("ascii")
    secciones = [
        ("Archivos y audios", "1-bibliotecas-rutas-y-archivos"),
        ("TF-IDF y clasificadores", "2-modelo-tf-idf-y-clasificadores-de-la-práctica-2"),
        ("Transcripción", "3-transcripción-de-los-mp3"),
        ("Calidad de la transcripción", "4-calidad-de-la-transcripción"),
        ("Predicción sobre audio", "5-tf-idf-de-las-transcripciones-y-predicción"),
        ("Análisis de errores y archivos", "6-influyeron-los-errores-de-transcripción-en-las-clases"),
        ("Respuestas y conclusiones", "respuestas-a-las-preguntas-de-análisis"),
    ]
    enlaces = "\n".join(f'<li><a href="#{ancla}">{titulo}</a></li>' for titulo, ancla in secciones)
    return f"""
<section class="portada" id="portada">
  <h1>Tarea final: análisis de comentarios de cursos a partir de audio</h1>
  <p class="subtitulo">Maestría en Big Data y Analítica de Datos</p>
  <p class="autor">Ruben Dario Cabrera Lafuente</p>
  <p class="fecha">05/12/2026</p>
  <img class="logo" src="data:image/png;base64,{logo}" alt="Universidad Amazónica de Pando, Posgrado" />
  <div class="datos">
    <strong>Módulo:</strong> Gestión de Datos No Estructurados y Multimedia<br />
    <strong>Trabajo:</strong> Tarea final<br />
    <strong>Contenido:</strong> Notebook ejecutado, transcripciones, TF-IDF, predicciones y respuestas.<br />
    <strong>Repositorio:</strong> <a href="https://github.com/rubendcl/m11-tarea-final-audio">github.com/rubendcl/m11-tarea-final-audio</a>
  </div>
  <nav class="indice"><h2>Índice</h2><ol>{enlaces}</ol></nav>
</section>
"""


def main():
    SALIDA.mkdir(exist_ok=True)
    temporal = SALIDA / "_pandoc_tarea_final.html"
    with temporal.open("w", encoding="utf-8") as salida:
        subprocess.run(
            ["pandoc", "-f", "ipynb", "-t", "html", "--standalone", "--embed-resources", str(NOTEBOOK)],
            stdout=salida, check=True,
        )
    contenido = temporal.read_text(encoding="utf-8")
    temporal.unlink()
    contenido = contenido.replace("</head>", f"<style>\n{CSS.read_text(encoding='utf-8')}\n</style>\n</head>", 1)
    contenido = contenido.replace("<body>", "<body>\n" + portada(), 1)
    HTML.write_text(contenido, encoding="utf-8")
    subprocess.run(
        ["google-chrome", "--headless", "--disable-gpu", "--no-sandbox",
         "--disable-dev-shm-usage", "--no-pdf-header-footer",
         "--user-data-dir=/tmp/m11-tarea-final-chrome",
         f"--print-to-pdf={PDF}", HTML.as_uri()],
        check=True,
    )
    print("HTML:", HTML)
    print("PDF:", PDF)


if __name__ == "__main__":
    main()
