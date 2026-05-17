# Imports: brings in libraries for HTTP requests, CLI arguments, environment variables
import requests
import argparse
import os
from dotenv import load_dotenv

# Loads the .env file and grabs the API token
load_dotenv()
token = os.getenv("TMDB_TOKEN")

# Maps user input to TMDB's expected endpoint names
ENDPOINTS = {
    "playing": "now_playing",
    "popular": "popular",
    "top": "top_rated",
    "upcoming": "upcoming"
}

# Fetches movies from TMDB API based on the type provided
def fetch_movies(type):
    endpoint = ENDPOINTS[type]
    url = f"https://api.themoviedb.org/3/movie/{endpoint}"
    
    headers = {
        "Authorization": f"Bearer {token}"
    }
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.json()["results"]
    except requests.exceptions.ConnectionError:
        print("Error: No internet connection")
    except requests.exceptions.HTTPError as e:
        print(f"Error: API request failed - {e}")

# Displays the movies in a readable format in the terminal
def display_movies(movies):
    for index, movie in enumerate(movies, 1):
        print(f"{index}. {movie['title']}")
        print(f"   Release Date: {movie['release_date']}")
        print(f"   Rating: {movie['vote_average']}/10")
        print(f"   Overview: {movie['overview']}")
        print("-" * 50)

# Entry point: parses the --type argument and runs the app
def main():
    parser = argparse.ArgumentParser(description="TMDB CLI Tool")
    parser.add_argument("--type", choices=ENDPOINTS.keys(), required=True, help="Type of movies to fetch")
    args = parser.parse_args()

    movies = fetch_movies(args.type)
    if movies:
        display_movies(movies)

if __name__ == "__main__":
    main()