from .data_loader import load_items, load_ratings

items = load_items()
ratings = load_ratings()

def explain(user_id, item_id):
    # Find the most similar item in user history
    user_items = ratings[ratings["user_id"] == user_id]["item_id"].tolist()
    item_info = items[items["item_id"] == item_id].iloc[0]
    for ui in user_items:
        u_info = items[items["item_id"] == ui].iloc[0]
        if item_info["genre"] == u_info["genre"]:
            return f"Recommended because you liked '{u_info['title']}' (same genre: {u_info['genre']})"
        if item_info["director"] == u_info["director"]:
            return f"Recommended because you liked '{u_info['title']}' (same director: {u_info['director']})"
    return f"Recommended based on your overall preferences."
