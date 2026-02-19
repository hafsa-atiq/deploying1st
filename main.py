from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "My first deployed FastAPI app 🚀"}

@app.get("/add")
def add(a: int, b: int):
    return {"result": a + b}
