from fastapi import APIRouter
from ..services import forecast_engine

router = APIRouter(prefix="/forecast", tags=["forecast"])


@router.get("/latest")
def latest_forecast(location: str):
    return forecast_engine.get_latest(location)
