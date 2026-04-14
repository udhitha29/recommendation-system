# 🎯 AI-Based Personalized Ad & Content Recommendation System

## 📌 Overview
This project is an intelligent recommendation system that suggests personalized ads, reels, or content based on user interests and behavior. It uses machine learning and natural language processing techniques to analyze user input and provide relevant recommendations.

---

## 🚀 Features
- 🔍 Personalized content recommendation
- 🧠 Hybrid filtering approach (Content-Based + Scoring)
- 📊 Uses user engagement data (watch time, clicks)
- 💬 Accepts real-time user input
- 🌐 Interactive web interface using Streamlit

---

## 🧰 Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- TF-IDF (NLP)
- Cosine Similarity
- Streamlit

---

## ⚙️ How It Works
1. User enters interest (e.g., "fashion shoes")
2. Text is converted into vectors using TF-IDF
3. Cosine similarity is calculated with existing data
4. A scoring system combines:
   - Similarity score
   - Watch time
   - Clicks
5. Top relevant content is recommended

---

## 📊 Dataset
The dataset contains:
- User search history
- Categories
- Watch time
- Click data

---

## ▶️ How to Run

1. Install dependencies:
```bash
pip install pandas numpy scikit-learn matplotlib streamlit
2.Run the app:
streamlit run app.py
3.Open browser:
http://localhost:8501
