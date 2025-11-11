import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8000"

st.title("📚 Book Tracker")

# --- Add a Book ---
st.header("Add a Book")
with st.form("add_book_form"):
    title = st.text_input("Title")
    author = st.text_input("Author")
    year = st.number_input("Year", min_value=1000, max_value=2100, step=1)
    submitted = st.form_submit_button("Add Book")
    if submitted:
        response = requests.post(f"{BASE_URL}/books/", json={
            "title": title,
            "author": author,
            "year": year
        })
        st.success(response.json()["message"])

# --- View All Books ---
st.header("All Books")
if st.button("Refresh List"):
    response = requests.get(f"{BASE_URL}/books/")
    books = response.json()
    for book in books:
        st.write(f"{book['id']}. {book['title']} by {book['author']} ({book['year']})")
