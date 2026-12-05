from pydantic import BaseModel, Field, ConfigDict

class ShipmentCreate(BaseModel):
    recipient: str = Field(min_length=2, max_length=120)
    destination: str = Field(min_length=5, max_length=240)

class ShipmentOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    tracking_code: str
    recipient: str
    destination: str
    status: str
