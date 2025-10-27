

import streamlit as st

saved_amount = 200

charity_donation = st.number_input('How much was the charity donations?',0)

gifts = st.number_input('How much were the gifts?',0)

clean_up = st.number_input('How much was it to clean up',0)

refreshments = st.number_input('How much did the refreshments cost?',0)

total_money =saved_amount-gifts+clean_up+refreshments

if st.button('money spent on charity'):
    st.write('you have donated',total_money,'to charity')
