from pydantic import BaseModel, Field

class RectangleSchema(BaseModel):
    width: float = Field(..., gt=0)
    height: float = Field(..., gt=0)