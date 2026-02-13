from fastapi import FastAPI

app = FastAPI()


app.get("/")
def home():
    return {"message": "Jai Sram"}

app.get("/hello")
def hello():
    return "Hello World"