import pandas as pd

def load_users():
    # Dummy data: user_id, age, location
    return pd.DataFrame([
        {"user_id": 1, "age": 25, "location": "NY"},
        {"user_id": 2, "age": 30, "location": "CA"},
        {"user_id": 3, "age": 28, "location": "TX"},
    ])

def load_items():
    # Dummy data: item_id, title, genre, director
    return pd.DataFrame([
        {"item_id": 101, "title": "Inception", "genre": "Sci-Fi", "director": "Nolan"},
        {"item_id": 102, "title": "Toy Story", "genre": "Animation", "director": "Lasseter"},
        {"item_id": 103, "title": "Interstellar", "genre": "Sci-Fi", "director": "Nolan"},
        {"item_id": 104, "title": "Finding Nemo", "genre": "Animation", "director": "Stanton"},
    ])

def load_ratings():
    # Dummy data: user_id, item_id, rating (1-5)
    return pd.DataFrame([
        {"user_id": 1, "item_id": 101, "rating": 5},
        {"user_id": 1, "item_id": 103, "rating": 4},
        {"user_id": 2, "item_id": 102, "rating": 5},
        {"user_id": 3, "item_id": 104, "rating": 5},
        {"user_id": 2, "item_id": 101, "rating": 3},
    ])
