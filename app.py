import streamlit as st
from model import recommend

st.title("🎯 AI Content Recommendation System")

user_input = st.text_input("Enter your interest (e.g., fashion shoes, gym, beauty):")

if st.button("Recommend"):
    if user_input:
        results = recommend(user_input)
        
        st.subheader("🔥 Recommended Content:")
        for r in results:
            st.write("👉", r)
    else:
        st.warning("Please enter something!")
