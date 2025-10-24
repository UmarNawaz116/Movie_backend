"""Import JSON data into MongoDB with proper ObjectId references"""
import asyncio
import json
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
from datetime import datetime
from dotenv import load_dotenv
import os

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME")

async def import_data():
    print(f"Connecting to MongoDB: {DB_NAME}\n")
    client = AsyncIOMotorClient(MONGO_URI)
    db = client[DB_NAME]
    
    try:
        # Store ObjectIds for reference
        user_oids = []
        movie_oids = []
        
        # 1. Import Users
        print("=" * 60)
        print("Importing Users...")
        print("=" * 60)
        with open('data/users.json', 'r') as f:
            users = json.load(f)
        
        # Clear existing data
        await db.users.delete_many({})
        
        for user in users:
            result = await db.users.insert_one(user)
            user_oids.append(result.inserted_id)
            print(f"  ✓ Inserted: {user['name']} (ID: {result.inserted_id})")
        
        print(f"\nTotal users inserted: {len(user_oids)}\n")
        
        # 2. Import Movies
        print("=" * 60)
        print("Importing Movies...")
        print("=" * 60)
        with open('data/movies.json', 'r') as f:
            movies = json.load(f)
        
        # Clear existing data
        await db.movies.delete_many({})
        
        for movie in movies:
            result = await db.movies.insert_one(movie)
            movie_oids.append(result.inserted_id)
            print(f"  ✓ Inserted: {movie['title']} (ID: {result.inserted_id})")
        
        print(f"\nTotal movies inserted: {len(movie_oids)}\n")
        
        # 3. Import Reviews
        print("=" * 60)
        print("Importing Reviews...")
        print("=" * 60)
        with open('data/reviews.json', 'r') as f:
            reviews = json.load(f)
        
        # Clear existing data
        await db.reviews.delete_many({})
        
        review_count = 0
        for review in reviews:
            # Replace placeholder IDs with actual ObjectIds
            user_id_str = review['user_id']
            movie_id_str = review['movie_id']
            
            # Extract index from placeholder like "$oid_users_0"
            if user_id_str.startswith('$oid_users_'):
                user_idx = int(user_id_str.split('_')[-1])
                review['user_id'] = user_oids[user_idx]
            
            if movie_id_str.startswith('$oid_movies_'):
                movie_idx = int(movie_id_str.split('_')[-1])
                review['movie_id'] = movie_oids[movie_idx]
            
            # Convert created_at to datetime
            if 'created_at' in review:
                review['created_at'] = datetime.fromisoformat(review['created_at'].replace('Z', '+00:00'))
            
            result = await db.reviews.insert_one(review)
            review_count += 1
            print(f"  ✓ Inserted review #{review_count}")
        
        print(f"\nTotal reviews inserted: {review_count}\n")
        
        # 4. Import Watch History
        print("=" * 60)
        print("Importing Watch History...")
        print("=" * 60)
        with open('data/watch_history.json', 'r') as f:
            watch_history = json.load(f)
        
        # Clear existing data
        await db.watch_history.delete_many({})
        
        wh_count = 0
        for wh in watch_history:
            # Replace placeholder IDs with actual ObjectIds
            user_id_str = wh['user_id']
            movie_id_str = wh['movie_id']
            
            if user_id_str.startswith('$oid_users_'):
                user_idx = int(user_id_str.split('_')[-1])
                wh['user_id'] = user_oids[user_idx]
            
            if movie_id_str.startswith('$oid_movies_'):
                movie_idx = int(movie_id_str.split('_')[-1])
                wh['movie_id'] = movie_oids[movie_idx]
            
            # Convert timestamp to datetime
            if 'timestamp' in wh:
                wh['timestamp'] = datetime.fromisoformat(wh['timestamp'].replace('Z', '+00:00'))
            
            result = await db.watch_history.insert_one(wh)
            wh_count += 1
            print(f"  ✓ Inserted watch history #{wh_count}")
        
        print(f"\nTotal watch history records inserted: {wh_count}\n")
        
        # Summary
        print("=" * 60)
        print("IMPORT SUMMARY")
        print("=" * 60)
        print(f"✓ Users: {len(user_oids)}")
        print(f"✓ Movies: {len(movie_oids)}")
        print(f"✓ Reviews: {review_count}")
        print(f"✓ Watch History: {wh_count}")
        print("\n✅ All data imported successfully!")
        
        # Print sample user and movie IDs for testing
        print("\n" + "=" * 60)
        print("SAMPLE IDs FOR TESTING APIs")
        print("=" * 60)
        if user_oids:
            print(f"Sample User ID: {user_oids[0]}")
        if movie_oids:
            print(f"Sample Movie ID: {movie_oids[0]}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        client.close()

if __name__ == "__main__":
    asyncio.run(import_data())
