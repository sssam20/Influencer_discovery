from fastapi import FastAPI
from api.influencer_routes import router

app = FastAPI(title="Influencer Discovery API")

# Root endpoint
@app.get("/")
def read_root():
    return {"message": "Influencer Discovery API Running"}

# Include influencer routes
app.include_router(router)