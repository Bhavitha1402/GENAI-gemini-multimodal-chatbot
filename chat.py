import os
from dotenv import load_dotenv
import google.generativeai as genai
import streamlit as st

load_dotenv()

genai.configure(api_key = os.getenv("GOOGle_API_KEY"))
for model in genai.list_models():
  print(model.name, model.supported_generation_methods)

model = genai.GenerativeModel("models/gemini-2.5-flash")

def get_model_response(question):
  res = model.generate_content(question)
  return res.text

st.set_page_config(page_title="Chat Demo")
st.header("Gemini Chat Model Application")

input = st.text_input("Input: ", key="input")
submit = st.button("Submit")

if submit:
  res = get_model_response(input)
  st.subheader("The Answer is ")
  st.write(res)