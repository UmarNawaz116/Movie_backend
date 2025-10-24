# src/routes.py
from fastapi import APIRouter, HTTPException, Depends, Query
from typing import List, Optional
from motor.motor_asyncio import AsyncIOMotorDatabase
from .database import get_database
from .models import MovieResponse, WatchHistoryDetail, ReviewDetail, PyObjectId, MovieInDB
from bson import ObjectId
import datetime
from difflib import SequenceMatcher

router = APIRouter()

def similarity(a: str, b: str) -> float:
    if not a or not b:
        return 0.0
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()

@router.get("/movies/search", response_model=List[MovieResponse])
async def movies_search(query: str = Query(..., min_length=1), limit: int = 20,
                        similarity_weight: float = 0.5,
                        rating_weight: float = 0.3,
                        popularity_weight: float = 0.2):
    """
    Hybrid search: finds candidate movies (regex on title/director/cast),
    then ranks them by a weighted formula:
      score = similarity_weight*title_similarity + rating_weight*normalized_rating + popularity_weight*normalized_popularity
    """
    db = get_database()
    q_re = {"$regex": query, "$options": "i"}

    # find candidates - using actual field names from sample_mflix
    cursor = db.movies.find({
        "$or": [
            {"title": q_re},
            {"directors": q_re},  # directors is an array
            {"cast": q_re}        # cast is an array of strings
        ]
    }, projection={"title":1,"year":1,"genres":1,"directors":1,"imdb":1,"num_mflix_comments":1}).limit(200)

    candidates = await cursor.to_list(length=200)

    # If no candidates found, return empty list
    if not candidates:
        return []

    # compute normalization factors (avoid div by zero)
    # Get rating from imdb.rating field
    max_rating = max((c.get("imdb", {}).get("rating") or 0) for c in candidates) or 10.0
    min_rating = min((c.get("imdb", {}).get("rating") or 0) for c in candidates) or 0.0
    max_pop = max((c.get("num_mflix_comments") or 0) for c in candidates) or 1

    def normalize_rating(r):
        if max_rating == min_rating:
            return 1.0 if r else 0.0
        return (r - min_rating) / (max_rating - min_rating)

    def normalize_pop(p):
        if max_pop == 0:
            return 0.0
        return p / max_pop

    scored = []
    for c in candidates:
        title = c.get("title","")
        sim = similarity(query, title)
        nr = normalize_rating(c.get("imdb", {}).get("rating") or 0)
        npop = normalize_pop(c.get("num_mflix_comments") or 0)
        score = similarity_weight*sim + rating_weight*nr + popularity_weight*npop
        scored.append((score, c))

    scored.sort(key=lambda x: x[0], reverse=True)
    result = []
    for score, c in scored[:limit]:
        # Get director from directors array (first one if exists)
        directors = c.get("directors", [])
        director = directors[0] if directors else None
        
        result.append({
            "id": str(c.get("_id")),
            "title": c.get("title"),
            "release_year": c.get("year"),  # Changed from release_year to year
            "genres": c.get("genres",[]),
            "director": director,
            "avg_rating": c.get("imdb", {}).get("rating"),  # Get from imdb.rating
            "watch_count": c.get("num_mflix_comments")  # Use comments as popularity metric
        })
    return result

@router.get("/users/{user_id}/history")
async def user_history(user_id: str, limit: int = 50):
    """
    Note: watch_history collection does not exist in sample_mflix database.
    This endpoint will return an empty list or you need to create this collection.
    """
    db = get_database()
    try:
        uid = ObjectId(user_id)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid user id")

    # Check if watch_history collection exists
    collections = await db.list_collection_names()
    if "watch_history" not in collections:
        # Return empty list with a message
        return []

    # Join watch_history with movies
    pipeline = [
        {"$match": {"user_id": uid}},
        {"$sort": {"timestamp": -1}},
        {"$limit": limit},
        {"$lookup": {
            "from": "movies",
            "localField": "movie_id",
            "foreignField": "_id",
            "as": "movie"
        }},
        {"$unwind": {"path":"$movie", "preserveNullAndEmptyArrays": True}},
        {"$project": {
            "_id": 0,
            "movie_id": {"$toString": "$movie_id"},
            "movie_title": "$movie.title",
            "timestamp": 1,
            "watch_duration_seconds": 1
        }}
    ]
    cursor = db.watch_history.aggregate(pipeline)
    out = await cursor.to_list(length=limit)
    return out

@router.get("/movies/{movie_id}/reviews")
async def movie_reviews(movie_id: str, limit: int = 100):
    """
    Get reviews/comments for a movie. Uses the 'comments' collection from sample_mflix.
    """
    db = get_database()
    try:
        mid = ObjectId(movie_id)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid movie id")

    # Use comments collection instead of reviews
    pipeline = [
        {"$match": {"movie_id": mid}},
        {"$sort": {"date": -1}},  # Changed from created_at to date
        {"$lookup": {
            "from": "users",
            "localField": "email",  # Comments have email, not user_id
            "foreignField": "email",
            "as": "user"
        }},
        {"$unwind": {"path":"$user", "preserveNullAndEmptyArrays": True}},
        {"$project": {
            "_id": {"$toString": "$_id"},
            "user_name": {"$ifNull": ["$user.name", "$name"]},  # Use name from comment if user not found
            "email": "$email",
            "text": 1,
            "date": 1  # Changed from created_at to date
        }},
        {"$limit": limit}
    ]
    cursor = db.comments.aggregate(pipeline)  # Changed from reviews to comments
    res = await cursor.to_list(length=limit)
    return res
