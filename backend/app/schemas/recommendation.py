from pydantic import BaseModel


class RestaurantResponse(BaseModel):

    id: int

    name: str

    cuisine: str

    avg_cost: float

    distance: float

    category: str

    class Config:
        from_attributes = True