

import streamlit as st

name = st.text_input('What is your name? ')

sets_recivied = st.number_input('How many sets of cars did you recive?',0)

cars_in_set = st.number_input('How many cars are in a set?',0)

cars_given_away = st.number_input('How many cars did you give away?',0)

total_cars = sets_recivied *cars_in_set -cars_given_away

if st.button('total'):
    st.write(name,'you have',total_cars,'cars in your colection')

