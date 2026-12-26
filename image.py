import os
import google.generativeai as genai
import streamlit as st
from dotenv import load_dotenv
from PIL import Image

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
for model in genai.list_models():
  print(model.name, model.supported_generation_methods)

model = genai.GenerativeModel("models/gemini-2.5-flash")

def get_chat_response(input, image):
  if input!="":
    res = model.generate_content([input, image])
  else:
    res = model.generate_content(image)
  return res.text

st.set_page_config(page_title="Chat with Image Demo")
st.header("Gemini Application")

input = st.text_input("Input: ", key="input")
uploaded_file = st.file_uploader("Upload an image", type = ["png", "jpeg", "jpg"])
image = ""

if uploaded_file is not None:
  image = Image.open(uploaded_file)
  st.image(image, caption="Uploaded Image", use_column_width=True)

submit = st.button("Submit")

if submit:
  res = get_chat_response(input, image)
  st.subheader("The Answer is ")
  st.write(res)