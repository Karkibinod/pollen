from fastapi import APIRouter, HTTPException
from ..models.schemas import PDIResponse
from ..services import pdi_engine

router = APIRouter(prefix="/pdi", tags=["pdi"])


@router.get("/", response_model=PDIResponse)
def compute_pdi(user_id: str, location: str):
    result = pdi_engine.compute(user_id=user_id, location=location)
    if not result:
        raise HTTPException(status_code=404, detail="Missing data for user or location")
    return result
