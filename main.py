import whisper
import tempfile
import os
from fastapi import FastAPI, UploadFile, File
from scalar_fastapi import get_scalar_api_reference


app = FastAPI()


@app.get("/scalar", include_in_schema=False)
async def scalar_html():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title="Transcriptor API"
    )

print("Cargando modelo, espera un momento...")
model = whisper.load_model("medium")
print("Modelo listo!")

@app.post("/transcribe")
async def transcribe(audio: UploadFile = File(...)):
    # Guardamos el audio temporalmente
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
        tmp.write(await audio.read())
        tmp_path = tmp.name

    # Transcribimos
    result = model.transcribe(tmp_path, language="es")


    
    # Borramos el archivo temporal
    os.remove(tmp_path)
    
    return {"text": result["text"]}