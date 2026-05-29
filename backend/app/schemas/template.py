from pydantic import BaseModel


class TemplateCreate(BaseModel):

    category: str

    default_amount: float


class TemplateResponse(BaseModel):

    id: int

    category: str

    default_amount: float

    class Config:
        from_attributes = True