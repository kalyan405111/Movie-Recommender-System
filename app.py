import streamlit as st
import pickle
import base64

# -----------------------------------
# Function to set background image
# -----------------------------------
def set_bg(image_file):
    with open(image_file, "rb") as f:
        encoded = base64.b64encode(f.read()).decode()

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/jpg;base64,{encoded}");
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )


# -----------------------------------
# Load background
# -----------------------------------
set_bg("bg.jpg")


# -----------------------------------
# Load data
# -----------------------------------
movies = pickle.load(open("movies.pkl", "rb"))
similarity = pickle.load(open("similarity.pkl", "rb"))


# -----------------------------------
# Recommendation logic
# -----------------------------------
def recommend(movie):
    index = movies[movies["title"] == movie].index[0]
    distances = similarity[index]

    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    names = []
    posters = [
        "posters/poster1.jpg",
        "posters/poster2.jpg",
        "posters/poster3.jpg",
        "posters/poster4.jpg",
        "posters/poster5.jpg"
    ]

    for i in movie_list:
        names.append(movies.iloc[i[0]].title)

    return names, posters


# -----------------------------------
# Page config
# -----------------------------------
st.set_page_config(page_title="Movie Recommender", layout="wide")


# -----------------------------------
# Extra UI styling
# -----------------------------------
st.markdown(
    """
    <style>
    .movie-card {
        background: rgba(0, 0, 0, 0.65);
        padding: 15px;
        border-radius: 18px;
        text-align: center;
        box-shadow: 0 0 25px rgba(245, 197, 24, 0.6);
        transition: transform 0.3s ease;
    }

    .movie-card:hover {
        transform: scale(1.08);
    }

    .movie-title {
        color: #f5c518;
        font-size: 18px;
        font-weight: bold;
        margin-bottom: 10px;
    }

    img {
        border-radius: 12px;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# -----------------------------------
# Title
# -----------------------------------
st.markdown(
    "<h1 style='text-align:center; color:#00e5ff;'>🎬 Movie Recommender System</h1>",
    unsafe_allow_html=True
)

st.markdown("<br>", unsafe_allow_html=True)


# -----------------------------------
# Select movie
# -----------------------------------
selected_movie = st.selectbox(
    "🎥 Select a movie",
    movies["title"].values
)


# -----------------------------------
# Show recommendations
# -----------------------------------
if st.button("✨ Recommend"):
    names, posters = recommend(selected_movie)

    cols = st.columns(5)
    for i in range(5):
        with cols[i]:
            st.markdown(
                f"""
                <div class="movie-card">
                    <div class="movie-title">🎞️ {names[i]}</div>
                </div>
                """,
                unsafe_allow_html=True
            )
            st.image(posters[i], width=220)
