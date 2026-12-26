import os
import google.generativeai as genai
import streamlit as st
from dotenv import load_dotenv
from gtts import gTTS
from io import BytesIO

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
for model in genai.list_models():
  print(model.name, model.supported_generation_methods)

model = genai.GenerativeModel("models/gemini-2.5-flash")

def get_model_response(question=None, audio_file=None):
  prompt = """
    You are a helpful AI assistant.
    Listen to the user's audio question or read their text question.
    Understand the question and provide a clear, accurate answer.
    Keep the answer simple and easy to understand.
  """

  if audio_file:
    res =  model.generate_content([
      prompt,
      {
        "mime_type": audio_file.type or "audio/wav",
        "data": audio_file.getvalue()
      }
    ])
  else: 
    res = model.generate_content(question)
  return res.text

def text_to_speech(text):
  audio_bytes = BytesIO()
  tts = gTTS(text = text, lang = "en")
  tts.write_to_fp(audio_bytes)
  audio_bytes.seek(0)
  return audio_bytes

st.set_page_config(page_title="Chat with Voice Demo")
st.header("Gemini Chat Model Application")

input = st.text_input("Input: ", key="input")
st.subheader("Or ask using your voice")
audio_file = st.audio_input("Record your question")

submit = st.button("Submit")

if submit:
  if not input.strip() and audio_file is None:
    st.warning("Please enter a question or record the question using voice")
  else:
    with st.spinner("Generating response.."):
      try:
        if audio_file:
          res = get_model_response(audio_file=  audio_file)
        else:
          res = get_model_response(question=input)
        st.subheader("The Answer is ")
        st.write(res)
        with st.spinner("Generating voice..."):
          audio_response = text_to_speech(res)
        st.subheader("Voice Response")
        st.audio(audio_response, format="audio/mp3")
      except Exception as e:
        st.error(f"Error: {e}")