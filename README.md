# 🤖 AI Chat Studio – AI-Powered Chat Application

An interactive AI chatbot built using **Python, Streamlit, and Groq API**. This application allows users to interact with an LLM, maintain conversational context, customize AI behaviour, and monitor token consumption through a simple and interactive web interface.

🌐 **Live Application:** [Add Your Deployed Streamlit URL]

📂 **GitHub Repository:** [Add Your GitHub Repository URL]

---

## 🚀 Features

- **AI-Powered Conversations:** Interact with an LLM through the Groq API.
- **Conversation History:** Maintain previous user and assistant messages during a session.
- **Custom Instructions:** Customize the AI's behaviour and response style.
- **Adjustable Model Parameters:** Configure temperature and maximum completion tokens.
- **Context Management:** Control how many previous conversation exchanges are sent to the model.
- **Quick Prompts:** Use predefined prompts to start conversations quickly.
- **Token Usage Dashboard:** Monitor input, output, and total token consumption.
- **Chat Export:** Download conversation history in JSON format.
- **Clear Chat History:** Reset the current conversation and token counters.
- **Error Handling:** Handle common API errors such as authentication failures, rate limits, and connection issues.
- **Interactive UI:** A clean and responsive chatbot interface built with Streamlit.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Interactive web interface |
| Groq API | LLM API integration |
| Groq Python SDK | API communication |
| Llama-compatible chat model | AI response generation |
| python-dotenv | Environment variable management |
| JSON | Conversation history export |

---

## 🏗️ Application Architecture

```text
              USER
                |
                v
          STREAMLIT UI
                |
                v
       PYTHON APPLICATION
                |
        +-------+-------+
        |               |
        v               v
  CUSTOM SETTINGS   CHAT HISTORY
        |               |
        +-------+-------+
                |
                v
             GROQ API
                |
                v
             LLM MODEL
                |
                v
        GENERATED RESPONSE
                |
                v
        UPDATE CHAT HISTORY
                |
                v
          DISPLAY RESPONSE
```

---

## 📁 Project Structure

```text
AI-Chat-Application/
│
├── app.py
├── .env
├── .gitignore
└── requirements.txt
```

| File | Description |
|---|---|
| `app.py` | Main Streamlit application |
| `.env` | Stores API credentials and model configuration locally |
| `.gitignore` | Excludes sensitive and unnecessary files |
| `requirements.txt` | Contains project dependencies |

---

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-Chat-Application.git
```

### 2. Navigate to the project directory

```bash
cd AI-Chat-Application
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root directory.

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=your_available_groq_model
```

Obtain your API key from:

https://console.groq.com/keys

Replace the model value with a chat model available in your Groq account.

### 5. Run the application

```bash
streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

---

## 💡 How to Use

1. Open the application.
2. Enter a question in the chat input field.
3. Receive an AI-generated response.
4. Continue the conversation using previous context.
5. Open the sidebar to customize AI instructions.
6. Adjust temperature and maximum completion tokens.
7. Monitor token consumption through the dashboard.
8. Export your conversation as a JSON file.
9. Clear the conversation whenever required.

---

## 🧪 Testing

The application can be tested using the following scenarios:

| Test Case | Expected Result |
|---|---|
| Basic question | AI generates a response |
| Follow-up question | AI understands previous context |
| Custom instructions | AI follows updated instructions |
| Temperature adjustment | Updated parameter is passed to the API |
| Token monitoring | Usage information is displayed |
| Chat export | JSON file is downloaded |
| Clear conversation | Chat history and counters are reset |
| Invalid API key | Authentication error is displayed |
| Network failure | Connection error is handled |
| Invalid model | API error is displayed |

---

## ☁️ Deployment

The application is hosted using **Streamlit Community Cloud**.

Deployment workflow:

1. Push the project to GitHub.
2. Connect the GitHub repository to Streamlit Community Cloud.
3. Configure `GROQ_API_KEY` and `GROQ_MODEL` using Streamlit Secrets.
4. Deploy the application.
5. Access the application using its public URL.

---

## 🔐 Security Considerations

- API credentials are stored using environment variables or Streamlit Secrets.
- `.env` is excluded from Git using `.gitignore`.
- API credentials should never be committed to a public repository.
- Public deployments should include appropriate access controls and usage limits.

---

## 📌 Current Limitations

- Conversation history is maintained using Streamlit Session State.
- Chat history is not permanently stored in a database.
- Conversations may be lost when the session resets.
- User authentication and persistent multi-user chat storage are not currently implemented.

---

## 🔮 Future Enhancements

- Persistent conversation storage using MongoDB or SQLite.
- Multiple chat sessions.
- User authentication.
- Response regeneration.
- Copy-to-clipboard functionality.
- User feedback and response ratings.
- Improved API usage and cost management.

---

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Integrating LLM APIs with Python applications.
- Working with API authentication and environment variables.
- Managing system, user, and assistant messages.
- Implementing conversational context and chat history.
- Configuring model parameters.
- Monitoring token consumption.
- Handling API errors.
- Building interactive applications using Streamlit.
- Deploying AI-powered applications using Streamlit Community Cloud.

---

## 👨‍💻 Author

**Adhi Narayan J**

Generative AI Intern – Codomax

GitHub: [My GitHub Profile](https://github.com/toji166)


---

⭐ If you find this project interesting, consider giving the repository a star!
