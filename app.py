import streamlit as st
from search_engine import SearchEngine
import time
from datetime import datetime

# --- 1. PAGE CONFIGURATION ---
st.set_page_config(
    page_title="DevSearch Pro",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- 2. CUSTOM CSS ---
st.markdown("""
<style>
    /* Main Background adjustments */
    .stApp {
        background-color: #0e1117;
    }
    
    /* Hero Section Styling */
    .hero-title {
        font-size: 3.5rem;
        font-weight: 800;
        background: -webkit-linear-gradient(45deg, #00d4ff, #ff4b4b);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0px;
    }
    .hero-subtitle {
        font-size: 1.2rem;
        color: #a0a0a0;
        margin-bottom: 30px;
    }

    /* Search Result Cards */
    .result-card {
        background-color: #161b22;
        border: 1px solid #30363d;
        border-radius: 10px;
        padding: 20px;
        margin-bottom: 15px;
        transition: transform 0.2s, border-color 0.2s;
    }
    .result-card:hover {
        transform: translateY(-2px);
        border-color: #00d4ff;
    }
    
    /* Result Title */
    .result-title {
        font-size: 1.3rem;
        font-weight: 600;
        color: #e6edf3;
        text-decoration: none;
    }
    
    /* Metadata/Score Badges */
    .badge {
        display: inline-block;
        padding: 4px 8px;
        border-radius: 12px;
        font-size: 0.75rem;
        font-weight: 700;
        margin-right: 8px;
    }
    .badge-high { background-color: #238636; color: white; }
    .badge-med { background-color: #9e6a03; color: white; }
    .badge-low { background-color: #da3633; color: white; }
    
    /* Tag Styling */
    .tech-tag {
        background-color: #21262d;
        color: #58a6ff;
        padding: 2px 8px;
        border-radius: 6px;
        font-size: 0.8rem;
        border: 1px solid #30363d;
    }

</style>
""", unsafe_allow_html=True)

# --- 3. SESSION STATE SETUP ---
if 'query' not in st.session_state:
    st.session_state.query = ""

def set_query(text):
    st.session_state.query = text

# --- 4. LOAD ENGINE ---
@st.cache_resource(show_spinner=False)
def get_engine(modern_mode):
    engine = SearchEngine(use_modern=modern_mode)
    engine.load_model()
    return engine

# --- 5. SIDEBAR ---
with st.sidebar:
    st.markdown("### ⚙️ Database Config")
    
    # Dataset Toggle
    dataset_mode = st.radio(
        "Select Knowledge Base:",
        ["Live Modern Data (2025)", "Offline Archive (Legacy)"],
        captions=["Cloudflare, AWS, React, AI", "50k StackOverflow Questions (2008-2016)"]
    )
    use_modern = (dataset_mode == "Live Modern Data (2025)")

    st.divider()

    st.markdown("### 🔍 Search Filters")
    # Result Limit Slider
    num_results = st.slider("Max Results:", min_value=1, max_value=20, value=5)
    
    # --- NEW: Year Filter ---
    current_year = datetime.now().year
    min_year = st.slider("Filter by Year (Min):", 2008, current_year, 2008)
    
    st.divider()
    
    # Live Stats
    st.markdown("### 📊 Engine Stats")
    try:
        engine = get_engine(use_modern)
        doc_count = len(engine.db)
        st.metric("Indexed Documents", f"{doc_count:,}")
        st.success("● System Online")
    except FileNotFoundError:
        st.error("Data missing! Run setup scripts.")
        st.stop()
        
    st.divider()
    st.info("💡 **Tip:** Click the 'Solution' tab in search results to see the code fix.")

# --- 6. MAIN CONTENT ---

# Hero Header
col1, col2 = st.columns([3, 1])
with col1:
    st.markdown('<h1 class="hero-title">DevSearch Pro</h1>', unsafe_allow_html=True)
    st.markdown('<p class="hero-subtitle">Semantic Search Engine for Developers. Powered by TF-IDF & Scikit-Learn.</p>', unsafe_allow_html=True)

# Quick Search Chips (Demo Buttons)
st.write("**🔥 Quick Demos:**")
btn_col1, btn_col2, btn_col3, btn_col4 = st.columns(4)
if use_modern:
    with btn_col1: 
        if st.button("🐳 Docker Exit"): set_query("how to exit docker container")
    with btn_col2: 
        if st.button("⚛️ React Hooks"): set_query("react useEffect dependency loop")
    with btn_col3: 
        if st.button("☁️ AWS S3"): set_query("upload file to aws s3 python")
    with btn_col4: 
        if st.button("🤖 ChatGPT API"): set_query("openai api connection error")
else:
    with btn_col1: 
        if st.button("🐍 Python List"): set_query("python list index out of range")
    with btn_col2: 
        if st.button("☕ Java Null"): set_query("java null pointer exception")
    with btn_col3: 
        if st.button("🐧 Git Merge"): set_query("git merge conflict fix")
    with btn_col4: 
        if st.button("🎨 CSS Center"): set_query("how to center div css")

# Search Bar
search_query = st.text_input(
    "Search Query", 
    value=st.session_state.query,
    placeholder="Describe your error or paste a log...",
    label_visibility="collapsed"
)

# Search Execution
if search_query:
    start_time = time.time()
    
    # 1. Fetch RAW results (more than needed, so we can filter)
    raw_results = engine.search(search_query, top_k=num_results + 10) 
    
    # 2. Apply YEAR Filter
    filtered_results = []
    for res in raw_results:
        try:
            # Extract Year from "YYYY-MM-DD"
            res_year = int(res['date'].split('-')[0])
            if res_year >= min_year:
                filtered_results.append(res)
        except:
            # Keep if date is missing/weird
            filtered_results.append(res)
            
    # 3. Trim to requested size
    results = filtered_results[:num_results]
    
    end_time = time.time()
    
    st.markdown(f"Found **{len(results)}** relevant results (Filtered from {min_year}+) in `{end_time - start_time:.4f} seconds`")
    
    if not results:
        st.warning(f"No matches found from {min_year} onwards. Try lowering the Year filter.")
    
    # Display Results
    for res in results:
        score = res['score']
        
        # Dynamic Badge Color based on Score
        if score > 0.4:
            badge_class = "badge-high"
            badge_text = "EXCELLENT MATCH"
        elif score > 0.2:
            badge_class = "badge-med"
            badge_text = "GOOD MATCH"
        else:
            badge_class = "badge-low"
            badge_text = "RELATED"

        # The Card Container
        with st.container():
            # Render HTML Card Header with Date
            st.markdown(f"""
            <div class="result-card">
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px;">
                    <div>
                        <span class="badge {badge_class}">{badge_text} ({score:.2f})</span>
                        <span style="color: #8b949e; font-size: 0.85rem; margin-left: 10px;">
                            📅 {res.get('date', 'N/A')}
                        </span>
                    </div>
                    <span class="tech-tag">StackOverflow</span>
                </div>
                <div class="result-title">{res['title']}</div>
            </div>
            """, unsafe_allow_html=True)
            
            # The Expandable Content
            with st.expander("📄 View Solution & Code", expanded=False):
                tab_q, tab_a = st.tabs(["❓ The Question", "✅ The Solution"])
                
                with tab_q:
                    st.markdown(res['question'], unsafe_allow_html=True)
                
                with tab_a:
                    st.markdown("### Best Answer")
                    st.markdown(res['answer'], unsafe_allow_html=True)