import pandas as pd

# Load dataset
movies = pd.read_csv("movies_550_messy_dataset.csv")

# Clean data
movies.columns = movies.columns.str.strip().str.lower()
movies["genres"] = movies["genres"].fillna("").str.lower()
movies["title"] = movies["title"].str.strip()

# ⚠️ change this if needed
movies["rating"] = pd.to_numeric(movies["rating"], errors="coerce")

movies = movies.dropna(subset=["rating"])

# 🔥 Recommendation function
def recommend(genre, min_rating):
    genre = genre.lower()

    filtered = movies[movies["genres"].str.contains(genre)]
    filtered = filtered[filtered["rating"] >= min_rating]

    filtered = filtered.sort_values(by="rating", ascending=False)

    top = filtered.head(10)

    if top.empty:
        print("❌ No movies found")
        return

    print(f"\n🎬 Top Movies for {genre} (Rating ≥ {min_rating}):\n")

    for _, row in top.iterrows():
        print(f"⭐ {row['title']} | Rating: {row['rating']}")

# 🔥 USER INPUT
while True:
    genre = input("\nEnter Genre (or exit): ")

    if genre.lower() == "exit":
        break

    rating = float(input("Enter minimum rating: "))

    recommend(genre, rating)