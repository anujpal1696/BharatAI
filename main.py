from fastapi import FastAPI

app = FastAPI(title="BharatAI")

@app.get("/")
def home():
    return {"message": "BharatAI backend running"}
