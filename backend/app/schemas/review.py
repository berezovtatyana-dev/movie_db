from pydantic import BaseModel, Field, validator
from typing import Optional
from datetime import datetime

class ReviewCreate(BaseModel):
    rating: int = Field(ge=1, le=10)
    content: str = Field(min_length=1, max_length=250)

    @validator('rating')
    def validate_rating(cls, v):
        if v < 1 or v > 10:
            raise ValueError('Рейтинг от 1 до 10')
        return v

class ReviewRead(BaseModel):
    id: int
    user_id: int
    tmdb_movie_id: int
    rating: int
    content: str
    created_at: datetime
    author_username: Optional[str] = None

class Config:
    from_attributes = True