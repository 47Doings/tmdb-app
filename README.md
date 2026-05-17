# TMDB CLI Tool

A simple command line tool to fetch and display movies from The Movie Database (TMDB).

## Requirements

- Python 3.14.2
- A TMDB account and API token

## Installation

1. Clone the repository
2. Install dependencies:
   pip install -r requirements.txt

3. Create a .env file in the root folder and add your TMDB token:
   TMDB_TOKEN=your_token_here

## Usage

Run the tool with the --type flag:

    python main.py --type "popular"
    python main.py --type "top"
    python main.py --type "playing"
    python main.py --type "upcoming"

## Movie Types

- popular   — Most popular movies right now
- top       — Top rated movies of all time
- playing   — Movies currently in theaters
- upcoming  — Movies coming soon

## Error Handling

The tool handles the following errors:
- No internet connection
- Invalid API token
- Invalid movie type