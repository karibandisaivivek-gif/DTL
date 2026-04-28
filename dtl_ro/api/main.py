from fastapi import FastAPI
from api.routes import router

app = FastAPI(title="DTL-RO System")

app.include_router(router)

@app.get("/")
def root():
    return {"message": "DTL-RO Running"}
