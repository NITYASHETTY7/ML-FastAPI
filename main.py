from model import model_fun

from typing import Union

from fastapi import FastAPI, UploadFile
import io
from PIL import Image

app = FastAPI()


@app.get("/")
def root():
    return {"welcome": "ai is heree"}


@app.post("/welcome")
def chat_with_ai(text: str, image: UploadFile):
    content = image.file.read()
    
    image = Image.open(io.BytesIO(content))
    # image = Image.open(image.file)
    
    result = model_fun(text, image)
    return {"answer": result}
    
    
    
    