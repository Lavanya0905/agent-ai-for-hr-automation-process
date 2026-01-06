# devops_models.py
from pydantic import BaseModel, Field
from typing import Optional

class DevOpsInput(BaseModel):
    service_name: str = Field(..., example="auth-service")
    environment: str = Field(..., example="production")  
    cpu_usage: float = Field(..., example=92.5)         
    error_rate: float = Field(..., example=7.2)          
    latency_ms: float = Field(..., example=480)         
    recent_deploy: bool = Field(..., example=True)      
class DevOpsAnalysis(BaseModel):
    summary: str
    ai_recommendation: str
    risk_score: int
    risk_level: str
    action_required: str 
class DevOpsActionInput(BaseModel):
    service_name: str = Field(..., example="auth-service")
    environment: str = Field(..., example="production")
    action: str = Field(
        ...,
        example="restart",
        description="One of: restart, scale, investigate, auto"
    )

class DevOpsActionResult(BaseModel):
    status: str
    message: str
    executed_action: str  
class DevOpsLogEntry(BaseModel):
    timestamp: str
    service_name: str
    environment: str
    action: str
    status: str
    message: str
class DevOpsAutoMetrics(BaseModel):
    service_name: str
    environment: str
    cpu_usage: float
    error_rate: float
    latency_ms: float
    recent_deploy: bool


