import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("TMDB_API_KEY")
BASE_URL = "https://api.themoviedb.org/3"

movies = []

for page in range(1, 6):
    url = f"{BASE_URL}/movie/popular"
    params = {"api_key": API_KEY, "language": "en-US", "page": page}
    response = requests.get(url, params=params)
    results = response.json().get("results", [])
    movies.extend(results)

print(f"Fetched {len(movies)} movies\n")
for i, movie in enumerate(movies[:10], 1):
    print(f"{i}. {movie['title']} | Rating: {movie['vote_average']}")
