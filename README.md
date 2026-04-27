# 🎓 NIET Greater Noida Chatbot

An AI-powered chatbot web application for **Noida Institute of Engineering and Technology (NIET), Greater Noida** built with **Python + Streamlit**.

## ✨ Features

- **Instant Answers** — Courses, fees, placements, admissions, contact info, and more
- **Rule-Based Engine** — Works offline with keyword matching
- **AI Mode (Optional)** — Toggle OpenAI GPT for natural-language responses
- **Modern UI** — Glassmorphism design, gradient chat bubbles, responsive layout
- **Conversation History** — Full chat preserved during the session
- **Export Chat** — Download conversation as a `.txt` file
- **Clear Chat** — One-click reset
- **Sidebar Quick Facts** — Key college stats always visible

## 📁 Project Structure

```
niet-college-chatbot/
├── app.py              # Main Streamlit application
├── data.txt            # College knowledge base
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)

### Steps

```bash
# 1. Clone / navigate to the project folder
cd niet-college-chatbot

# 2. (Recommended) Create a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the chatbot
streamlit run app.py
```

The app will open at **http://localhost:8501**.

## 🤖 AI Mode (Optional)

1. Toggle **Enable AI Mode** in the sidebar.
2. Paste your OpenAI API key.
3. The chatbot will use GPT-3.5-turbo with the college data as context.

> If no API key is provided the chatbot uses rule-based responses — no external API needed.

## 📸 Screenshots

*Screenshots will be added here after running the application.*

## 🔮 Future Improvements

- Voice input / text-to-speech
- Multi-language support (Hindi + English)
- Admin dashboard to update college data
- PDF / document upload for dynamic knowledge base
- Integration with NIET official website APIs
- Mobile-optimized PWA version

## 📄 License

This project is created for educational purposes.

## 🙏 Acknowledgements

- **NIET, Greater Noida** for college information
- **Streamlit** for the web framework
- **OpenAI** for the optional AI capabilities
