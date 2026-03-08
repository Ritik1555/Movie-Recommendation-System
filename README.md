# 🎬 Movie Recommendation System

This project is a **Content-Based Movie Recommendation System** that suggests similar movies based on user input.
The system analyzes movie features such as **genres, keywords, cast, and overview** to recommend movies that are most similar to the selected one.

---

## 🚀 Features

* Recommend similar movies instantly
* Built using **Machine Learning**
* Interactive **Streamlit web app**
* Uses cosine similarity for recommendation

---

## 📊 Dataset

Dataset used:
TMDB 5000 Movie Dataset

Download from Kaggle:
https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata

Files required:

* tmdb_5000_movies.csv
* tmdb_5000_credits.csv

After downloading, place these files inside the project folder.

---

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-Learn
* Streamlit
* Jupyter Notebook

---

## ⚙️ How the Recommendation System Works

1. Movie datasets are merged and cleaned.
2. Important features like **genres, keywords, cast, and crew** are combined.
3. Text data is converted into vectors using **CountVectorizer**.
4. **Cosine similarity** is calculated between movie vectors.
5. When a user selects a movie, the system returns the most similar movies.

---



## 📂 Project Structure

```
Movie-Recommendation-System
│
├── Movie_Recommender_system.ipynb
├── app.py
├── similarity.pkl
├── movie_list.pkl
├── requirements.txt
└── README.md


## 🎯 Example Recommendation

Input Movie:

```
Avatar
```

Recommended Movies:

* John Carter
* Guardians of the Galaxy
* Star Trek
* Avengers
* Interstellar

---

## 👨‍💻 Author

Ritik Kumar
BTech Mathematics & Computing
Delhi Technological University

---

## ⭐ Future Improvements

* Add poster images using TMDB API
* Improve recommendation algorithm
* Deploy the app online
