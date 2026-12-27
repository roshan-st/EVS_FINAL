from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
import os

# Load local development configuration before importing the analysis modules,
# which initialize the Earth Engine client.
load_dotenv()

from decision_engine import evaluate_site


app = FastAPI(
    title="Renewable Site Suitability API",
    description="API for evaluating renewable energy site suitability",
    version="1.0"
)

allowed_origins = [
    origin.strip()
    for origin in os.getenv(
        "CORS_ORIGINS",
        "http://localhost:5173,http://127.0.0.1:5173",
    ).split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
class SiteRequest(BaseModel):
    latitude: float
    longitude: float
    site_area_km2: float
    


@app.get("/")
def home():
    return {
        "message": "Renewable Site Suitability API is running"
    }


@app.post("/evaluate")
def evaluate(request: SiteRequest):

    result = evaluate_site(
        request.latitude,
        request.longitude,
        request.site_area_km2,
        
    )

    return result
