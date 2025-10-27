

import streamlit as  st


point = 0

st.title('🚑 First Aid Quiz')

name = st.text_input('Please enter your name.')

st.subheader('Question 1: Nosebleeds')
st.write('Your friends nose suddenly starts bleeding 😮 What should you do first?')
q1=st.selectbox('  Selact an anwser',['Choose','Tilt their head back and pinch the nose','Tilt their head forward and pinch the nose','Make them lie flat on the ground'])

if q1 =='Tilt their head forward and pinch the nose':
    st.write('well done',name,'you got it correct!✅')
    point  +=1
else :
    st.write('Ops not the best choice ❌')



st.subheader('Question 2:  Choking')
st.write('Someone is eating and suddenly starts coughing hard, cant speak, and looks panicked 😨 What should you do first')
q2=st.selectbox('  Selact an anwser',['Choose','Give them water to drink','Perform the Heimlich maneuver','Tell them to lie down and rest'])

if q2 =='Perform the Heimlich maneuver':
    st.write('well done',name,'you got it correct!✅')
    point  +=1
else :
    st.write('Ops not the best choice ❌')


st.subheader('Question 3: Fainting')
st.write('You see your friend faint while standing in the sun ☀️ What should you do first?')
q3=st.selectbox('  Selact an anwser',['Choose','Lay them on their back and lift their legs' , 'Give them food immediately', ' Shake them to wake them up'])


if q3 =='Lay them on their back and lift their legs':
    st.write('well done',name,'you got it correct!✅')
    point  +=1
else :
    st.write('Ops not the best choice ❌')


if point == 3:
    st.write('Well done ',name,'you got a perfect score')

elif point == 2:
    st.write('Good job ',name,'you got a good score but still keep working hard')




elif point < 2:
    st.write('Keep trymg ',name,'you need to do better')





