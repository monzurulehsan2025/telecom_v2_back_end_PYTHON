from fastapi import APIRouter
from app.models import PlatformStatus
from typing import List
import random

router = APIRouter(
    prefix="/api/v1/platform",
    tags=["platform"]
)

@router.get("/status", response_model=List[PlatformStatus])
async def get_platform_status():
    statuses = []
    possible_statuses = ["HEALTHY", "DEGRADED", "OFFLINE"]

    for i in range(1, 21):
        platform_name = f"Platform-{i}"
        if i == 1:
            platform_name = "One Agent"
        elif i == 2:
            platform_name = "Lightspeed"
        elif i == 3:
            platform_name = "Customer Billing Gateway"

        status = possible_statuses[(i - 1) % len(possible_statuses)]
        if i <= 2:
            status = "HEALTHY"
        elif i == 3:
            status = "DEGRADED"

        statuses.append(PlatformStatus(
            platformName=platform_name,
            status=status,
            latencyMs=10.0 + (random.random() * 200.0),
            version=f"v{i}.0",
            uptimeSeconds=10000 + int(random.random() * 1000000)
        ))
    
    return statuses
