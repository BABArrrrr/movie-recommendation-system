import streamlit as st
import random
import pandas as pd
import random



df= pd.read_csv('Cluster_movies.csv')




def recommendation_movies(input_movie: str, n_recommendation =5):

  input_movie = input_movie.lower()

  df['movies'] = df['movies'].str.lower()

  search_movies = df[df['movies'].str.contains(input_movie, na=False)]

  if not search_movies.empty:

    cluster = search_movies['Cluster'].values[0]

    All_cluster = df[df['Cluster']==cluster]

    if len(All_cluster) >=5:
      recommended_movies = random.sample(list(All_cluster['movies']), n_recommendation)
    else:
      recommended_movies = list(All_cluster['movies'])

    return recommended_movies
    
  else:
    return("********No Movie Found***********")







st.title("Movies Recommendation System")
st.write('*****************************')
st.subheader("Support Database")
st.write('Netflix')
st.write('Amazon')
st.write('HBO')
st.write("******************************")

movies_name = df['movies'].values

movies_name = st.selectbox("Search Movies",options=movies_name)

if st.button("Recommend Movies"):
    st.write('People also like these Movies')
    movie_fun = recommendation_movies(movies_name)
    st.dataframe(movie_fun)