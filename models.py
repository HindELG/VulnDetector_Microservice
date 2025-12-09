from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime
from datetime import datetime
from database import Base  # Importation absolue corrigée

class VulnClass(Base):
    __tablename__ = "vulnerable_classes"

    id = Column(Integer, primary_key=True, index=True)
    class_name = Column(String, unique=True, index=True)
    risk_score = Column(Float) 
    is_priority = Column(Boolean, default=False)
    last_analyzed = Column(DateTime, default=datetime.utcnow)