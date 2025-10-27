import streamlit as st

st.header('Ire all you can eat buffet')

st.image('https://assets.bonappetit.com/photos/61ba70da510874520d257b78/16:9/w_2560%2Cc_limit/LEDE_Oma')

bill=0

st.subheader('Food Categories')

food1,food2,food3 = st.columns(3)

with food1:
    if st.checkbox('Noodles and fried eggs/sausage $50'):
      st.success('Ok Done')
    bill += 50
    if st.checkbox('Eba & egusi $15'):
     st.success('Ok Done')
     bill += 15

with food2:
   if st.checkbox('pounded yam & ogbono soup $20'):
      st.success('Ok Done')
      bill +=20

   if st.checkbox('pasta & dodo/fish $10'):
     st.success('Ok Done')
     bill += 10


with food3:
   if st.checkbox('chicken & chips $15 '):
      st.success('Ok Done')
      bill += 15


   if st.checkbox('rice & vegitable soup $10'):
     st.success('Ok Done')
     bill +=10

st.image('https://th.bing.com/th/id/OIP.93ByFRPNFuhTTcrtooIw3AHaEK?w=328&h=184&c=7&r=0&o=7&dpr=1.5&pid=1.7&rm=3')


st.subheader('Drink Categories')


drink1,drink2,drink3 = st.columns(3)

with drink1:
    if st.checkbox(' pepsi $10'):
      st.success('Ok Done')
      bill += 10

    if st.checkbox('zobo $15'):
     st.success('Ok Done')
     bill += 15


with drink2:
   if st.checkbox('coke $20'):
      st.success('Ok Done')
      bill += 20

   if st.checkbox('sprite $10'):
     st.success('Ok Done')
     bill +=10

with drink3:
   
   if st.checkbox('fanta $20'):
      st.success('Ok Done')
      bill += 20

   if st.checkbox('rubicon $10'):
     st.success('Ok Done')
     bill += 10




st.image('https://th.bing.com/th/id/OIP.a1GuhPgQg_ZwR0CF_m-QOgHaE8?w=274&h=183&c=7&r=0&o=7&dpr=1.5&pid=1.7&rm=3')



st.subheader('Snack Categories')


snack1,snack2,snack3 = st.columns(3)



with snack1:
    if st.checkbox(' crackers $10'):
      st.success('Ok Done')
      bill += 10

    if st.checkbox('chocolate $15'):
     st.success('Ok Done')
     bill +=15


with snack2:
   if st.checkbox('ice cream $20'):
      st.success('Ok Done')
      bill +=20

   if st.checkbox('gummy bears $10'):
     st.success('Ok Done')
     bill += 10

with snack3:
   
   if st.checkbox('digestives $20'):
      st.success('Ok Done')
      bill += 20

   if st.checkbox('rich tea $10'):
     st.success('Ok Done')
     bill += 10



st.image('https://th.bing.com/th/id/OIP.vAtkdVz2LPstfg-piDEKkQHaFj?w=216&h=180&c=7&r=0&o=7&dpr=1.5&pid=1.7&rm=3')


st.subheader('fruit Categories')


fruit1,fruit2,fruit3 = st.columns(3)



with fruit1:
    if st.checkbox('apple $5'):
      st.success('Ok Done')
      bill += 5

    if st.checkbox('mango $10'):
     st.success('Ok Done')
     bill += 10


with fruit2:
   if st.checkbox('bannana $10'):
      st.success('Ok Done')
      bill += 10

   if st.checkbox('dragon furit $10'):
     st.success('Ok Done')
     bill +=10

with fruit3:
   
   if st.checkbox('pear $20'):
      st.success('Ok Done')
      bill += 20
   

   if st.checkbox('grape $10'):
     st.success('Ok Done')
     bill += 10


if st.button('Check my bill'):
   st.write('Your bill is',bill,'dollars')