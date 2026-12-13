from fastapi import FastAPI
import uvicorn
from modules import password

app=FastAPI(
    title="Ai based health monitoring system",
    description="its an application which is used to monitor your health system",
)

@app.get("/")
def health():
    return {"health":True}

app.include_router(password.router)

if __name__=="__main__":
    uvicorn.run(port=8000)


