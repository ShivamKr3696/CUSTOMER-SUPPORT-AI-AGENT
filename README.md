# 🤖 Techguard / Jarvis - AI Support Chatbot  

An **AI-powered customer support chatbot** built with **Flask, OpenAI, TailwindCSS, and Vanilla JS**.  
This bot handles queries related to **billing, technical, shipping, returns, sales, and general support**.  
If the AI cannot resolve the issue and the user is dissatisfied after a few interactions, it automatically **assigns a representative** and logs the complaint.  

---

## ✨ Features  
- AI support assistant powered by **OpenAI GPT models**  
- Classifies queries into categories: `billing`, `technical`, `shipping`, `returns`, `sales`, `general`  
- Escalates issue to a **human representative** after dissatisfaction + minimum messages  
- Stores complaint logs in **CSV** for tracking  
- Two beautiful **front-end UI options**:  
  - Techguard UI → Tailwind-based glassmorphism design  
  - Jarvis UI → Animated chatbot interface with Lottie animations  
- Supports Hinglish detection (Jarvis mode)  
- Session history stored in Flask session  

---

## 🛠️ Tech Stack  
- **Backend**: Python, Flask  
- **AI**: OpenAI GPT (configurable model)  
- **Frontend**: TailwindCSS, Vanilla JS, Lottie animations  
- **Database**: CSV-based logging (`complaints_log.csv`)  

---

## 📂 Project Structure  
```
.
├── hot_chatbot.py        # Flask backend with AI + escalation logic
├── complaints_log.csv    # Stores complaint records (auto-created)
├── templates/            # HTML templates (if separated)
│   ├── techguard.html    # Glassmorphism support bot UI
│   ├── jarvis.html       # Lottie + Hinglish chatbot UI
├── static/               # CSS/JS (if extracted)
└── README.md             # Documentation
```

---

## 🚀 Getting Started  

### 1️⃣ Clone the repo  
```bash
git clone https://github.com/your-username/ai-support-chatbot.git
cd ai-support-chatbot
```

### 2️⃣ Install dependencies  
```bash
pip install flask openai
```

### 3️⃣ Set environment variables  
Create a `.env` file (or set system environment variables):  
```bash
FLASK_SECRET_KEY=your_secret_key_here
OPENAI_API_KEY=your_openai_api_key_here
PORT=5000
```

### 4️⃣ Run the app  
```bash
python hot_chatbot.py
```
Your bot will be live at: **http://localhost:5000**

---

## 📖 Usage  
- Open the browser → Type your question  
- The bot replies with **brief, helpful answers**  
- Categories are automatically detected (`billing`, `technical`, `shipping`, `returns`, `sales`, `general`)  
- If **Not Satisfied 👎** is clicked:  
  - After minimum messages (default: 5), complaint is escalated  
  - A representative number is shared for that category  
  - Complaint is logged in `complaints_log.csv`  

---

## 🧑‍💻 Customization  
- **Representative Numbers** → Edit in `REP_NUMBERS` dictionary inside `hot_chatbot.py`  
- **Minimum messages before escalation** → Change the `MIN_MESSAGES` value  
- **Model used** → Update `model="gpt-4o-mini"` in the code (can switch to other GPT models)  
- **UI Choice**:  
  - Keep **Techguard UI** (default Tailwind glassmorphism design)  
  - Or replace with **Jarvis UI** (animated Hinglish chatbot with Lottie)  

---

## 📊 Complaint Logs  
All interactions are logged in `complaints_log.csv`:  

| timestamp           | user_id   | query              | response                   | category  | complaint_launched | rep_number    |
|---------------------|-----------|-------------------|----------------------------|-----------|--------------------|--------------|
| 2025-08-25 19:30:00 | 127.0.0.1 | "My bill is wrong" | "Please check your invoice…" | billing   | TRUE               | +91-1111111111 |  

---

## 🔮 Future Improvements  
- Add **database support** (SQLite/Postgres) instead of CSV  
- Enable **voice input/output** for accessibility  
- Deploy on **Render / Railway / Heroku**  
- Add **multi-language support** (English, Hinglish, Hindi, etc.)  

---

## 🤝 Contributing  
Pull requests are welcome!  
1. Fork the repo  
2. Create a feature branch (`git checkout -b feature-xyz`)  
3. Commit changes (`git commit -m "Added new feature"`)  
4. Push to branch (`git push origin feature-xyz`)  
5. Open a Pull Request 🚀  

---

## 📜 License  
This project is licensed under the **MIT License** – free to use & modify.  

---


