from fastapi import FastAPI

app = FastAPI(
    title="EcoDrive AI - CNN Service",
    description="Computer Vision Microservice",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "status": "online",
        "service": "EcoDrive CNN Vision Service"
    }