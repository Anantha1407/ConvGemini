import streamlit as st
import os
from google import genai
import dotenv

dotenv.load_dotenv()


client = genai.Client()
def get_gemini_response(question):
    response=client.models.generate_content(
    model='gemini-2.5-flash', contents=question
)
    return response.text

st.set_page_config(page_title="Chat with Gemini", page_icon=":robot_face:")

st.title("Chat with Gemini")
question=st.text_input("Ask a question:",key="input")
submit=st.button("Submit")

if submit:
    response=get_gemini_response(question)
    st.write(response)