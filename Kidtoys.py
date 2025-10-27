

import streamlit as st

st.title(':rainbow[KID TOYS!!]')

st.divider()


plane1, plane2, plane3 = st.columns(3)

with plane1:
    st. image('https://m.media-amazon.com/images/I/61LIGnQoTtL._AC_SX450_.jpg')

with plane2:
     st.subheader('4DRC G2 RC Plane:£35')

with plane3:
     plane = st.number_input('How many drones do you want to buy?',0)


st.divider()

robot1, robot2, robot3 = st.columns(3)

with robot1:
    st. image('https://m.media-amazon.com/images/I/6119-AunFdL._AC_SX679_.jpg')

with robot2:
     st.subheader('GILOBABY Interactive Smart Robot:£19')

with robot3:
     robot = st.number_input('How many robots do you want to buy?',0)


st.divider()


roboset1, roboset2, roboset3 = st.columns(3)

with roboset1:
    st. image('https://m.media-amazon.com/images/I/71HX-YoUGRL._AC_SX679_.jpg')

with roboset2:
     st.subheader('Tobbie the Self-Guiding AI Robot:£20')

with roboset3:
     roboset = st.number_input('How many robosets do you want to buy?',0)



st.divider()



lightsaber1, lightsaber2, lightsaber3 = st.columns(3)

with lightsaber1:
    st. image('https://m.media-amazon.com/images/I/51O1OReizML._AC_SY450_.jpg')

with lightsaber2:
     st.subheader('Lightsaber:£21')

with lightsaber3:
     lightsaber = st.number_input('How many lightsabers do you want to buy?',0)


st.divider()



legohouse1, legohouse2, legohouse3 = st.columns(3)

with legohouse1:
    st. image('https://m.media-amazon.com/images/I/81Bs1jeg+5L._AC_SL1500_.jpg')

with legohouse2:
     st.subheader('legohouse:£149')

with legohouse3:
     legohouse = st.number_input('How many legohouses do you want to buy?',0)

legohouseprice = legohouse * 149

lightsaberprice = lightsaber * 21

robot = robot * 19

plane = plane * 35

