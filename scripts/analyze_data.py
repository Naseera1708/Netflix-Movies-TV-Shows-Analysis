import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/processed/cleaned_netflix.csv")

# Movie and TV Show distribution
print("\nCONTENT TYPE DISTRIBUTION:")
print(df["type"].value_counts())

# Most common genres
print("\nTOP 10 GENRES:")
genres = df["listed_in"].str.split(",").explode().str.strip()
print(genres.value_counts().head(10))

# Content by release year
print("\nTOP 10 RELEASE YEARS:")
print(df["release_year"].value_counts().head(10))

# Top 10 countries
print("\nTOP 10 COUNTRIES:")
countries = df["country"].str.split(",").explode().str.strip()
countries = countries[countries != "Unknown"]
print(countries.value_counts().head(10))

# Movie duration analysis
movies = df[df["type"] == "Movie"].copy()
movie_duration = pd.to_numeric(
    movies["duration"].str.extract(r"(\d+)")[0],
    errors="coerce"
)
print("\nAVERAGE MOVIE DURATION:")
print(movie_duration.mean(), "minutes")

# TV Show season analysis
tv_shows = df[df["type"] == "TV Show"].copy()
seasons = pd.to_numeric(
    tv_shows["duration"].str.extract(r"(\d+)")[0],
    errors="coerce"
)
print("\nTV SHOW SEASON DISTRIBUTION:")
print(seasons.value_counts().sort_index())