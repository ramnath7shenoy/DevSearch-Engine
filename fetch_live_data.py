import requests
import pandas as pd
import time
from datetime import datetime

# --- CONFIGURATION ---
OUTPUT_FILE = 'modern_data.pkl'

# The "Mega List" of Modern Tech Tags (68 Tags)
TAGS = [
    # ☁️ Cloud & DevOps (11)
    "aws", "azure", "google-cloud-platform", "docker", "kubernetes", 
    "terraform", "cloudflare", "vercel", "nginx", "jenkins", "github-actions",

    # 🌐 Web Development (15)
    "reactjs", "next.js", "vue.js", "angular", "typescript", "tailwind-css", 
    "node.js", "django", "fastapi", "flask", "spring-boot", "asp.net-core",
    "graphql", "websocket", "selenium",

    # 🧠 AI, Data Science & ML (13)
    "openai", "chatgpt-api", "langchain", "pytorch", "tensorflow", "keras",
    "pandas", "numpy", "matplotlib", "scikit-learn", "huggingface-transformers",
    "computer-vision", "nlp",

    # 📱 Mobile App Development (9)
    "flutter", "react-native", "swiftui", "jetpack-compose", "ios", "android",
    "kotlin", "swift", "dart",

    # 💾 Databases (8)
    "postgresql", "mongodb", "mysql", "redis", "elasticsearch", "firebase", 
    "sqlite", "sqlalchemy",

    # 💻 Core Languages & Tools (12)
    "python", "rust", "go", "javascript", "c++", "java", "c#", "php", 
    "git", "linux", "bash", "powershell"
]

def fetch_live():
    print(f"🚀 Starting Hybrid Live Fetch (Best + Newest) for {len(TAGS)} topics...")
    print("   (This creates a diverse timeline of data from 2012 to 2025)")
    
    all_posts = []
    
    for index, tag in enumerate(TAGS):
        print(f"   [{index+1}/{len(TAGS)}] Scanning '{tag}'...")
        
        # --- PHASE 1: GET LEGENDS (Sort by Votes) ---
        # This gets the high-quality, older "Hall of Fame" answers (2010-2018)
        try:
            url = "https://api.stackexchange.com/2.3/questions"
            params_best = {
                "order": "desc",
                "sort": "votes",   # <--- BEST OF ALL TIME
                "tagged": tag,
                "site": "stackoverflow",
                "pagesize": 50,    # Top 50 best questions
                "filter": "withbody"
            }
            resp = requests.get(url, params=params_best)
            
            # Handle Rate Limits
            if resp.status_code == 429:
                print("     ⚠️ Rate limit hit. Sleeping 10s...")
                time.sleep(10)
                
            data = resp.json()
            if 'items' in data:
                for item in data['items']:
                    all_posts.append(process_item(item, tag, "Legendary"))
            
            time.sleep(1.0) # Be polite to API
            
        except Exception as e:
            print(f"     ❌ Error fetching 'Best' for {tag}: {e}")

        # --- PHASE 2: GET NEWS (Sort by Creation) ---
        # This gets the raw, brand new questions from Today/Yesterday
        try:
            params_new = {
                "order": "desc",
                "sort": "creation", # <--- NEWEST (2024-2025)
                "tagged": tag,
                "site": "stackoverflow",
                "pagesize": 50,     # Top 50 newest questions
                "filter": "withbody"
            }
            resp = requests.get(url, params=params_new)
            
            # Handle Rate Limits
            if resp.status_code == 429:
                print("     ⚠️ Rate limit hit. Sleeping 10s...")
                time.sleep(10)

            data = resp.json()
            if 'items' in data:
                for item in data['items']:
                    all_posts.append(process_item(item, tag, "New"))
            
            time.sleep(1.0)
            
        except Exception as e:
            print(f"     ❌ Error fetching 'New' for {tag}: {e}")

    # Convert to DataFrame
    df = pd.DataFrame(all_posts)
    
    # Remove duplicates (in case a 'New' question is also a 'Best' question, which is rare)
    initial_count = len(df)
    df = df.drop_duplicates(subset=['Title'])
    
    # Save
    df.to_pickle(OUTPUT_FILE)
    print("-" * 50)
    print(f"✅ SUCCESS! Saved {len(df)} records to '{OUTPUT_FILE}'")
    print(f"   (Removed {initial_count - len(df)} duplicates)")

def process_item(item, tag, type_label):
    # Helper to clean data and format dates
    creation_date = item.get('creation_date', time.time())
    date_str = datetime.fromtimestamp(creation_date).strftime('%Y-%m-%d')
    
    return {
        'Title': item['title'],
        'Question_Body': item['body'],
        'Answer_Body': f"""
            <p><i>(Source: StackOverflow Live Data - {type_label})</i></p>
            <p><b><a href='{item['link']}' target='_blank'>➡️ View Full Discussion on StackOverflow</a></b></p>
        """,
        'Score': item['score'],
        'Tag': tag,
        'Date': date_str
    }

if __name__ == "__main__":
    fetch_live()