from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import health, ingestion, forecast, pdi, recommendations, alerts

app = FastAPI(title="AeroGuard API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"]
,
    allow_headers=["*"],
)

# Router wiring
app.include_router(health.router)
app.include_router(ingestion.router)
app.include_router(forecast.router)
app.include_router(pdi.router)
app.include_router(recommendations.router)
app.include_router(alerts.router)


@app.get("/")
def root():
    return {"status": "ok", "service": "aeroguard"}
