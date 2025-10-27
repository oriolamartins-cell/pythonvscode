

import streamlit as st

st.title(':rainbow[SUMMER CAMP!!]')

name = st.text_input(':rainbow[What is your name?]')

python = st.number_input(':rainbow[What are your pyhton scores?]',0,100)

webdevelopment = st.number_input(':rainbow[What are your web development scores?]',0,100)

robotics = st.number_input(':rainbow[What are your  robotics scores?]',0,100)

problemsolvig = st.number_input(':rainbow[What are your problem solvig scores?]',0,100)

UIUXDesign = st.number_input(':rainbow[What are your UI/UX Design scores?]',0,100)

Average = problemsolvig+robotics+webdevelopment+python /4

if Average >= 90:
   
    badge='platinum'

elif Average >= 80:
   
    grade='gold'


elif Average >= 70:
   
    grade='silver'


elif Average >= 60:
   
    grade='bronze'

elif Average < 60:
   
    grade='participant'

