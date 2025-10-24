# src/models.py
from pydantic import BaseModel, Field, EmailStr
from typing import List, Optional, Any
from bson import ObjectId
import datetime

# helper for ObjectId -> Pydantic
class PyObjectId(ObjectId):
    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if not v:
            raise ValueError("Invalid ObjectId")
        if isinstance(v, ObjectId):
            return v
        try:
            return ObjectId(str(v))
        except Exception:
            raise ValueError("Invalid ObjectId")

class CastMember(BaseModel):
    name: str
    role: Optional[str] = None

class MovieInDB(BaseModel):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    title: str
    release_year: int
    genres: List[str] = []
    cast: List[CastMember] = []
    director: Optional[str] = None
    avg_rating: Optional[float] = 0.0
    watch_count: Optional[int] = 0

    class Config:
        json_encoders = {ObjectId: str}
        allow_population_by_field_name = True

class MovieResponse(BaseModel):
    id: str
    title: str
    release_year: int
    genres: List[str]
    director: Optional[str]
    avg_rating: Optional[float]
    watch_count: Optional[int]

class User(BaseModel):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    name: str
    email: EmailStr
    subscription_type: Optional[str] = "free"

    class Config:
        json_encoders = {ObjectId: str}
        allow_population_by_field_name = True

class ReviewDetail(BaseModel):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    user_id: PyObjectId
    movie_id: PyObjectId
    rating: int
    text: Optional[str] = ""
    created_at: Optional[datetime.datetime] = None

    class Config:
        json_encoders = {ObjectId: str}
        allow_population_by_field_name = True

class WatchHistoryDetail(BaseModel):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    user_id: PyObjectId
    movie_id: PyObjectId
    timestamp: datetime.datetime
    watch_duration_seconds: int
