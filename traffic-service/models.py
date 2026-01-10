from pydantic import BaseModel

class TrafficPacket(BaseModel):
    source_ip: str
    destination_ip: str
    port: int
    protocol: str
    time: str
