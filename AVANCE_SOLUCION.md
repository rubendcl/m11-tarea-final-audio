# Tarea final: registro de trabajo

## Objetivo

Adaptar la Práctica 2 para recibir audio, transcribirlo y usar TF-IDF y modelos de aprendizaje automático para predecir sentimiento y aspecto. La entrega pide notebook ejecutado, PDF con resultados y respuestas, y un enlace a Colab o GitHub.

## Material de partida

- `Enunciado.txt` define la tarea y sus cinco preguntas.
- `Genera audios.txt` proporciona diez frases, etiquetas y metadatos para crear MP3 con gTTS.
- La carpeta contiene una copia de los datos, notebook y resultados de la Práctica 2.
- `env` es una credencial heredada de MySQL. Esta tarea no la utiliza y se excluye de la publicación.

## Trabajo realizado

1. Se eligió **audio** como modalidad. `generar_audios.py` leyó las diez muestras definidas en `Genera audios.txt` y creó los MP3 en `datos/audios/`, además de `metadatos_audios.csv` y `referencias_audios.csv`.
2. Se instaló gTTS para la síntesis. Su restricción de versión de Click entra en conflicto con la biblioteca de descarga del modelo ASR; se restauró Click 8.5.1 para la transcripción. Los MP3 ya están incluidos y gTTS solo se necesita si se desea regenerarlos.
3. `transcribir_audios.py` descargó el modelo `faster-whisper` base y transcribió realmente los MP3. Se observó una incompatibilidad entre `faster-whisper` 1.2.1 y PyAV 19 al abrir MP3; se resolvió decodificando con `ffmpeg` a señal mono de 16 kHz antes de pasarla al modelo.
4. Se creó `tarea_final_audio.ipynb`, que reutiliza el procesamiento TF-IDF y la regresión logística de la Práctica 2, entrena con el corpus textual, transcribe los audios, transforma las transcripciones, predice y evalúa. El notebook se ejecutó completo desde un kernel limpio, con diez celdas de código consecutivas y sin errores.
5. Se generó `resultados/Ruben_Cabrera-TareaFinal.pdf` desde el notebook ejecutado. Incluye portada, índice, código, tablas, gráfico de matrices de confusión y respuestas a las cinco preguntas. `generar_pdf_tarea_final.py` y `diseno_pdf.css` permiten repetir la exportación sin reejecutar el notebook.
6. Se preparó una entrega publicable con instrucciones en `README.md`, dependencias en `requirements.txt`, `.gitignore` para credenciales y modelos descargados, y `crear_paquete_entrega.py` para generar un ZIP con lista explícita de archivos.

## Resultados verificados

- Audios: 10 archivos MP3 sintéticos, todos con transcripción no vacía.
- Calidad ASR: 3 errores sobre 158 palabras; WER global **1,90 %**.
- TF-IDF: **1 423 términos**, matriz de audio de 10 × 1 423 y **195 pesos no nulos**.
- Clasificación textual original: F1 macro **1,0** en prueba para sentimiento y aspecto.
- Audio, sentimiento: **8/10** aciertos, exactitud **0,80**, F1 macro **0,553**.
- Audio, aspecto: **10/10** aciertos, exactitud y F1 macro **1,0**.
- Los errores de sentimiento son `AUD-005` y `AUD-006`. Las clases inferidas desde el guion original y desde las transcripciones son iguales en las diez muestras; esos dos errores no se deben a la transcripción.
- El tamaño reducido y la voz sintética limitan la generalización de estas métricas.

## Estado de la entrega

Los archivos locales y el PDF están terminados. El enlace de GitHub solicitado ya se obtuvo y se verificó como público; los detalles aparecen en «Publicación completada».

## Preparación para GitHub

El usuario autorizó crear un repositorio público `rubendcl/m11-tarea-final-audio` y publicar el paquete. Se comprobó que la clave SSH local autentica como `rubendcl`; el fingerprint del servidor se contrastó con el publicado por GitHub. Se creó un repositorio Git local en `.publicacion_github/`, con 33 archivos y el commit `af11996` (`Add final audio classification assignment`). El commit usa una dirección `users.noreply.github.com` y no contiene `env`, el modelo Whisper ni el ZIP. `git fsck` terminó sin errores y el árbol de trabajo está limpio.

La integración GitHub no estaba conectada (`installed: false`), pero el usuario creó el repositorio vacío desde la web. La clave SSH permitió completar la publicación sin esa integración.

## Publicación completada

El usuario creó el repositorio público `https://github.com/rubendcl/m11-tarea-final-audio`. Se verificó que estaba vacío, se añadió como remoto `origin` y se subió la rama `main` por SSH. Una consulta HTTPS sin autenticación devolvió HTTP 200 para el repositorio, el notebook y el PDF. Se añadieron los enlaces de entrega al notebook, la portada del PDF y este registro para que queden visibles también dentro de los archivos publicados.

## Ampliación de la primera respuesta

Se amplió la respuesta sobre las modificaciones del notebook original con seis cambios concretos: fuente de audio y metadatos, decodificación y transcripción, reutilización de TF-IDF sin ajustar con las muestras de prueba, clasificadores mantenidos, evaluación específica de audio y alcance de las salidas. Se separaron las tablas de sentimiento y aspecto que se recortaban en el PDF. El notebook se ejecutó de nuevo con las diez celdas de código consecutivas y sin errores; el PDF se regeneró y se revisó visualmente.

## Ampliación de las respuestas restantes

Se ampliaron las respuestas 2 a 5: pasos de decodificación y transcripción, cálculo e interpretación de WER, construcción y uso de la matriz TF-IDF, elección y evaluación de los clasificadores, análisis de los dos errores de sentimiento y límites de las diez muestras sintéticas. Se conservaron las salidas ejecutadas porque solo cambió una celda Markdown. Se regeneró el PDF de 13 páginas y se revisaron visualmente las páginas finales de respuestas.
