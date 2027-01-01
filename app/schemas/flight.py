from pydantic import BaseModel, Field


class FlightCreate(BaseModel):
    flight_name: str
    destination: str
    price: float = Field(gt=0)

class FlightUpdate(BaseModel):
    flight_name: str
    destination: str
    price: float = Field(gt=0)




class FlightCreate(BaseModel):
    flight_name: str
    destination: str
    price: float = Field(gt=0)
    available_seats: int = Field(gt=0)

class FlightPatch(BaseModel):
    flight_name: str | None = None
    destination: str | None = None
    price: float | None = Field(default=None, gt=0)
    available_seats: int | None = Field(default=None, gt=0)