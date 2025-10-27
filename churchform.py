#homework: create a simple church form with 3 columns 
#1 that has a name (text), type their age and choose their gender (st.radio) on 3 columns]

# decide member class with these categories: (Kids(3-12), Teens(13-19), Youth(20-35), Adult(36-64), Elders(65+) --== if block

# when you click on submit button:
#Make sure you group members in different category based on their age 
#write this welcome [name], you will be in the [churchclass] class
#your message has been received
#show the user message here

import streamlit as st

st.title('Christian church foundation')

cola,colb,colc = st.columns(3) 

with cola:
    name =  st.text_input('Please enter your name')

with colb:
     age = st.number_input('how old are you',0)


with colc:
    gender = st. radio('what is your gender',['Male','Female'],horizontal = True)


Message = st.text_area('Message to church',height=450)


if st.button('Send Message'):

    if age >=3 and age <= 12:
   
        age='kids'


    elif age >= 12 and age <= 19:
   
        age='teen'


    elif age >= 20 and age <= 35:
   
        age='Youth'

    elif age >=36  and age <= 64:
   
        age='Adults'



    elif age >= 65 :

        age= 'Elders'
        


    st.success('Your letter has been received') 

    st.info('Message')
