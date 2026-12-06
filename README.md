# Tarea final: comentarios de cursos desde audio

Adaptación de la Práctica 2 para recibir MP3, transcribirlos y clasificar **sentimiento** y **aspecto** con TF-IDF y regresión logística.

**Repositorio público:** https://github.com/rubendcl/m11-tarea-final-audio  
**Notebook:** https://github.com/rubendcl/m11-tarea-final-audio/blob/main/tarea_final_audio.ipynb

## Archivos principales

- `tarea_final_audio.ipynb`: notebook ejecutado, con código, resultados y respuestas a las cinco preguntas.
- `resultados/Ruben_Cabrera-TareaFinal.pdf`: informe exportado del notebook.
- `datos/audios/AUD-001.mp3` a `AUD-010.mp3`: diez audios sintéticos de prueba.
- `datos/metadatos_audios.csv`: etiquetas usadas solo para evaluar.
- `datos/referencias_audios.csv`: guion de síntesis usado solo para medir la transcripción y comparar errores.
- `resultados/01_comentarios_extraidos.csv`: corpus textual de la Práctica 2 para entrenar los modelos.
- `generar_audios.py`: regenera los MP3 usando las frases de `Genera audios.txt` y gTTS.
- `transcribir_audios.py`: transcripción independiente y cálculo de WER.
- `generar_pdf_tarea_final.py` y `diseno_pdf.css`: recrean el HTML y PDF desde el notebook ya ejecutado.

## Reproducción local

Se necesita Python 3.12 y `ffmpeg` instalado en el sistema.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

Abra `tarea_final_audio.ipynb` con el kernel de `.venv` y ejecute todas las celdas desde la carpeta de este proyecto. Los MP3 ya están incluidos. La primera ejecución descargará aproximadamente 150 MB del modelo `faster-whisper` base en `modelos_asr/`. Ese directorio se omite de la publicación porque se puede reconstruir.

Si necesita **regenerar** los MP3, instale gTTS sin alterar las dependencias de transcripción y ejecute:

```bash
.venv/bin/python -m pip install --no-deps gTTS==2.5.4
.venv/bin/python generar_audios.py
```

La transcripción usa `ffmpeg` para decodificar los MP3 antes de pasarlos a Whisper; así evita una incompatibilidad de PyAV observada en el entorno de trabajo.

## Uso en Colab

Suba o clone estos archivos en `/content/TareaFinal`, instale `requirements.txt` y ejecute el notebook desde `/content`. El código detecta `/content/TareaFinal` cuando esa carpeta contiene los datos. Colab también necesita acceso a internet la primera vez que descargue el modelo ASR.

## Resultados verificados

Los diez audios sintéticos suman 158 palabras de referencia; Whisper cometió 3 errores de palabra (**WER 1,90 %**). El clasificador acertó **8/10** sentimientos (**F1 macro 0,553**) y **10/10** aspectos (**F1 macro 1,0**). Ninguna clase cambió al comparar las predicciones de las transcripciones con las del guion original. El tamaño y la naturaleza sintética de la muestra limitan la generalización.

## Privacidad y publicación

`env` contiene credenciales de MySQL heredadas de la Práctica 2. No se necesita para este notebook y está excluido mediante `.gitignore`; no debe subirse al repositorio. `modelos_asr/` también está excluido por tamaño. El paquete `entrega_publicable.zip` contiene los archivos necesarios sin credenciales.
