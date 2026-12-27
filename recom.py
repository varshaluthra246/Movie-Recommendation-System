import streamlit as st
import pandas as pd
import pickle
from pathlib import Path

# Load movie dataset and recommendation model
# movies.pkl and similarity.pkl

def load_css():
    css_path = Path(__file__).parent / "style.css"

    with open(css_path, "r", encoding="utf-8") as file:
        st.markdown(
            f"<style>{file.read()}</style>",
            unsafe_allow_html=True
        )

load_css()
'''
try:
    movies_list = pickle.load(open('movies.pkl','rb'))
    similarity = pickle.load(open('similarity.pkl','rb'))
except FileNotFoundError:
    st.error("Model files not found. Please run the notebook 'Recommendation System.ipynb' to generate 'movies.pkl' & 'similarity.pkl'.")
    st.stop()

movies = pd.DataFrame(movies_list)
'''
from huggingface_hub import hf_hub_download

# Hugging Face repository
REPO_ID = "YOUR_USERNAME/movie-recommendation-model"


@st.cache_resource
def load_model():

    movies_path = hf_hub_download(
        repo_id=REPO_ID,
        filename="movies.pkl"
    )

    similarity_path = hf_hub_download(
        repo_id=REPO_ID,
        filename="similarity.pkl"
    )

    with open(movies_path, "rb") as file:
        movies_list = pickle.load(file)

    with open(similarity_path, "rb") as file:
        similarity = pickle.load(file)

    return movies_list, similarity


try:
    movies_list, similarity = load_model()

except Exception as e:
    st.error(f"Unable to load recommendation models: {e}")
    st.stop()


movies = pd.DataFrame(movies_list)

def recommend(movie):
    movies_index = movies[movies['title']==movie].index[0]
    distance = similarity[movies_index]
    movies_list = sorted(list(enumerate(distance)), reverse=True, key= lambda x: x[1])[1:6]

    recommended_movies = []
    for i in movies_list:
        recommended_movies.append(movies.iloc[i[0]].title)
    return recommended_movies

st.markdown(
    '<div class="main-title">'
    '🎬 Movie Recommendation System'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Discover your next favourite movie with intelligent recommendations.'
    '</div>',
    unsafe_allow_html=True
)
selected_movie_name = st.selectbox("Select a movie to get recommendations", movies['title'].values)

if st.button("✨ Recommend Movies", use_container_width=True):

    recommendations = recommend(selected_movie_name)

    st.markdown(
        '<div class="section-title">'
        '🍿 Recommended Movies For You'
        '</div>',
        unsafe_allow_html=True
    )

    for i, movie in enumerate(recommendations, start=1):

        st.markdown(
            f"""
            <div class="movie-card">
                🎬 &nbsp; {i}. {movie}
            </div>
            """,
            unsafe_allow_html=True
        )
