import os
import google.generativeai as genai
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
for model in genai.list_models():
  print(model.name, model.supported_generation_methods)

model = genai.GenerativeModel("models/gemini-2.5-flash")
chat = model.start_chat(history=[])

def get_chat_response(question):
  res = chat.send_message(question, stream=True)
  return res

st.set_page_config(page_title="Chat Demo with History")
st.header("Gemini Application with History")

if 'chat_history' not in st.session_state:
  st.session_state['chat_history'] = []

input = st.text_input("Input: ", key="input")
submit = st.button("Submit")

if submit and input:
  res = get_chat_response(input)
  st.session_state['chat_history'].append(('You', input))
  st.subheader("The Answer is ")
  ai_reply = ""
  for chunk in res:
    st.write(chunk.text)
    ai_reply += chunk.text
  st.session_state['chat_history'].append(('AI', ai_reply))
st.subheader("The Chat History is ")

for role, text in st.session_state['chat_history']:
  st.write(f"{role}: {text}")