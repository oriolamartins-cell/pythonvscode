#A school wants you to develop a web app for their teachers.web app for their teachers.
#Your app should enable the teacher get the scores of the students
#it will calc the total, average and the grade by itself
#it will plot the chart (bar/pie) of the subjects 
#save into a file on the computer
#view the students database with a table

import streamlit as st

name = st.text_input('Please enter your name')

right,left = st.columns(2)


with right:
    English = st.number_input('What is your english score',0,100)

    Math = st.number_input('What is your math score',0,100)

    Science = st.number_input('What is your science score',0,100)
with left:
    History = st.number_input('What is your history score',0,100)

    Geography = st.number_input('What is you geography score',0,100)

    Spanish = st.number_input('What is your spanish score',0,100)


total_score = English+Math+Science+History+Geography+Spanish



Average_score = total_score / 6

if Average_score >= 70:
   
    grade='A'

elif Average_score >= 60:
   
    grade='B'


elif Average_score >= 50:
   
    grade='C'


elif Average_score >= 40:
   
    grade='D'



elif Average_score  < 40:
   
    grade='F'


if st.button('student info'):
    st.write(name,'your total score is',total_score,'and your avarage  is',Average_score,'and your grade is ', grade)