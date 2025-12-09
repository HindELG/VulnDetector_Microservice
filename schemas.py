from pydantic import BaseModel
from datetime import datetime

class VulnClassCreate(BaseModel):
    class_name: str
    risk_score: float

class VulnClass(BaseModel):
    id: int
    class_name: str
    risk_score: float
    is_priority: bool
    last_analyzed: datetime

    class Config:
        orm_mode = True