from fastapi import FastAPI, UploadFile, File
from typing import Annotated

app = FastAPI()

@app.get("/")
def root():
    return {"mensaje": "API funcionando correctamente"}

@app.post("/analyze-image")
def analyze_image(file: Annotated[UploadFile, File()]):
    return {"filename": file.filename}