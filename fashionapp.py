

import streamlit as st

st.header('Ire fashion')

st.image('https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcStKWpSGaBRBSlieuOOMg-YzyLzkLJTLqIphA&s')

bill=0

st.subheader('Men Clothes Catigories')

clothe1,clothe2,clothe3 = st.columns(3)

with clothe1:
    if st.checkbox('short sleve top 20$'):
        st.success('Ok Done')
        bill +=20
      
    if st.checkbox('long sleve top 20$'):
        st.success('Ok Done')
        bill +=20

with clothe2:
    if st.checkbox('shorts 10$'):
        st.success('Ok Done')
        bill +=10
     
    if st.checkbox('trouser 15$'):
        st.success('Ok Done')
        bill +=15

with clothe3:
    if st.checkbox('adidas shoes 35$'):
      st.success('Ok Done')
      bill +=35
    
    if st.checkbox('nike shoes 30$'):
        st.success('Ok Done')
        bill +=30

st.image('https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTeLqnj89x0JkFDkBKvrxivHVH2CHX3NSHOdw&s')

st.subheader('Women Clothes Catigories')

clothe1,clothe2,clothe3 = st.columns(3)

with clothe1:
    if st.checkbox('skirt  20$'):
        st.success('Ok Done')
        bill +=20
      
    if st.checkbox('beret 20$'):
        st.success('Ok Done')
        bill +=20

with clothe2:
    if st.checkbox('shorts 17$'):
        st.success('Ok Done')
        bill +=17
     
    if st.checkbox('trouser 18$'):
        st.success('Ok Done')
        bill +=18

with clothe3:
    if st.checkbox('dress 35$'):
      st.success('Ok Done')
      bill +=35
    
    if st.checkbox('high heels 30$'):
        st.success('Ok Done')
        bill +=30

st.image('https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSojcWyP0UAfLSTfCbtw-PcEFEFFl75NsyHJA&s')

st.subheader('Children Clothes Catigories')

clothe1,clothe2,clothe3 = st.columns(3)

with clothe1:
    if st.checkbox('short sleve top 10$'):
        st.success('Ok Done')
        bill +=10
      
    if st.checkbox('long sleve top 15$'):
        st.success('Ok Done')
        bill +=15

with clothe2:
    if st.checkbox('shorts 15$'):
        st.success('Ok Done')
        bill +=15
     
    if st.checkbox('trouser 10$'):
        st.success('Ok Done')
        bill +=10

with clothe3:
    if st.checkbox('puma shoes 10$'):
      st.success('Ok Done')
      bill +=10
    
    if st.checkbox('rebok 10$'):
        st.success('Ok Done')
        bill +=10

if st.button('Check my bill'):
    st.write('Your bill is',bill,'dollars')