import streamlit as st
import pickle
import pandas as pd

# ================== CONFIG ==================
POSTER_BASE_URL = "https://image.tmdb.org/t/p/w500"

st.set_page_config(
    page_title="Movie Recommender",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ================== CUSTOM CSS ==================
st.markdown("""
<style>
body {
    background-color: #0f172a;
}
.movie-card {
    background: #020617;
    border-radius: 14px;
    padding: 10px;
    text-align: center;
    box-shadow: 0 10px 25px rgba(0,0,0,0.5);
    transition: transform 0.3s ease;
}
.movie-card:hover {
    transform: scale(1.05);
}
.movie-title {
    font-size: 14px;
    font-weight: 600;
    color: #e5e7eb;
    margin-top: 8px;
}
.subtitle {
    color: #94a3b8;
    font-size: 16px;
}
</style>
""", unsafe_allow_html=True)

# ================== DATA ==================
movies = pickle.load(open("movies.pkl", "rb"))
similarity = pickle.load(open("similarity.pkl", "rb"))
movie_names = movies["title"].values

# ================== FUNCTIONS ==================
def recommend(movie):
    # Find the index of the movie
    movie_index = movies[movies["title"] == movie].index[0]
    distances = similarity[movie_index]

    # Get the top 5 most similar movies
    movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    names = []
    posters = []
    overviews = []

    for i in movie_list:
        movie_row = movies.iloc[i[0]]
        
        #Grab Title
        names.append(movie_row.title)
        
        #Safely Grab Poster
        if 'poster_path' in movies.columns:
            poster = movie_row['poster_path']
            if pd.notna(poster) and poster != "":
                posters.append(POSTER_BASE_URL + poster)
            else:
                posters.append(None)
        else:
            posters.append(None)
            
        #Safely Grab Overview
        if 'overview' in movies.columns:
            desc = movie_row['overview']
            if pd.notna(desc) and desc != "":
                overviews.append(desc)
            else:
                overviews.append("No description available.")
        else:
            overviews.append("No description available.")

    return names, posters, overviews

# ================== SIDEBAR ==================
with st.sidebar:
    st.markdown("## 🎥 Movie Recommender")
    st.markdown("Discover movies similar to your favorites.")
    selected_movie = st.selectbox("Choose a movie", movie_names)
    recommend_btn = st.button("🍿 Recommend")

# ================== MAIN UI ==================
st.markdown("## 🎬 Discover Your Next Favorite Movie")
st.markdown("<p class='subtitle'>Powered by machine learning & TMDB</p>", unsafe_allow_html=True)

if recommend_btn:
    names, posters, overviews = recommend(selected_movie)

    st.markdown(f"### Because you liked **{selected_movie}**")

    cols = st.columns(5)
    for i in range(5):
        with cols[i]:
            st.markdown("<div class='movie-card'>", unsafe_allow_html=True)
            
            # Show Poster
            if posters[i]:
                st.image(posters[i], use_container_width=True)
            else:
                st.write("No poster available")
                
            # Show Title
            st.markdown(
                f"<div class='movie-title'>{names[i]}</div>",
                unsafe_allow_html=True
            )
            st.markdown("</div>", unsafe_allow_html=True)
            
            # Show Summary Dropdown
            with st.expander("Read Summary"):
                st.caption(overviews[i])