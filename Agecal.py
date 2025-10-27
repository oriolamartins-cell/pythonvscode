

import streamlit as st 

name = st.text_input('what is your name?')

yob = st.number_input('when were you born',0)

cy = st.number_input('what is the current year',0)

age = cy - yob

st.write(name,'you will be ',age,'in',cy)
