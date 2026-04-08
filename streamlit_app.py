import streamlit as st
from agentic_work import get_blog

st.title("Celeb Researcher🤵")
st.write(
    "Look for any celeb, sportstar here.."
    "Will let u know more instead of googling it😉"
)

text = st.text_area('Enter Name and profession below and any infor you would like to add like things to cover:', height=100) 
submit = st.button('Generate')

st.write("Output ✨:")
if submit:
    st.write(get_blog(text).raw)