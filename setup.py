import pandas as pd
import os

# --- CONFIGURATION ---
QUESTIONS_FILE = 'Questions.csv'
ANSWERS_FILE = 'Answers.csv'
OUTPUT_FILE = 'search_ready_data.pkl'
NUM_QUESTIONS = 50000  # Adjust based on RAM. 50k is safe.

def create_database():
    print("🚀 Starting Database Build Process...")

    # --- 1. Load Questions ---
    if not os.path.exists(QUESTIONS_FILE):
        print(f"❌ Error: {QUESTIONS_FILE} not found. Please download it from Kaggle.")
        return

    print(f"1️⃣  Loading top {NUM_QUESTIONS} questions...")
    # encoding='latin1' is required for this specific dataset
    questions = pd.read_csv(QUESTIONS_FILE, nrows=NUM_QUESTIONS, encoding='latin1')
    
    # Rename columns early to avoid confusion
    questions = questions[['Id', 'Title', 'Body']]
    questions.columns = ['Q_Id', 'Title', 'Question_Body']
    
    valid_ids = set(questions['Q_Id'])
    print(f"   ✅ Loaded {len(questions)} questions.")

    # --- 2. Load Answers (Chunking to save RAM) ---
    if not os.path.exists(ANSWERS_FILE):
        print(f"❌ Error: {ANSWERS_FILE} not found.")
        return

    print("2️⃣  Scanning Answers.csv (This takes 30-60s)...")
    relevant_answers = []
    chunk_size = 100000

    for chunk in pd.read_csv(ANSWERS_FILE, chunksize=chunk_size, encoding='latin1'):
        # Keep only answers that match our loaded questions
        filtered = chunk[chunk['ParentId'].isin(valid_ids)]
        filtered = filtered[['ParentId', 'Body', 'Score']]
        relevant_answers.append(filtered)

    if not relevant_answers:
        print("❌ No matches found. Check your CSV files.")
        return

    all_answers = pd.concat(relevant_answers)
    print(f"   ✅ Found {len(all_answers)} matching answers.")

    # --- 3. Pick Best Answer ---
    print("3️⃣  Selecting best answers...")
    all_answers = all_answers.sort_values(by='Score', ascending=False)
    best_answers = all_answers.drop_duplicates(subset=['ParentId'])

    # --- 4. Merge ---
    print("4️⃣  Merging datasets...")
    final_df = pd.merge(questions, best_answers, left_on='Q_Id', right_on='ParentId', how='left')
    
    # --- FIX FOR KEYERROR 'Body_y' ---
    # The answer body is in the column named 'Body' (from the answers dataframe)
    final_df['Body'] = final_df['Body'].fillna("<i>No answer found.</i>")
    final_df.rename(columns={'Body': 'Answer_Body'}, inplace=True)

    # --- 5. Save ---
    print(f"💾 Saving to {OUTPUT_FILE}...")
    final_df.to_pickle(OUTPUT_FILE)
    print("✅ DONE! You can now run 'streamlit run app.py'")

if __name__ == "__main__":
    create_database()