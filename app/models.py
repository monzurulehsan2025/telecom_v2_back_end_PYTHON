from pydantic import BaseModel
from typing import Map, Optional

class OperationalMetrics(BaseModel):
    deploymentCount: int
    activeAgents: int
    customerSentimentScore: float
    systemLoadAverage: float
    ticketSummary: dict[str, int]
    timePeriod: str

class PlatformStatus(BaseModel):
    platformName: str
    status: str
    latencyMs: float
    version: str
    uptimeSeconds: int
