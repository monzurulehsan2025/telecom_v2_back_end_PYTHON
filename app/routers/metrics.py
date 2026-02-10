from fastapi import APIRouter
from app.models import OperationalMetrics

router = APIRouter(
    prefix="/api/v1/operational",
    tags=["operational"]
)

@router.get("/metrics", response_model=OperationalMetrics)
async def get_operational_metrics():
    tickets = {
        "CRITICAL": 2,
        "HIGH": 12,
        "MEDIUM": 45,
        "LOW": 128
    }
    
    return OperationalMetrics(
        deploymentCount=24,
        activeAgents=1540,
        customerSentimentScore=4.8,
        systemLoadAverage=0.65,
        ticketSummary=tickets,
        timePeriod="Last 24 Hours"
    )
