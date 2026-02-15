from fastapi import FastAPI

app = FastAPI(title="SocialFlow AI API")

@app.get("/")
def read_root():
    return {
        "status": "success",
        "message": "Welcome to the SocialFlow AI Backend! CI/CD Pipeline is LIVE."
    }