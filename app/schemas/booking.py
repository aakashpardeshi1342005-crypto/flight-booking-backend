from pydantic import BaseModel, Field


class BookingCreate(BaseModel):
    flight_id: int
    seats_booked: int = Field(gt=0)