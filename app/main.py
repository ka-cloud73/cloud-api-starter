
from fastapi import FastAPI

app = FastAPI(title="Cloud API Starter", version="0.1.0")

@app.get("/health")
def health():
	return{"status": "ok"}

@app.get("/hello")
def hello(name: str = "world"):
	return {"messeage": f"Hello, {name}!"}
