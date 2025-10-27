



#You are designing a sports club membership form.
#The form should have three columns:
#Column 1 → Member’s Name (text input)
#Column 2 → Member’s Age (number input)
#Column 3 → Choose Favorite Sport (radio button: Football, Basketball, Tennis)
#Below the form, add a message box where the member can leave a note for the club.
#When the member clicks Submit:
#Group members into categories based on their age:
#Juniors (5–12)
#Teens (13–17)
#Youth (18–30)
#Adults (31–50)
#Seniors (51+)
#Show a response message like:“Welcome [name], you will be part of the [age category] team. Your message has been received.”
#Finally, display the message they typed.

import streamlit as st


cola,colb,colc = st.columns(3) 


with cola:
    name =  st.text_input('Please enter your name')

with colb:
     age = st.number_input('how old are you',0)


with colc:
    sport = st. radio('what is your favourite sport',['Football','Basketball','Tennis','Rugby','Boxing'],horizontal = True)


Message = st.text_area('Message to club',height=450)

if age >=5 and age <= 12:
   
        age='Juniors'


elif age >= 13 and age <= 17:
   
        age='Teens'


elif age >= 18 and age <= 30:
   
        age='Youth'

elif age >= 31  and age <= 50:
   
        age='Adults'


elif age >= 51 :

        age= 'Sienors'


 

 
                
st.write('Welcome',name,' you will be part of the',age,' team.Your message has been recived')
st.info('Message')