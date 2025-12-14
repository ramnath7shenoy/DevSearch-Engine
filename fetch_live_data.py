import requests
import pandas as pd
import time
from datetime import datetime

# --- CONFIGURATION ---
OUTPUT_FILE = 'modern_data.pkl'

# The "Mega List" of Modern Tech Tags
# The "Mega List" of Modern Tech Tags (Restored to 68 Tags)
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

    # 💾 Databases (8) -- (I accidentally deleted these in the last reply!)
    "postgresql", "mongodb", "mysql", "redis", "elasticsearch", "firebase", 
    "sqlite", "sqlalchemy",

    # 💻 Core Languages & Tools (12)
    "python", "rust", "go", "javascript", "c++", "java", "c#", "php", 
    "git", "linux", "bash", "powershell"
]

def fetch_live():
    print(f"🚀 Starting Live Fetch for {len(TAGS)} topics...")
    print("   (This might take 2-3 minutes due to API rate limits)")
    
    all_posts = []
    
    for index, tag in enumerate(TAGS):
        print(f"   [{index+1}/{len(TAGS)}] Scanning StackOverflow for tag: '{tag}'...")
        
        url = "https://api.stackexchange.com/2.3/questions"
        params = {
            "order": "desc",
            "sort": "votes",
            "tagged": tag,
            "site": "stackoverflow",
            "pagesize": 100,
            "filter": "withbody"
        }
        
        try:
            response = requests.get(url, params=params)
            
            if response.status_code == 429:
                print("   ⚠️ Rate limit hit. Sleeping for 10 seconds...")
                time.sleep(10)
                continue
                
            data = response.json()
            
            if 'items' in data:
                for item in data['items']:
                    # --- NEW: Convert Timestamp to Date ---
                    creation_date = item.get('creation_date', time.time())
                    date_str = datetime.fromtimestamp(creation_date).strftime('%Y-%m-%d')
                    
                    all_posts.append({
                        'Title': item['title'],
                        'Question_Body': item['body'],
                        'Answer_Body': f"""
                            <p><i>(This is live data. Click below to see the full community discussion.)</i></p>
                            <p><b><a href='{item['link']}' target='_blank'>➡️ View Solved Answer on StackOverflow</a></b></p>
                        """,
                        'Score': item['score'],
                        'Tag': tag,
                        'Date': date_str # <--- Added Date Field
                    })
            else:
                print(f"   ⚠️ No data returned for {tag}")
                
        except Exception as e:
            print(f"   ❌ Error fetching {tag}: {e}")
            
        time.sleep(1.5)

    df = pd.DataFrame(all_posts)
    
    # Remove duplicates
    initial_count = len(df)
    df = df.drop_duplicates(subset=['Title'])
    print(f"   🧹 Removed {initial_count - len(df)} duplicate questions.")

    df.to_pickle(OUTPUT_FILE)
    print("-" * 50)
    print(f"✅ SUCCESS! Saved {len(df)} modern questions to '{OUTPUT_FILE}'")

if __name__ == "__main__":
    fetch_live()