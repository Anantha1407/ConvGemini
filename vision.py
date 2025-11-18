import streamlit as st
import os
from google import genai
import dotenv
from PIL import Image

dotenv.load_dotenv()


client = genai.Client()
def get_gemini_response(question,image):
    if question!=" ":
        response=client.models.generate_content(
        model='gemini-2.5-flash', contents=[question,image]
        )
    else:
        response=client.models.generate_content(
        model='gemini-2.5-flash', contents=image)
    return response.text

st.set_page_config(page_title="Chat with Gemini", page_icon=":robot_face:")

st.title("Chat with Gemini")
question=st.text_input("Ask a question:",key="input")
file=st.file_uploader("Upload an image",type=["jpg","png","jpeg"])
image=""
if file is not None:
    image=Image.open(file)
    st.image(image,use_container_width=True,caption=file.name)
submit=st.button("Submit")

if submit:
    response=get_gemini_response(question,image)
    st.write(response)