💬 Chat With Me | AI-Powered Conversational Assistant

Chat With Me is an AI-powered conversational chatbot built with Python, Streamlit, LangChain, and Groq API. It provides a clean and interactive chat interface where users can ask questions, explore ideas, learn new topics, and get AI-generated responses in real time.

The application uses Groq's high-performance LLM inference to deliver fast and intelligent responses.

✨ Features

🤖 AI-powered conversational experience

⚡ Real-time streaming responses

💬 Interactive chat interface

🧠 Conversation history management

🔍 Search messages within conversations

📥 Download conversation history

🆕 Start a new conversation anytime

🔐 Secure API key management using environment variables

🎨 Clean and responsive Streamlit UI

🛠️ Tech Stack

Programming Language: Python

Frontend: Streamlit

LLM Framework: LangChain

AI Model: GPT-OSS 120B (via Groq API)

Environment Management: Python-dotenv

📂 Project Structure

Chat-With-Me/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md

⚙️ Installation & Setup

1. Clone the Repository

git clone https://github.com/YOUR_USERNAME/Chat-With-Me.git

2. Navigate to the Project Directory

cd Chat-With-Me

3. Install Dependencies

python -m pip install -r requirements.txt

4. Configure Environment Variables

Create a .env file in the root directory and add your Groq API key:

GROQ_API_KEY=your_groq_api_key

Get your API key from Groq Console.

5. Run the Application

python -m streamlit run app.py

The application will open in your browser at:

http://localhost:8501

🔐 Environment Variables

Variable

Description

GROQ_API_KEY

API key required to access Groq's LLM service

Note: Never share or upload your API key to GitHub.

🚀 Live Demo

Coming Soon...

🔮 Future Improvements

Persistent conversation storage

Multiple AI model support

Chat export in PDF format

Advanced AI features and customization

Improved conversation management

👨‍💻 Developer

Sohel Mahamud

AI/ML Enthusiast | Python Developer

⭐ If you find this project interesting, consider giving it a star!
