# 🎬 TMDB Content-Based Movie Recommender

An end-to-end, machine learning-powered web application that provides instant movie recommendations. By analyzing contextual metadata and utilizing natural language processing (NLP), this engine identifies semantic similarities between thousands of films to deliver highly relevant suggestions.

## 🚀 Live Demo
[https://movierecommendationsystem-aove3tslvqfj4xeweyj5rj.streamlit.app/](https://movierecommendationsystem-aove3tslvqfj4xeweyj5rj.streamlit.app/)

## ✨ Key Features
* **Content-Based Filtering:** Suggests movies based on the inherent attributes of the films themselves rather than relying on user tracking data.
* **Lightning-Fast UI:** Eliminates third-party API latency by employing a parallelized data pipeline to pre-fetch and locally cache all media assets.
* **Dynamic Visuals:** Seamlessly integrates the TMDB API to display high-resolution movie posters and formatted plot summaries.
* **Interactive Frontend:** Built with Streamlit for a clean, responsive, and intuitive user experience.

## 🧠 Machine Learning Architecture
This recommendation engine relies on a mathematical representation of text data to find relationships between movies.

1. **Feature Engineering:** Extracted relevant metadata—including genres, cast, crew, keywords, and plot overviews—and consolidated them into a single "tags" feature for each movie.
2. **Text Vectorization:** Utilized Scikit-Learn's `CountVectorizer` to transform the unstructured text tags into a multi-dimensional mathematical vector space, filtering out standard English stop words.
3. **Cosine Similarity:**  The system computes the cosine of the angle between these vectors. Movies that share similar themes, actors, or directors will have vectors that point in roughly the same direction, resulting in a high similarity score. When a user selects a movie, the engine instantly returns the Top 5 nearest neighbors.

## 🛠️ Data Pipeline & Optimization
A major focus of this project was optimizing for speed. Fetching 5,000+ movie posters and summaries sequentially via standard HTTP requests would take over 45 minutes of load time. 

To solve this, I engineered a **multithreaded data pipeline** using Python's `concurrent.futures`. This script asynchronously fetches all TMDB assets in parallel, significantly reducing execution time. The final metadata is baked directly into serialized `.pkl` files, dropping runtime API latency to zero.

## 💻 Tech Stack
* **Language:** Python
* **Machine Learning & NLP:** Scikit-Learn (`CountVectorizer`, `cosine_similarity`)
* **Data Manipulation:** Pandas, NumPy
* **Frontend/Web Framework:** Streamlit
* **APIs & Asynchronous Execution:** TMDB API, `requests`, `concurrent.futures`, `tqdm`
