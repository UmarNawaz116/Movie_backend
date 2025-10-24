# Movie Streaming Backend API

A comprehensive FastAPI-based backend service for a movie streaming platform with MongoDB Atlas integration. This application provides endpoints for movie search, user watch history tracking, and movie reviews management.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Database Schema](#database-schema)
- [API Endpoints](#api-endpoints)
- [Running the Application](#running-the-application)
- [Testing](#testing)
- [Data Import](#data-import)
- [Troubleshooting](#troubleshooting)

---

## 🎯 Overview

This project is a RESTful API backend for a movie streaming platform that allows users to:
- Search for movies using hybrid search algorithms
- Track user watch history
- View and manage movie reviews
- Access detailed movie information

The application uses MongoDB Atlas as its cloud database and implements asynchronous operations for optimal performance.

---

## ✨ Features

### 1. **Intelligent Movie Search**
- Hybrid search algorithm combining:
  - Title matching
  - Director name matching
  - Cast member matching
- Weighted ranking system considering:
  - Text similarity (50%)
  - Movie rating (30%)
  - Popularity/watch count (20%)
- Configurable search parameters
- Returns top 20 results by default (customizable)

### 2. **User Watch History**
- Track what users have watched
- Record watch duration
- Timestamp tracking
- Join with movie data for detailed history

### 3. **Movie Reviews System**
- User-submitted reviews with ratings
- Text comments
- Timestamp tracking
- User attribution

### 4. **Async Architecture**
- Non-blocking I/O operations
- Efficient database queries
- Fast response times
- Scalable design

---

## 🛠 Technology Stack

### Backend Framework
- **FastAPI** - Modern, fast web framework for building APIs
- **Uvicorn** - ASGI server for running FastAPI applications

### Database
- **MongoDB Atlas** - Cloud-hosted NoSQL database
- **Motor** - Async MongoDB driver for Python

### Data Validation
- **Pydantic** - Data validation using Python type annotations
- Email validation support

### Additional Libraries
- **python-dotenv** - Environment variable management
- **python-multipart** - File upload support
- **bson** - MongoDB data types

---

## 📁 Project Structure

```
ADB/
│
├── .env                          # Environment variables (credentials)
├── requirements.txt              # Python dependencies
├── README.md                     # Project documentation
├── import_data.py               # Script to import JSON data to MongoDB
│
├── data/                         # JSON data files
│   ├── movies.json              # Movie catalog (25 movies)
│   ├── users.json               # User accounts (25 users)
│   ├── reviews.json             # Movie reviews (25 reviews)
│   └── watch_history.json       # User watch history (25 records)
│
└── src/                          # Source code directory
    ├── __init__.py              # Package initializer
    ├── main.py                  # Application entry point
    ├── database.py              # Database connection management
    ├── models.py                # Pydantic data models
    └── routes.py                # API endpoint definitions
```

### File Descriptions

#### **Root Directory**

- **`.env`**: Contains sensitive configuration like MongoDB connection string and database name
- **`requirements.txt`**: Lists all Python package dependencies
- **`import_data.py`**: Utility script to populate MongoDB with initial data from JSON files

#### **data/ Directory**

Contains JSON files with sample data:

- **`movies.json`**: 25 movie records with titles, release years, genres, cast, directors, ratings
- **`users.json`**: 25 user accounts with names, emails, subscription types
- **`reviews.json`**: 25 movie reviews with ratings, text comments, user references
- **`watch_history.json`**: 25 watch history records tracking user viewing activity

#### **src/ Directory**

Application source code:

- **`main.py`**: FastAPI application initialization, router registration, startup/shutdown events
- **`database.py`**: MongoDB connection logic, database client management
- **`models.py`**: Pydantic models for data validation and serialization
- **`routes.py`**: API endpoint implementations and business logic

---

## 📦 Prerequisites

Before running this project, ensure you have:

1. **Python 3.8+** installed
   ```bash
   python --version
   ```

2. **MongoDB Atlas Account** with a cluster set up
   - Create account at [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
   - Create a cluster
   - Get connection string

3. **Git** (optional, for version control)

4. **Virtual Environment** (recommended)

---

## 🚀 Installation

### Step 1: Clone or Download the Project

```bash
cd C:\Users\Dell\Downloads\ADB
```

### Step 2: Create Virtual Environment (Recommended)

```powershell
# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```powershell
pip install -r requirements.txt
```

This will install:
- fastapi
- uvicorn[standard]
- motor
- pydantic[email]
- python-dotenv
- python-multipart
- bson

---

## ⚙️ Configuration

### Environment Variables

Create or update the `.env` file in the root directory:

```env
MONGO_URI=mongodb+srv://umar_nawaz:qaz123wsx@cluster0.qidbrfr.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0
DB_NAME=sample_mflix
```

**Configuration Parameters:**

- **`MONGO_URI`**: MongoDB Atlas connection string
  - Format: `mongodb+srv://username:password@cluster.mongodb.net/?options`
  - Includes authentication credentials
  - Connection options (retryWrites, etc.)

- **`DB_NAME`**: Database name to use
  - Default: `sample_mflix`
  - Change to your custom database name if needed

### Security Note

⚠️ **Never commit `.env` file to version control!** Add it to `.gitignore`:

```
.env
__pycache__/
*.pyc
venv/
```

---

## 💾 Database Schema

### Collections

#### **1. movies**

Stores movie information:

```json
{
  "_id": ObjectId("..."),
  "title": "The Shawshank Redemption",
  "release_year": 1994,
  "genres": ["Drama", "Crime"],
  "director": "Frank Darabont",
  "cast": [
    {"name": "Tim Robbins", "role": "Andy Dufresne"},
    {"name": "Morgan Freeman", "role": "Ellis Boyd 'Red' Redding"}
  ],
  "avg_rating": 9.3,
  "watch_count": 1500
}
```

**Fields:**
- `_id`: Unique identifier
- `title`: Movie title (string)
- `release_year`: Year released (integer)
- `genres`: Array of genre strings
- `director`: Director name (string)
- `cast`: Array of objects with actor name and role
- `avg_rating`: Average rating 0-10 (float)
- `watch_count`: Number of times watched (integer)

#### **2. users**

Stores user account information:

```json
{
  "_id": ObjectId("..."),
  "name": "John Doe",
  "email": "john.doe@example.com",
  "subscription_type": "premium"
}
```

**Fields:**
- `_id`: Unique identifier
- `name`: User's full name
- `email`: Email address (validated)
- `subscription_type`: "free", "basic", or "premium"

#### **3. reviews**

Stores user reviews of movies:

```json
{
  "_id": ObjectId("..."),
  "user_id": ObjectId("..."),
  "movie_id": ObjectId("..."),
  "rating": 9,
  "text": "An absolute masterpiece!",
  "created_at": ISODate("2024-01-15T10:30:00Z")
}
```

**Fields:**
- `_id`: Unique identifier
- `user_id`: Reference to users collection
- `movie_id`: Reference to movies collection
- `rating`: Rating 1-10 (integer)
- `text`: Review text (string)
- `created_at`: Timestamp of review creation

#### **4. watch_history**

Tracks user viewing activity:

```json
{
  "_id": ObjectId("..."),
  "user_id": ObjectId("..."),
  "movie_id": ObjectId("..."),
  "timestamp": ISODate("2024-01-20T20:15:00Z"),
  "watch_duration_seconds": 8400
}
```

**Fields:**
- `_id`: Unique identifier
- `user_id`: Reference to users collection
- `movie_id`: Reference to movies collection
- `timestamp`: When movie was watched
- `watch_duration_seconds`: Duration watched in seconds

---

## 🔌 API Endpoints

### Base URL

```
http://127.0.0.1:8000
```

### Interactive Documentation

FastAPI provides automatic interactive API documentation:

- **Swagger UI**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc

---

### 1. Movie Search

**Endpoint:** `GET /movies/search`

**Description:** Search for movies using hybrid search algorithm with weighted ranking.

**Query Parameters:**

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| query | string | Yes | - | Search term (title, director, or cast) |
| limit | integer | No | 20 | Maximum number of results |
| similarity_weight | float | No | 0.5 | Weight for text similarity (0-1) |
| rating_weight | float | No | 0.3 | Weight for movie rating (0-1) |
| popularity_weight | float | No | 0.2 | Weight for popularity (0-1) |

**Example Request:**

```bash
GET http://127.0.0.1:8000/movies/search?query=inception&limit=10
```

**Example Response:**

```json
[
  {
    "id": "507f1f77bcf86cd799439011",
    "title": "Inception",
    "release_year": 2010,
    "genres": ["Action", "Sci-Fi", "Thriller"],
    "director": "Christopher Nolan",
    "avg_rating": 8.8,
    "watch_count": 2500
  }
]
```

**Response Fields:**
- `id`: Movie unique identifier (string)
- `title`: Movie title
- `release_year`: Year released
- `genres`: Array of genres
- `director`: Director name
- `avg_rating`: Average rating (0-10)
- `watch_count`: View count

---

### 2. User Watch History

**Endpoint:** `GET /users/{user_id}/history`

**Description:** Retrieve watch history for a specific user.

**Path Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| user_id | string | Yes | User's ObjectId |

**Query Parameters:**

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| limit | integer | No | 50 | Maximum number of records |

**Example Request:**

```bash
GET http://127.0.0.1:8000/users/507f1f77bcf86cd799439011/history?limit=10
```

**Example Response:**

```json
[
  {
    "movie_id": "507f1f77bcf86cd799439012",
    "movie_title": "The Matrix",
    "timestamp": "2024-01-20T20:15:00Z",
    "watch_duration_seconds": 8100
  }
]
```

**Response Fields:**
- `movie_id`: Movie identifier
- `movie_title`: Movie title
- `timestamp`: When movie was watched
- `watch_duration_seconds`: Duration watched

---

### 3. Movie Reviews

**Endpoint:** `GET /movies/{movie_id}/reviews`

**Description:** Get all reviews for a specific movie.

**Path Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| movie_id | string | Yes | Movie's ObjectId |

**Query Parameters:**

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| limit | integer | No | 100 | Maximum number of reviews |

**Example Request:**

```bash
GET http://127.0.0.1:8000/movies/507f1f77bcf86cd799439012/reviews?limit=20
```

**Example Response:**

```json
[
  {
    "_id": "507f1f77bcf86cd799439013",
    "user_id": "507f1f77bcf86cd799439011",
    "user_name": "John Doe",
    "rating": 9,
    "text": "Mind-blowing movie! A must watch.",
    "created_at": "2024-01-15T10:30:00Z"
  }
]
```

**Response Fields:**
- `_id`: Review identifier
- `user_id`: User who wrote review
- `user_name`: User's name
- `rating`: Rating given (1-10)
- `text`: Review text
- `created_at`: When review was created

---

## 🏃 Running the Application

### Method 1: Using Python Module (Recommended)

```powershell
# Make sure you're in the project directory
cd C:\Users\Dell\Downloads\ADB

# Run the application
python -m src.main
```

### Method 2: Direct Execution

```powershell
python src/main.py
```

### Expected Output

```
INFO:     Will watch for changes in these directories: ['C:\\Users\\Dell\\Downloads\\ADB']
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [12345] using WatchFiles
INFO:     Started server process [67890]
INFO:     Waiting for application startup.
Connecting to MongoDB at mongodb+srv://umar_nawaz:***@cluster0.qidbrfr.mongodb.net/... (database: sample_mflix)...
Successfully connected to MongoDB! Database: sample_mflix
Available collections: movies, users, reviews, watch_history
INFO:     Application startup complete.
```

### Access Points

Once running:

- **API Base**: http://127.0.0.1:8000
- **Interactive Docs**: http://127.0.0.1:8000/docs
- **Alternative Docs**: http://127.0.0.1:8000/redoc

### Stopping the Server

Press `CTRL+C` in the terminal to gracefully shut down the server.

---

## 🧪 Testing

### Using Swagger UI (Recommended)

1. Navigate to http://127.0.0.1:8000/docs
2. Click on any endpoint to expand
3. Click "Try it out"
4. Fill in parameters
5. Click "Execute"
6. View response

### Using Browser

Simple GET requests can be tested in browser:

```
http://127.0.0.1:8000/movies/search?query=matrix
```

### Using cURL

```bash
# Movie search
curl "http://127.0.0.1:8000/movies/search?query=matrix&limit=5"

# User history
curl "http://127.0.0.1:8000/users/507f1f77bcf86cd799439011/history"

# Movie reviews
curl "http://127.0.0.1:8000/movies/507f1f77bcf86cd799439012/reviews"
```

### Using Python Requests

```python
import requests

# Movie search
response = requests.get(
    "http://127.0.0.1:8000/movies/search",
    params={"query": "inception", "limit": 5}
)
print(response.json())
```

---

## 📥 Data Import

### Importing Sample Data

The project includes an `import_data.py` script to populate MongoDB with sample data.

**Step 1: Ensure Data Files Exist**

Check that these files are in the `data/` directory:
- `movies.json` (25 movies)
- `users.json` (25 users)
- `reviews.json` (25 reviews)
- `watch_history.json` (25 watch history records)

**Step 2: Run Import Script**

```powershell
python import_data.py
```

**Expected Output:**

```
Starting data import...
Connecting to MongoDB...
Connected successfully!

Importing movies...
Successfully imported 25 movies

Importing users...
Successfully imported 25 users

Importing reviews...
Successfully imported 25 reviews

Importing watch_history...
Successfully imported 25 watch_history records

Data import completed successfully!
```

**What the Script Does:**

1. Connects to MongoDB Atlas using credentials from `.env`
2. Drops existing collections (if they exist) for clean import
3. Reads JSON data files
4. Converts string IDs to MongoDB ObjectIds
5. Inserts documents into respective collections
6. Validates all references between collections

### Manual Data Import (MongoDB Compass)

Alternatively, use MongoDB Compass GUI:

1. Download [MongoDB Compass](https://www.mongodb.com/products/compass)
2. Connect using your connection string
3. Select database
4. For each collection, click "ADD DATA" → "Import File"
5. Select corresponding JSON file
6. Click "Import"

---

## 🔧 Troubleshooting

### Common Issues

#### 1. **Connection Refused Error**

```
Failed to connect to MongoDB: connection refused
```

**Solution:**
- Check MongoDB Atlas cluster is running
- Verify connection string in `.env`
- Check IP whitelist in MongoDB Atlas (allow your IP or use 0.0.0.0/0)
- Ensure network firewall isn't blocking connections

#### 2. **Module Not Found Error**

```
ModuleNotFoundError: No module named 'fastapi'
```

**Solution:**
```powershell
pip install -r requirements.txt
```

#### 3. **Empty API Results**

```
GET /movies/search?query=test returns []
```

**Solution:**
- Run `python import_data.py` to populate database
- Check database name in `.env` matches your MongoDB database
- Verify collections exist in MongoDB

#### 4. **Port Already in Use**

```
ERROR: [Errno 10048] error while attempting to bind on address ('127.0.0.1', 8000)
```

**Solution:**
```powershell
# Find process using port 8000
netstat -ano | findstr :8000

# Kill the process (replace PID with actual process ID)
taskkill /PID <PID> /F

# Or use different port in main.py
uvicorn.run("src.main:app", host="127.0.0.1", port=8001, reload=True)
```

#### 5. **Authentication Failed**

```
Authentication failed: bad auth
```

**Solution:**
- Verify username and password in connection string
- Check user has correct database permissions in MongoDB Atlas
- Ensure special characters in password are URL-encoded

#### 6. **Pydantic Validation Warnings**

```
UserWarning: Valid config keys have changed in V2
```

**Solution:**
This is a deprecation warning. Update `models.py`:

```python
class Config:
    populate_by_name = True  # Instead of allow_population_by_field_name
```

---

## 📚 Additional Resources

### Documentation Links

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [MongoDB Motor Documentation](https://motor.readthedocs.io/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [MongoDB Atlas Documentation](https://www.mongodb.com/docs/atlas/)

### Learning Resources

- [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/)
- [MongoDB University](https://university.mongodb.com/)
- [Python Async/Await](https://docs.python.org/3/library/asyncio.html)

---

## 🔐 Security Best Practices

1. **Environment Variables**: Never commit `.env` to version control
2. **Password Strength**: Use strong passwords for MongoDB
3. **IP Whitelisting**: Restrict MongoDB access to specific IPs
4. **Input Validation**: Always validate user inputs (Pydantic handles this)
5. **Rate Limiting**: Consider adding rate limiting for production
6. **HTTPS**: Use HTTPS in production environments
7. **CORS**: Configure CORS properly for frontend integration

---

## 🚀 Deployment Considerations

### For Production Deployment

1. **Use Environment-Specific Configs**
   - Separate `.env` files for dev/staging/production
   - Use environment variable injection in cloud platforms

2. **Database Indexes**
   ```javascript
   // In MongoDB, create indexes for better performance
   db.movies.createIndex({ title: "text", director: "text" })
   db.reviews.createIndex({ movie_id: 1, created_at: -1 })
   db.watch_history.createIndex({ user_id: 1, timestamp: -1 })
   ```

3. **Production ASGI Server**
   - Use Gunicorn with Uvicorn workers
   ```bash
   gunicorn src.main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker
   ```

4. **Monitoring**
   - Add logging
   - Use monitoring tools (New Relic, DataDog)
   - Track API performance

5. **Containerization**
   - Create Dockerfile for easy deployment
   - Use Docker Compose for local development

---

## 👥 Contributing

To contribute to this project:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 👤 Author

**Umar Nawaz**
- MongoDB Atlas: cluster0.qidbrfr.mongodb.net

---

## 🙏 Acknowledgments

- FastAPI for the excellent web framework
- MongoDB for the robust database solution
- The Python community for amazing libraries

---

## 📞 Support

If you encounter any issues:

1. Check the [Troubleshooting](#troubleshooting) section
2. Review the MongoDB Atlas connection settings
3. Verify all dependencies are installed
4. Check the server logs for error messages

---

**Last Updated:** October 24, 2025

**Version:** 1.0.0