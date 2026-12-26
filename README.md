# Gemini ChatModel Application

A simple **Generative AI ChatModel project** built with **Google Gemini, Python, Streamlit, and uv**.

This project demonstrates four different ways of working with a Gemini ChatModel:

1. **Basic Chat** – `chat.py`
2. **Chat with History** – `history.py`
3. **Chat with Images** – `image.py`
4. **Chat with Voice** – `voice.py`

---

## 🚀 Features

### 1. Basic Chat — `chat.py`

A simple text-based chatbot.

The user enters a question, and the Gemini model generates a response.

**Flow:**

```text
User Input
    ↓
Gemini ChatModel
    ↓
AI Response
```

---

### 2. Chat with History — `history.py`

This application maintains the conversation history between the user and the AI.

It uses Gemini's chat functionality and Streamlit's `session_state` to display previous conversations.

**Flow:**

```text
User Message
    ↓
Gemini ChatModel
    ↓
AI Response
    ↓
Chat History
```

Example:

```text
You: My name is Bhavitha.
AI: Nice to meet you!

You: What is my name?
AI: Your name is Bhavitha.
```

---

### 3. Chat with Image — `image.py`

This application allows the user to upload an image and ask questions about it.

The Gemini model can process both the **image and text prompt**.

For example, an invoice image can be uploaded and the user can ask:

```text
"What is the total amount?"
```

**Flow:**

```text
Image + User Question
        ↓
   Gemini Model
        ↓
    AI Response
```

---

### 4. Chat with Voice — `voice.py`

This application allows users to interact with Gemini using both text and voice.

Users can either type their questions or record them using the microphone. Gemini processes the input and generates a response.

The application also converts the generated text response into speech using **Google Text-to-Speech (gTTS)**.

**Features:**

- Text-based question input.
- Voice-based question input.
- AI-generated responses using Gemini.
- Text-to-speech conversion for voice output.

**Flow:**

```text
Text Input / Voice Input
          ↓
     Gemini Model
          ↓
      AI Response
          ↓
     Text-to-Speech
          ↓
      Voice Output
```

---

## 🛠️ Technologies Used

- Python
- Google Gemini
- Streamlit
- python-dotenv
- Pillow
- gTTS
- uv

---

## 📁 Project Structure

```text
chatmodel/
│
├── chat.py
├── history.py
├── image.py
├── voice.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
cd chatmodel
```

### 2. Create a virtual environment using uv

```bash
uv venv
```

Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

If you have a `requirements.txt` file:

```bash
uv pip install -r requirements.txt
```

---

## 🔑 API Key Setup

Create a `.env` file in the project directory:

```env
GOOGLE_API_KEY=your_google_api_key
```

The application loads the API key using `python-dotenv`.

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

**Do not upload your `.env` file to GitHub.**

Add this to `.gitignore`:

```text
.env
.venv/
__pycache__/
```

---

## ▶️ Running the Applications

### Basic Chat

```bash
uv run streamlit run chat.py
```

### Chat with History

```bash
uv run streamlit run history.py
```

### Chat with Image

```bash
uv run streamlit run image.py
```

### Chat with Voice

```bash
uv run streamlit run voice.py
```

After running the command, Streamlit will open the application in your browser.

---

## 🧠 What I Learned

Through this project, I learned:

- How to connect a Gemini model with Python.
- How to use `generate_content()`.
- How to create a conversational chat using `start_chat()`.
- How to maintain chat history using Streamlit `session_state`.
- How to send images to a multimodal Gemini model.
- How to process voice input and generate AI responses.
- How to convert text responses into speech using gTTS.
- How to build simple AI applications using Streamlit.
- How to manage Python environments and dependencies using `uv`.
- How to use environment variables for API keys.

---

## 📌 Future Improvements

- Add conversation history persistence.
- Add a clear-chat button.
- Improve the UI.
- Add PDF/document support.
- Support multiple languages for voice input and output.
- Add invoice information extraction.
- Migrate to the latest Google GenAI SDK.

---

## 👩‍💻 Author

**Bhavitha**

This project was created as part of my learning journey in **Generative AI and AI application development**.