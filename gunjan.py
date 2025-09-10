import streamlit as st
import time
from chatgpt import answer

st.title(":blue[GYAANI DEVI]")
st.title("📚 Ask any questions 📖")
st.markdown(
    """
    <style>
    .stApp {
        background-color: lightblue;
    }
    </style>
    """,
    unsafe_allow_html=True
)

user_input = st.text_area("ask the question:")
btn=st.button("submit")
if btn:
    with st.spinner("Loading........"):
      time.sleep(5)
      answer=answer(user_input)
      st.write(answer)
    st.write(answer)
