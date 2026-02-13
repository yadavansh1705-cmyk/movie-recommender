import streamlit as st
import requests as rq

key="7432bd1f99d159b19b6460c30681c91c"

st.title("AI Mood based movie recommender 🎥")

st.write("Select you mood and get trending movie recommendation!!")

m=st.selectbox("How are you feeling today?",['Happy 🎃','Sad 🥺','Excited 🤩','Romantic 😍','Scared 😱'])

genre={'Happy 🎃':35,'Sad 🥺':18,'Excited 🤩':28,'Romantic 😍':10749,'Scared 😱':27} #dictionary to genre ID

if st.button("Get Recommendations"): #when you click it show msg
    gen_id=genre[m]
    url = f"https://api.themoviedb.org/3/discover/movie?api_key={'7432bd1f99d159b19b6460c30681c91c'}&with_genres={gen_id}&sort_by=popularity.desc"

    response=rq.get(url)
    data=response.json()              #get data from internet so python can understand it.

    movies=data["results"]

    st.subheader(" ⭐ Top 5 Movies for your mood")

    for movie in movies[:5]:
        title=movie['title']
        rating=movie["vote_average"]

        st.write(f"🎥 {title} | ⭐ Rating: {rating}")
