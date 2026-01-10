from pydantic import BaseModel,ConfigDict
from typing import Optional

class FirewallRule(BaseModel):
    id: int
    priority: int
    source_ip: str
    destination_ip: str
    port: str
    protocol: str
    action: str               # allow | block
    start_time: Optional[str] = None
    end_time: Optional[str] = None

    class Config:
       model_config = ConfigDict(from_attributes=True)
