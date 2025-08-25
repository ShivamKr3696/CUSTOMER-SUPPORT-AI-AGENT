# 🤖 Techguard / Jarvis - AI Support Chatbot  

An **AI-powered customer support chatbot** built with **Flask, OpenAI, TailwindCSS, and Vanilla JS**.  
This bot handles queries related to **billing, technical, shipping, returns, sales, and general support**.  
If the AI cannot resolve the issue and the user is dissatisfied after a few interactions, it automatically **assigns a representative** and logs the complaint.  

---

## ✨ Features  

- ✅ AI support assistant powered by **OpenAI GPT models**  
- ✅ Classifies queries into categories: `billing`, `technical`, `shipping`, `returns`, `sales`, `general`  
- ✅ Escalates issue to a **human representative** after dissatisfaction + minimum messages  
- ✅ Stores complaint logs in **CSV** for tracking  
- ✅ Two beautiful **front-end UI options**:
  - **Techguard UI** → Tailwind-based glassmorphism design  
  - **Jarvis UI** → Animated chatbot interface with Lottie animations  
- ✅ Supports Hinglish detection (Jarvis mode)  
- ✅ Session history stored in Flask session  

---

## 🛠️ Tech Stack  

- **Backend**: Python, Flask  
- **AI**: OpenAI GPT (configurable model)  
- **Frontend**:  
  - TailwindCSS (for Techguard UI)  
  - Vanilla JavaScript (for chat handling)  
  - Lottie animations (Jarvis UI)  
- **Database**: CSV-based logging (`complaints_log.csv`)  

---

## 📂 Project Structure  

├── hot_chatbot.py # Flask backend with AI + escalation logic
├── complaints_log.csv # Stores complaint records (auto-created)
├── templates/ # HTML templates (if separated)
│ ├── techguard.html # Glassmorphism support bot UI
│ ├── jarvis.html # Lottie + Hinglish chatbot UI
├── static/ # CSS/JS (if extracted)
└── README.md # Documentation

🧑‍💻 Customization

Representative Numbers → Edit in REP_NUMBERS dictionary in hot_chatbot.py

Minimum messages before escalation → Change MIN_MESSAGES value

Model used → Update model="gpt-4o-mini" in code

UI Choice:

Keep Techguard UI (default Tailwind design)

Or replace with Jarvis UI (animated Hinglish chatbot)

🔮 Future Improvements

Add database support (SQLite/Postgres) instead of CSV
Enable voice input/output for accessibility
Deploy on Render / Railway / Heroku
Add multi-language support (English, Hinglish, Hindi, etc.)
