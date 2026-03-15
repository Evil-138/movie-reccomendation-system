import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
movies = pd.read_csv("movies_550_messy_dataset.csv")

# Clean column names
movies.columns = movies.columns.str.strip().str.lower()

# Fill missing genres
movies["genres"] = movies["genres"].fillna("")

# Remove extra spaces in titles
movies["title"] = movies["title"].str.strip()

# Convert genres to vectors
vectorizer = CountVectorizer(token_pattern=r"[^|, ]+")
genre_matrix = vectorizer.fit_transform(movies["genres"])

# Compute cosine similarity
similarity = cosine_similarity(genre_matrix)

# Recommendation function
def recommend(movie_title):

    movie_title = movie_title.strip()

    if movie_title not in movies["title"].values:
        return

    movie_index = movies[movies["title"] == movie_title].index[0]

    similarity_scores = list(enumerate(similarity[movie_index]))

    sorted_scores = sorted(similarity_scores, key=lambda x: x[1], reverse=True)

    top_movies = sorted_scores[1:6]

    print("\nTop 5 Recommended Movies:\n")

    for i in top_movies:
        print(movies.iloc[i[0]].title)

# User input
movie_name = input("Enter a movie name: ")

recommend(movie_name)