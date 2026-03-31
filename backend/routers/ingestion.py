from fastapi import APIRouter
from ..models.schemas import ForecastRequest, SnapshotCreated
from ..services import forecast_engine

router = APIRouter(prefix="/ingest", tags=["ingestion"])


@router.post("/forecast", response_model=SnapshotCreated)
def ingest_forecast(req: ForecastRequest):
    snapshot_id = forecast_engine.ingest_forecast(req)
    return SnapshotCreated(snapshot_id=snapshot_id)
