from fastapi import FastAPI

app = FastAPI(
    title="TaskPilot API",
    version="0.1.0",
    description="A tiny but realistic API we'll expand step by step.",
)

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.get("/")
async def root():
    return {"message": "TaskPilot API is alive. See /docs for OpenAPI UI."}
