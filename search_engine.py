import pandas as pd
import pickle
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class SearchEngine:
    def __init__(self, use_modern=False):
        # Choose which file to load
        if use_modern:
            self.data_file = 'modern_data.pkl'
        else:
            self.data_file = 'search_ready_data.pkl'
            
        self.vector_file = 'tfidf_vectorizer.pkl'
        self.vectorizer = None
        self.tfidf_matrix = None
        self.db = None

    def load_model(self):
        if not os.path.exists(self.data_file):
            raise FileNotFoundError(f"❌ Data file '{self.data_file}' not found. Run setup.py or fetch_modern.py first!")

        # print(f"⚡ Loading {self.data_file}...")
        self.db = pd.read_pickle(self.data_file)
        
        # Build Index (TF-IDF)
        # We rebuild it in memory each time for simplicity when switching datasets
        # print("⚙️ Indexing data...")
        self.db['Search_Text'] = self.db['Title'] + " " + self.db['Question_Body']
        self.db['Search_Text'] = self.db['Search_Text'].fillna("")
        
        self.vectorizer = TfidfVectorizer(stop_words='english', max_features=25000)
        self.tfidf_matrix = self.vectorizer.fit_transform(self.db['Search_Text'].astype(str))
        # print("✅ Ready.")

    def search(self, query, top_k=5):
        if self.vectorizer is None:
            self.load_model()

        query_vec = self.vectorizer.transform([query])
        similarity_scores = cosine_similarity(query_vec, self.tfidf_matrix).flatten()
        top_indices = similarity_scores.argsort()[-top_k:][::-1]
        
        results = []
        for idx in top_indices:
            score = similarity_scores[idx]
            if score > 0.1:
                results.append({
                    'title': self.db.iloc[idx]['Title'],
                    'question': self.db.iloc[idx]['Question_Body'],
                    'answer': self.db.iloc[idx]['Answer_Body'],
                    'score': score
                })
        return results