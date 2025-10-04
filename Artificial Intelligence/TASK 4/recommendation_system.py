import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# 1. Sample Dataset
movies = pd.DataFrame({
    'MovieID': [1, 2, 3, 4, 5, 6, 7],
    'Title': [
        'Inception', 'Interstellar', 'The Dark Knight',
        'Avengers', 'Iron Man', 'Titanic', 'La La Land'
    ],
    'Genre': [
        'Sci-Fi Thriller', 'Sci-Fi Adventure', 'Action Crime',
        'Action Superhero', 'Action Superhero', 'Romance Drama', 'Romance Musical'
    ],
    'Description': [
        'A thief enters dreams to steal secrets',
        'A team travels through wormholes to save humanity',
        'Batman fights crime in Gotham',
        'Superheroes unite to save the world',
        'A billionaire builds an iron suit to fight crime',
        'Two lovers meet on a doomed ship',
        'An actress and musician chase dreams in Los Angeles'
    ]
})

ratings = pd.DataFrame({
    'UserID': [1, 1, 2, 2, 3, 3, 4],
    'MovieID': [1, 2, 2, 3, 3, 4, 5],
    'Rating': [5, 4, 5, 3, 4, 5, 4]
})

# 2. Content-Based Filtering
def content_recommend(movie_title, top_n=3):
    tfidf = TfidfVectorizer(stop_words="english")
    tfidf_matrix = tfidf.fit_transform(movies['Genre'] + " " + movies['Description'])
    
    cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)
    indices = pd.Series(movies.index, index=movies['Title'])
    
    if movie_title not in indices:
        return ["Movie not found!"]
    
    idx = indices[movie_title]
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1:top_n+1]
    
    return movies['Title'].iloc[[i[0] for i in sim_scores]].tolist()

# 3. Collaborative Filtering
def collaborative_recommend(user_id, top_n=3):
    user_movie_matrix = ratings.pivot_table(index='UserID', columns='MovieID', values='Rating')
    user_movie_matrix = user_movie_matrix.fillna(0)
    
    sim_matrix = cosine_similarity(user_movie_matrix)
    user_sim = sim_matrix[user_id-1]  # adjust for 0-index
    
    similar_users = list(enumerate(user_sim))
    similar_users = sorted(similar_users, key=lambda x: x[1], reverse=True)
    
    scores = {}
    for u, score in similar_users[1:]:
        watched = ratings[ratings['UserID'] == u+1]
        for _, row in watched.iterrows():
            scores[row['MovieID']] = scores.get(row['MovieID'], 0) + row['Rating'] * score
    
    sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    top_movies = [movies[movies['MovieID'] == mid]['Title'].values[0] for mid, _ in sorted_scores[:top_n]]
    return top_movies

# 4. Hybrid Recommendation
def hybrid_recommend(user_id, movie_title, top_n=3):
    content_based = content_recommend(movie_title, top_n=top_n*2)
    collaborative_based = collaborative_recommend(user_id, top_n=top_n*2)
    
    # Merge results and remove duplicates
    hybrid = list(dict.fromkeys(content_based + collaborative_based))
    return hybrid[:top_n]

# 5. Example Usage
print("🎬 Content-based (like Inception):", content_recommend("Inception"))
print("🤝 Collaborative (for User 2):", collaborative_recommend(2))
print("⚡ Hybrid (User 2 + Inception):", hybrid_recommend(2, "Inception"))
