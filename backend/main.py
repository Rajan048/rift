from fastapi import FastAPI
from backend.api.routes import router
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Autonomous DevOps Agent")

app.include_router(router, prefix="/api")

@app.get("/health")
def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.api.main:app", host="0.0.0.0", port=8000, reload=True)
