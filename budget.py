import streamlit as st

name = st.text_input('Please enter your name')

mi =st.number_input('Please insert your monthly income',0)

rent = st.number_input('Please insert your rent ',0)

groceries = st.number_input('Please insert your payment for the groceries ',0)


transportation = st.number_input('Please insert your payment for the transportatoin ',0)

other_expenses = st.number_input('Please insert your payment for the other expences ',0)

total_monthly_expeses = rent+groceries+transportation+other_expenses

total_left = mi-total_monthly_expeses

if total_left >= 500:
    st.write('well done you saved ',total_left)

elif total_left > 0 and total_left < 500:
    st.write('nice job you managed to save',total_left)

elif total_left <= 0 :
    st.write('sorry but next time dont spend so much because you only manged to  save',total_left)

