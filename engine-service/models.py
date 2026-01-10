from pydantic import BaseModel
from typing import Optional

class FirewallRule(BaseModel):
    id: int
    priority: int
    source_ip: str
    destination_ip: str
    port: str
    protocol: str
    action: str
    start_time: Optional[str] = None
    end_time: Optional[str] = None

class TrafficPacket(BaseModel):
    source_ip: str
    destination_ip: str
    port: int
    protocol: str
    time: str
