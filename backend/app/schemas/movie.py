from pydantic import BaseModel, Field, validator
from typing import Optional, List
from app.schemas.review import ReviewRead

class CastMember(BaseModel):
    id: int
    name: str
    character: str
    profile_path: Optional[str] = None

class MovieShort(BaseModel):
    id: int
    title: str
    poster_path: Optional[str] = None
    release_date: Optional[str] = None
    vote_average: float = 0.0
    overview: Optional[str] = None

class MovieDetail(MovieShort):
    cast: List[CastMember] = []
    reviews: List['ReviewRead'] = []