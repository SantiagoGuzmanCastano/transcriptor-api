# Transcriptor API

API REST para transcribir audio a texto de forma local, sin conexión a internet. Construida con FastAPI y Whisper de OpenAI.

---

## Requisitos previos

- Python 3.10+
- [ffmpeg](https://ffmpeg.org/download.html) instalado y agregado al PATH del sistema

---

## Instalación

```bash
# 1. Clonar el repositorio
git clone https://github.com/SantiagoGuzmanCastano/transcriptor-api.git
cd transcriptor-api

# 2. Crear el entorno virtual
python -m venv venv

# 3. Activarlo
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 4. Instalar dependencias
pip install -r requirements.txt
```

---

## Uso

```bash
uvicorn main:app --reload
```

La API queda disponible en `http://127.0.0.1:8000`

Para probarla visualmente, abre `http://127.0.0.1:8000/scalar` en el navegador.

---

## Endpoint

### `POST /transcribe`

Recibe un archivo de audio y devuelve el texto transcrito.

**Request**
- Content-Type: `multipart/form-data`
- Campo: `audio` — archivo de audio (`.wav`, `.mp3`, `.m4a`, etc.)

**Response**
```json
{
  "text": "Texto transcrito aquí."
}
```

---

## Notas

- El modelo usado es `medium` de Whisper, optimizado para español.
- La primera vez que se inicia, descarga el modelo (~1.5 GB). Las siguientes veces arranca directo.
- El audio se procesa localmente — ningún dato se envía a servidores externos.
