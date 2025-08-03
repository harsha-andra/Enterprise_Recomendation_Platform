from fastapi import FastAPI, Query
from .recommender import hybrid_recommend
from .explain import explain
from .data_loader import load_items

app = FastAPI()

@app.get("/recommend")
def recommend(user_id: int = Query(...), top_n: int = 3):
    rec_items = hybrid_recommend(user_id, top_n=top_n)
    # Return item titles as well for the frontend
    items_df = load_items()
    rec_details = [items_df[items_df["item_id"] == i].to_dict("records")[0] for i in rec_items]
    return {"recommendations": rec_details}

@app.get("/explain")
def explain_rec(user_id: int = Query(...), item_id: int = Query(...)):
    reason = explain(user_id, item_id)
    return {"explanation": reason}
