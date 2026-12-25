from fastapi import FastAPI

app = FastAPI(title="RealFood API")


@app.get("/health")
def health():
    return {"app": "RealFood", "status": "ok"}