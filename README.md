# 🔍 DevSearch Pro (Information Retrieval System)

**DevSearch Pro** is a semantic search engine built for developers. Unlike a simple keyword search (Ctrl+F), this engine uses **TF-IDF (Term Frequency–Inverse Document Frequency)** and **Cosine Similarity** to understand the *importance* of words, allowing it to retrieve relevant coding questions and answers even for complex error messages.

This project demonstrates how to build an information retrieval system from scratch using **Python**, **Scikit-Learn**, and **Streamlit**.

---

## 🚀 Features

### 🔁 Dual Modes
- 🟢 **Live Modern Data:** Fetches real-time discussions on AWS, Cloudflare, React, AI, and more via the **StackExchange API**.
- 🟠 **Offline Archive:** Searches through a local database of **50,000+ classic Stack Overflow questions** (2008–2016).

### 🧠 Semantic Ranking
- Uses **TF-IDF Vectorization** to weigh the importance of words.
- Applies **Cosine Similarity** to rank documents based on semantic relevance.

### ⚡ Instant Solutions
- Displays the **top-rated answer** alongside the question.
- Expandable UI to view full solutions and code snippets.

### 🎛️ Pro Dashboard
- Dark-themed, responsive interface built with Streamlit.
- Real-time indexing statistics and quick-search demos.

---

## 🛠️ Tech Stack
- **Language:** Python 3.10+
- **Frontend:** Streamlit
- **Machine Learning:** Scikit-Learn (TF-IDF Vectorizer, Cosine Similarity)
- **Data Processing:** Pandas, NumPy
- **API:** StackExchange API (Requests)

---

## ⚙️ Installation

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/devsearch-pro.git
cd devsearch-pro
2. Install Dependencies
bash
Copy code
pip install -r requirements.txt
📊 Data Setup
Before running the app, you must build the Knowledge Base. Choose one of the following options.

🟢 Option A: Modern Live Data (Recommended)
Fetches the latest trending Stack Overflow questions (2024–2025) related to AWS, AI, React, etc.

bash
Copy code
python fetch_modern.py
🟠 Option B: Offline Archive (Big Data Mode)
Uses historical Stack Overflow data for large-scale testing.

Download Questions.csv and Answers.csv from the StackSample dataset on Kaggle.

Place both files in the project root directory.

Run the ETL builder script:

bash
Copy code
python setup.py
▶️ Usage
Once the data is ready, launch the search engine:

bash
Copy code
streamlit run app.py
Open your browser and navigate to:
http://localhost:8501

Usage Tips:

Toggle between Live Modern Data and Offline Archive using the sidebar.

Click on any result card to expand and view the full question and accepted solution.

🧠 How It Works (The Math)
1. Preprocessing
Reads raw text from questions and answers.

Removes HTML tags, stop words, and irrelevant symbols.

2. Vectorization (TF-IDF)
Converts each document into a numerical vector.

Rare and technical terms (e.g., SegFault, Kubernetes) receive higher weights than common words.

3. Cosine Similarity
Converts the user query into a vector.

Computes similarity between the query and all documents.

Score 1.0 → Perfect match

Score 0.0 → No semantic relation

📂 Project Structure
plaintext
Copy code
devsearch-pro/
├── app.py              # Streamlit frontend
├── search_engine.py    # TF-IDF & cosine similarity logic
├── setup.py            # Offline archive ETL (Big Data)
├── fetch_live_data.py     # Live StackExchange API ETL
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation