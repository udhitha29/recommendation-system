import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
data = pd.read_csv("data.csv")

# Combine features
data["combined"] = data["search"] + " " + data["category"]

# TF-IDF
tfidf = TfidfVectorizer()
matrix = tfidf.fit_transform(data["combined"])

# Similarity
similarity = cosine_similarity(matrix)

# Recommendation function
def recommend(user_input):
    # Convert input to vector
    input_vec = tfidf.transform([user_input])
    
    # Compute similarity with dataset
    sim_scores = cosine_similarity(input_vec, matrix)[0]
    
    results = []
    
    for i in range(len(data)):
        score = (sim_scores[i] * 0.6) + (data["watch_time"][i] * 0.2) + (data["clicks"][i] * 0.2)
        results.append((i, score))
    
    # Sort results
    results = sorted(results, key=lambda x: x[1], reverse=True)
    
    recommendations = []
    
    for i in results[:3]:
        recommendations.append(data.iloc[i[0]]["search"] + " (" + data.iloc[i[0]]["category"] + ")")
    
    return recommendations