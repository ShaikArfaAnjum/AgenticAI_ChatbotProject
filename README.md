# ✨ Gemini AI Chatbot

\<h1 align="center">✨ Gemini AI Chatbot\</h1>

\<h3 align="center">Your Intelligent AI Assistant, Powered by Google Gemini\</h3>

\<p align="center">   A modern, interactive AI chatbot built using Python, Streamlit, and Google's Gemini API.   \<br/>   Ask questions, explore ideas, and experience AI through a beautiful dark-themed interface. \</p>

\<p align="center">   \<img src="[https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge\&logo=python\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/Streamlit-Framework-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white](https://img.shields.io/badge/Streamlit-Framework-FF4B4B?style=for-the-badge\&logo=streamlit\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/Google-Gemini_AI-4285F4?style=for-the-badge&logo=google&logoColor=white](https://img.shields.io/badge/Google-Gemini_AI-4285F4?style=for-the-badge\&logo=google\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/Status-Active-success?style=for-the-badge](https://img.shields.io/badge/Status-Active-success?style=for-the-badge)" /> \</p>

---

## 🌟 About The Project

**Gemini AI Chatbot** is a web-based conversational AI application that allows users to interact with Google's Gemini AI model through a simple and elegant chat interface.

Built with Streamlit and Python, this project combines powerful AI capabilities with a clean, modern UI featuring a dark background, gradient header, chat bubbles, and interactive controls.

Whether you want to ask questions, get explanations, or explore new ideas, Gemini AI Chatbot makes AI interaction simple and accessible.

## 🚀 Features

- 🤖 **AI-Powered Conversations** – Get intelligent responses using Google's Gemini API.
- 🎨 **Modern Dark UI** – Beautiful dark-themed interface with gradient styling.
- 💬 **Interactive Chat Interface** – Clear user and AI message bubbles.
- ⚡ **Real-Time Responses** – Generate AI responses directly through the chat interface.
- 🔄 **New Chat Option** – Clear the current conversation and start fresh.
- 🔐 **Secure API Configuration** – Store your API key in environment variables.
- 📱 **Responsive Layout** – Clean and centered interface designed with Streamlit.

## 🛠️ Tech Stack

| Technology          | Purpose                         |
| ------------------- | ------------------------------- |
| 🐍 Python           | Backend programming             |
| 🎈 Streamlit        | Web application framework       |
| ✨ Google Gemini API | AI response generation          |
| 📦 Google GenAI SDK | Gemini API integration          |
| 🔑 Python-dotenv    | Environment variable management |
| 🎨 Custom CSS       | UI styling and design           |

## 📂 Project Structure

```text
Gemini-AI-Chatbot/
│
├── app.py              # Streamlit frontend application
├── chatbot.py          # Gemini API integration
├── .env                # API key configuration (not committed)
├── .env.example        # Example environment configuration
├── requirements.txt    # Project dependencies
├── .gitignore          # Files excluded from Git
└── README.md           # Project documentation
```

## ⚙️ Getting Started

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/Gemini-AI-Chatbot.git
```

### 2. Navigate to the Project Directory

```bash
cd Gemini-AI-Chatbot
```

### 3. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate it:

**Windows:**

```bash
venv\Scripts\activate
```

\*\* macOS / Linux:\*\*

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Your Gemini API Key

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

**Important:** Never share your API key or upload your `.env` file to GitHub.

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## 🖥️ Application Preview

The application features:

- A gradient Gemini AI header.
- A dark-themed chat window.
- Separate message bubbles for users and AI.
- A simple message input and Send button.
- A New Chat button to clear the current conversation.

### 📸 Screenshots

Add your application screenshots here:

```text
screenshots/
├── home.png
└── chat.png
```

Example Markdown:

```markdown
![Gemini AI Chatbot](screenshots/home.png)
```

## 🔑 Environment Variables

| Variable         | Description                |
| ---------------- | -------------------------- |
| `GEMINI_API_KEY` | Your Google Gemini API key |

## 🔮 Future Enhancements

Some exciting features planned for future versions:

- [ ] Conversation memory and contextual responses.
- [ ] Chat history persistence.
- [ ] Streaming AI responses.
- [ ] Download chat conversations.
- [ ] Voice input and output.
- [ ] Multiple Gemini model selection.
- [ ] Improved error handling and loading animations.
- [ ] Deploy the application online.

## 🔒 Security

- API keys are managed through environment variables.
- Sensitive configuration files should not be committed.
- The `.env` file should always remain private.

## 🤝 Contributing

Contributions are welcome!

1. Fork this repository.
2. Create a new branch.
3. Make your changes.
4. Commit your changes.
5. Push to your branch.
6. Open a Pull Request.

## 👨‍💻 Author

**Your Name**

Python Developer | AI Enthusiast | Aspiring Software Engineer

- GitHub: [@YOUR-USERNAME](https://github.com/YOUR-USERNAME)
- LinkedIn: [Your LinkedIn Profile](https://www.linkedin.com/)

## ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub!

Your support motivates me to build more exciting AI-powered projects.

---

\<p align="center">
&#x20; \<b>✨ Built with Python, Streamlit & Google Gemini AI\</b>
&#x20; \<br/>
&#x20; \<i>Making AI conversations simple, beautiful, and accessible.\</i>
\</p>
