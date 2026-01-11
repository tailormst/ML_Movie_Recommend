import streamlit as st
import pickle
import requests
from recommender import recommend

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------
st.set_page_config(
    page_title="Movie Recommender",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --------------------------------------------------
# Custom CSS (Premium Look)
# --------------------------------------------------
st.markdown("""
<style>
/* Background */
.stApp {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
}

/* Remove top padding */
.main > div {
    padding-top: 1rem;
}

/* Hero section */
.hero {
    text-align: center;
    padding: 2.5rem 0 1.5rem 0;
}
.hero h1 {
    font-size: 48px;
    font-weight: 800;
    color: #ffffff;
}
.hero p {
    font-size: 18px;
    color: #d1d5db;
}

/* Movie card */
.movie-card {
    background: rgba(255, 255, 255, 0.08);
    backdrop-filter: blur(10px);
    border-radius: 16px;
    padding: 12px;
    text-align: center;
    transition: transform 0.25s ease, box-shadow 0.25s ease;
}
.movie-card:hover {
    transform: translateY(-8px) scale(1.03);
    box-shadow: 0 20px 40px rgba(0,0,0,0.4);
}
.movie-title {
    margin-top: 10px;
    font-weight: 600;
    font-size: 15px;
    color: #ffffff;
}

/* Button */
.stButton>button {
    background: linear-gradient(90deg, #ff512f, #dd2476);
    color: white;
    font-size: 16px;
    padding: 0.6rem 1.8rem;
    border-radius: 999px;
    border: none;
}
.stButton>button:hover {
    opacity: 0.9;
}

/* Selectbox */
div[data-baseweb="select"] > div {
    background-color: rgba(255,255,255,0.08);
    color: white;
}

/* Footer */
.footer {
    text-align: center;
    color: #cbd5e1;
    font-size: 13px;
    padding-bottom: 1rem;
}
/* Section headings */
.section-title {
    color: #ffffff;
    font-weight: 700;
    font-size: 22px;
    margin-bottom: 0.5rem;
}

/* Selectbox label text */
label {
    color: #ffffff !important;
    font-weight: 600 !important;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# Load Movies
# --------------------------------------------------
@st.cache_resource
def load_movies():
    return pickle.load(open("model/movies.pkl", "rb"))

movies = load_movies()

# --------------------------------------------------
# TMDB Poster Fetch
# --------------------------------------------------
@st.cache_data(show_spinner=False)
def fetch_poster(movie_title):
    url = "https://api.themoviedb.org/3/search/movie"
    params = {
        "api_key": st.secrets["TMDB_API_KEY"],
        "query": movie_title
    }

    data = requests.get(url, params=params, timeout=10).json()

    if data.get("results"):
        poster_path = data["results"][0].get("poster_path")
        if poster_path:
            return "https://image.tmdb.org/t/p/w500" + poster_path

    return "https://via.placeholder.com/300x450?text=No+Poster"

# --------------------------------------------------
# Sidebar
# --------------------------------------------------
with st.sidebar:
    st.title("🎥 About This App")
    st.write("""
    A **content-based movie recommender system**
    built using:
    
    - Machine Learning
    - NLP
    - Cosine Similarity
    - Streamlit UI
    
    Uses **TMDB API** for posters.
    """)
    st.markdown("---")
    st.caption("Made with ❤️ by Mohammed")

# --------------------------------------------------
# Hero Section
# --------------------------------------------------
st.markdown("""
<div class="hero">
    <h1>🎬 Movie Recommendation System</h1>
    <p>Find movies you’ll love, powered by Machine Learning</p>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# Movie Selector
# --------------------------------------------------
st.markdown(
    "<h3 style='color:white; font-weight:700;'>🔍 Search for a movie</h3>",
    unsafe_allow_html=True
)

selected_movie = st.selectbox(
    "",
    movies["title"].values,
    index=None,
    placeholder="Start typing a movie name..."
)

st.markdown("<div style='text-align:center; margin-top: 1rem;'>", unsafe_allow_html=True)

# --------------------------------------------------
# Recommend Button
# --------------------------------------------------
if selected_movie and st.button("✨ Recommend"):
    with st.spinner("Analyzing your taste..."):
        recommendations = recommend(selected_movie)
    
    
    if recommendations:
        st.markdown("<h3 style='color:white; font-weight:700;'>🎯 Recommended For You</h3>", unsafe_allow_html=True)

        cols = st.columns(5)
        for col, movie in zip(cols, recommendations):
            poster = fetch_poster(movie)
            with col:
                st.markdown("<div class='movie-card'>", unsafe_allow_html=True)
                st.image(poster, use_container_width=True)
                st.markdown(
                    f"<div class='movie-title'>{movie}</div>",
                    unsafe_allow_html=True
                )
                st.markdown("</div>", unsafe_allow_html=True)

        st.toast("Enjoy your movies 🍿", icon="🎬")
    else:
        st.warning("No recommendations found.")

st.markdown("</div>", unsafe_allow_html=True)

# --------------------------------------------------
# Footer
# --------------------------------------------------
st.markdown("""
<div class="footer">
    © 2026 Movie Recommendation System • Personal Project
</div>
""", unsafe_allow_html=True)
