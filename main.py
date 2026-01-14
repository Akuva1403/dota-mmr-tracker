from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"status": "Dota MMR Tracker is running"}
