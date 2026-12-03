from fastapi import FastAPI

app = FastAPI(title="Sports Media Protection")

@app.get("/")
def home():
    return {
        "message":"Sports Media Protection"
    }

@app.get("/health")
def health():
    return {
        "message":"Sports Media Protection API is working"
    }

