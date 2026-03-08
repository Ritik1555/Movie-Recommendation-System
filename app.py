import streamlit as st
import pickle
import pandas as pd

# Load Data
movie_dict = pickle.load(open('movie_dict.pkl','rb'))
similarity = pickle.load(open('similarity.pkl','rb'))
movies = pd.DataFrame(movie_dict)

# Recommendation Function
def recommend(movie):
    index = movies[movies['title'] == movie].index[0]
    distances = list(enumerate(similarity[index]))
    distances = sorted(distances, reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    for i in distances:
        recommended_movies.append(movies.iloc[i[0]].title)

    return recommended_movies

# UI
st.title('Movie Recommender System')

movie_list = movies['title'].values
option = st.selectbox("Select a Movie", movie_list)

if st.button('Recommend'):
    recommendations = recommend(option)
    for movie in recommendations:
        st.write(movie)