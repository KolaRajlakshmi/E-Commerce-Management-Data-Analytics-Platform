from pydantic import BaseModel, Field
from typing import Optional


class ReviewCreate(BaseModel):

    user_id: int
    product_id: int

    rating: int = Field(
        ...,
        ge=1,
        le=5
    )

    comment: Optional[str] = None