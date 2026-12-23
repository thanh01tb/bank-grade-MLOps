import os 
import socket
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return {
        "status": "ok",
        "host": socket.gethostname(),       #container ID
        "env": os.getenv("APP_ENV", "dev"), #cau hinh di tu ngoai vao
    }