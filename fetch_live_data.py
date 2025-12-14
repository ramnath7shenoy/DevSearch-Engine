import requests
import pandas as pd
import time
import os

# --- CONFIGURATION ---
OUTPUT_FILE = 'modern_data.pkl'

# The "Mega List" of Modern Tech Tags
# This covers almost every major area of software development in 2025
TAGS = [
    # ☁️ Cloud & DevOps
    "aws", "azure", "google-cloud-platform", "docker", "kubernetes", 
    "terraform", "cloudflare", "vercel", "nginx", "jenkins", "github-actions",

    # 🌐 Web Development (Frontend & Backend)
    "reactjs", "next.js", "vue.js", "angular", "typescript", "tailwind-css", 
    "node.js", "django", "fastapi", "flask", "spring-boot", "asp.net-core",
    "graphql", "websocket", "selenium",

    # 🧠 AI, Data Science & ML
    "openai", "chatgpt-api", "langchain", "pytorch", "tensorflow", "keras",
    "pandas", "numpy", "matplotlib", "scikit-learn", "huggingface-transformers",
    "computer-vision", "nlp",

    # 📱 Mobile App Development
    "flutter", "react-native", "swiftui", "jetpack-compose", "ios", "android",
    "kotlin", "swift", "dart",

    # 💾 Databases
    "postgresql", "mongodb", "mysql", "redis", "elasticsearch", "firebase", 
    "sqlite", "sqlalchemy",

    # 💻 Core Languages & Tools
    "python", "rust", "go", "javascript", "c++", "java", "c#", "php", 
    "git", "linux", "bash", "powershell"
]

def fetch_live():
    print(f"🚀 Starting Live Fetch for {len(TAGS)} topics...")
    print("   (This might take 2-3 minutes due to API rate limits)")
    
    all_posts = []
    
    for index, tag in enumerate(TAGS):
        print(f"   [{index+1}/{len(TAGS)}] Scanning StackOverflow for tag: '{tag}'...")
        
        # StackExchange API URL
        url = "https://api.stackexchange.com/2.3/questions"
        
        params = {
            "order": "desc",
            "sort": "votes",       # Get high-quality questions (change to 'creation' for newest)
            "tagged": tag,
            "site": "stackoverflow",
            "pagesize": 50,        # Fetch 50 questions per tag
            "filter": "withbody"   # REQUIRED: Fetches the actual question text
        }
        
        try:
            response = requests.get(url, params=params)
            
            # Check if we hit the rate limit (throttle violation)
            if response.status_code == 429:
                print("   ⚠️ Rate limit hit. Sleeping for 10 seconds...")
                time.sleep(10)
                continue
                
            data = response.json()
            
            if 'items' in data:
                for item in data['items']:
                    # Clean up the data for our Search Engine
                    all_posts.append({
                        'Title': item['title'],
                        'Question_Body': item['body'],
                        # We create a clickable link for the answer since we can't fetch all answers via this specific API call easily
                        'Answer_Body': f"""
                            <p><i>(This is live data. Click below to see the full community discussion.)</i></p>
                            <p><b><a href='{item['link']}' target='_blank'>➡️ View Solved Answer on StackOverflow</a></b></p>
                        """,
                        'Score': item['score'],
                        'Tag': tag
                    })
            else:
                print(f"   ⚠️ No data returned for {tag}")
                
        except Exception as e:
            print(f"   ❌ Error fetching {tag}: {e}")
            
        # IMPORTANT: Sleep to prevent getting banned by StackOverflow API
        time.sleep(1.5)

    # Convert to DataFrame
    df = pd.DataFrame(all_posts)
    
    # Remove duplicates (some questions have multiple tags, e.g., 'python' AND 'pandas')
    initial_count = len(df)
    df = df.drop_duplicates(subset=['Title'])
    print(f"   🧹 Removed {initial_count - len(df)} duplicate questions.")

    # Save to Pickle
    df.to_pickle(OUTPUT_FILE)
    print("-" * 50)
    print(f"✅ SUCCESS! Saved {len(df)} modern questions to '{OUTPUT_FILE}'")
    print("👉 Now run 'streamlit run app.py' and switch to 'Live Modern Data' in the sidebar.")

if __name__ == "__main__":
    fetch_live()