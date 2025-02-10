from fastapi import FastAPI
import uvicorn
from contas.routers import contas

app = FastAPI()

@app.get("/")
def welcome():
    return "Seja bem vindo ao seu banco"

app.include_router(contas.router)

if __name__ == "__main__":
    uvicorn.run(app)