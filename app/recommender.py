import pandas as pd
from sklearn.decomposition import NMF
from sklearn.preprocessing import OneHotEncoder
from .data_loader import load_users, load_items, load_ratings

users = load_users()
items = load_items()
ratings = load_ratings()

def collaborative_recommend(user_id, top_n=3):
    df = ratings.pivot(index='user_id', columns='item_id', values='rating').fillna(0)
    n_users, n_items = df.shape
    n_components = min(n_users, n_items, 2)  # safest for small data!
    model = NMF(n_components=n_components, init='random', random_state=0)
    W = model.fit_transform(df)
    H = model.components_
    user_idx = df.index.tolist().index(user_id)
    # NMF reconstructs as W[user_idx, :] @ H (dot product)
    scores = W[user_idx, :].dot(H)
    # Recommend items not rated yet
    user_rated = set(df.loc[user_id][df.loc[user_id] > 0].index)
    rec_items = [(item, score) for item, score in zip(df.columns, scores) if item not in user_rated]
    rec_items = sorted(rec_items, key=lambda x: -x[1])[:top_n]
    return [item for item, _ in rec_items]


def content_based_recommend(user_id, top_n=3):
    user_history = ratings[ratings["user_id"] == user_id]["item_id"]
    user_items = items[items["item_id"].isin(user_history)]
    # Recommend by genre/director similarity
    genre = user_items["genre"].mode()[0]
    director = user_items["director"].mode()[0]
    recs = items[(items["genre"] == genre) | (items["director"] == director)]
    recs = recs[~recs["item_id"].isin(user_history)].head(top_n)
    return recs["item_id"].tolist()

def hybrid_recommend(user_id, top_n=3):
    collab = set(collaborative_recommend(user_id, top_n=top_n*2))
    content = set(content_based_recommend(user_id, top_n=top_n*2))
    hybrid = list(collab.union(content))
    return hybrid[:top_n]
