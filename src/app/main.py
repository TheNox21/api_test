from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="API Test Service", version="1.0.0")

class EchoItem(BaseModel):
    message: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/")
def root():
    return {"message": "Welcome to API Test Service"}

@app.post("/echo")
def echo(item: EchoItem):
    return {"echo": item.message}
