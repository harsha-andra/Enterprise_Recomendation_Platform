import streamlit as st
import requests

st.title("Enterprise Recommendation Platform")

user_id = st.number_input("User ID", min_value=1, value=1)
top_n = st.slider("Number of recommendations", 1, 5, 3)

if st.button("Get Recommendations"):
    r = requests.get("http://localhost:8001/recommend", params={"user_id": user_id, "top_n": top_n})
    recs = r.json()["recommendations"]
    st.write("Recommended Items:")
    for rec in recs:
        st.write(f"- {rec['title']} ({rec['genre']}, {rec['director']})")
        # Explanation button
        if st.button(f"Why '{rec['title']}'?"):
            e = requests.get("http://localhost:8001/explain", params={"user_id": user_id, "item_id": rec["item_id"]})
            st.info(e.json()["explanation"])
