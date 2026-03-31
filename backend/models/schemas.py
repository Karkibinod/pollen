from typing import List, Optional
from pydantic import BaseModel, Field


class UserCreate(BaseModel):
    email: str
    location_lat: float
    location_lon: float
    timezone: str


class UserCreated(BaseModel):
    user_id: str


class Sensitivity(BaseModel):
    pollen: float = Field(ge=0, le=1)
    mold: float = Field(ge=0, le=1)
    aqi: float = Field(ge=0, le=1)
    temp_range: List[int] = Field(default_factory=lambda: [18, 26])
    humidity_range: List[int] = Field(default_factory=lambda: [30, 60])
    meds: Optional[List[str]] = None
    triggers: Optional[List[str]] = None


class ForecastRequest(BaseModel):
    location: str
    provider: Optional[str] = "mock"


class SnapshotCreated(BaseModel):
    snapshot_id: str


class PDIResponse(BaseModel):
    pdi: float
    bucket: str
    factors: dict
    horizon_hours: int = 48


class RecommendationItem(BaseModel):
    title: str
    reason: Optional[str] = None


class RecommendationResponse(BaseModel):
    items: List[RecommendationItem]


class SymptomLog(BaseModel):
    user_id: str
    symptoms: List[str]
    severity: int = Field(ge=1, le=5)


class SymptomLogged(BaseModel):
    logged: bool
