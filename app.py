
# =======================================================================================================================================



# hot_chatbot.py
import os, re, csv, json
from datetime import datetime
from flask import Flask, request, session, render_template_string, jsonify
from openai import OpenAI

# ---------- CONFIG ----------
APP_SECRET = os.getenv("FLASK_SECRET_KEY", "dev_secret_change_me")
API_KEY = os.getenv("OPENAI_API_KEY", "")
MIN_MESSAGES = 5  # representative assign threshold (user messages count)

REP_NUMBERS = {
    "billing": "+91-1111111111",
    "technical": "+91-2222222222",
    "shipping": "+91-3333333333",
    "returns": "+91-4444444444",
    "sales": "+91-5555555555",
    "general": "+91-0000000000",
}

LOG_FILE = "complaints_log.csv"

# ---------- APP ----------
app = Flask(__name__)
app.secret_key = APP_SECRET
client = OpenAI(api_key=API_KEY) if API_KEY else None

# ensure CSV
if not os.path.exists(LOG_FILE):
    with open(LOG_FILE, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow(["timestamp","user_id","query","response","category","complaint_launched","rep_number"])

SYSTEM_PROMPT = (
    "You are a professional, polite support assistant. "
    "Answer briefly (<= 80 words), specific and helpful. "
    "Classify the user's issue into one of: billing, technical, shipping, returns, sales, general. "
    "At the END of your reply, on a NEW line, append JSON exactly like: {\"category\": \"billing|technical|shipping|returns|sales|general\"}."
)

# ---------- HTML  ----------
PAGE = """
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1" />
<title>Support Bot ✨</title>
<script src="https://cdn.tailwindcss.com"></script>
<style>
  .glass { background: rgba(255,255,255,0.10); backdrop-filter: blur(10px); }
  .bubble { animation: fadeIn .25s ease; }
  @keyframes fadeIn { from {opacity:0; transform: translateY(6px)} to {opacity:1; transform:none} }
  .typing-dot { width:7px; height:7px; border-radius:9999px; animation: bounce 1s infinite; }
  .typing-dot:nth-child(2){ animation-delay:.15s } .typing-dot:nth-child(3){ animation-delay:.3s }
  @keyframes bounce { 0%, 80%, 100%{ transform:translateY(0)} 40%{ transform:translateY(-6px)} }
</style>
</head>
<body class="min-h-screen bg-gradient-to-br from-fuchsia-600 via-rose-500 to-amber-400">
  <div class="max-w-3xl mx-auto p-4 md:p-8">
    <!-- Header / Avatar -->
    <div class="glass rounded-3xl p-4 md:p-6 shadow-xl text-white border border-white/20">
      <div class="flex items-center gap-4">
        <img src="{{avatar_url}}" alt="avatar" class="w-14 h-14 md:w-16 md:h-16 rounded-2xl ring-4 ring-white/30 object-cover shadow-lg" />
        <div>
          <h1 class="text-2xl md:text-3xl font-bold leading-tight">Hi, I'm Techguard — your support assistant 💖</h1>
          <p class="text-white/80 text-sm md:text-base">Ask anything about billing, technical, shipping, returns, sales… I’ve got you.</p>
        </div>
      </div>
      <div class="mt-3 text-xs md:text-sm text-white/70">
        Messages this session: <b>{{user_count}}</b> • Rep assigned after <b>{{min_messages}}</b> user messages + dissatisfaction.
      </div>
    </div>

    <!-- Chat card -->
    <div class="glass rounded-3xl p-4 md:p-6 mt-5 shadow-xl border border-white/20">
      <div id="chat" class="space-y-3 max-h-[58vh] overflow-y-auto pr-1">
        {% for m in history %}
          {% if m.role == 'user' %}
            <div class="flex justify-end">
              <div class="bubble max-w-[80%] rounded-2xl rounded-br-sm px-4 py-3 bg-rose-600 text-white shadow">
                <div class="text-sm md:text-[15px] whitespace-pre-wrap">{{m.content}}</div>
              </div>
            </div>
          {% else %}
            <div class="flex items-start gap-3">
              <img src="{{avatar_url}}" class="w-9 h-9 rounded-xl ring-2 ring-white/30 object-cover" />
              <div class="bubble max-w-[80%] rounded-2xl rounded-bl-sm px-4 py-3 bg-white/90 text-slate-900 shadow">
                <div class="mb-1 flex items-center gap-2">
                  {% if m.category %}
                    <span class="text-[10px] px-2 py-0.5 rounded-full bg-slate-200 text-slate-700 uppercase tracking-wide">{{m.category}}</span>
                  {% endif %}
                  {% if m.complaint %}
                    <span class="text-[10px] px-2 py-0.5 rounded-full bg-rose-200 text-rose-700">Escalated</span>
                  {% endif %}
                </div>
                <div class="text-sm md:text-[15px] whitespace-pre-wrap">{{m.content}}</div>
              </div>
            </div>
          {% endif %}
        {% endfor %}
      </div>

      <!-- typing indicator -->
      <div id="typing" class="hidden mt-3 pl-12">
        <div class="flex items-center gap-2">
          <div class="typing-dot bg-slate-800/70"></div>
          <div class="typing-dot bg-slate-800/70"></div>
          <div class="typing-dot bg-slate-800/70"></div>
        </div>
      </div>

      <!-- Input -->
      <form id="askForm" class="mt-4" autocomplete="off">
        <div class="flex gap-2">
          <input id="q" name="q" class="flex-1 px-4 py-3 rounded-2xl bg-white/90 border border-white/40 outline-none focus:ring-2 focus:ring-fuchsia-400 text-sm md:text-base" placeholder="Type your question…" />
          <button class="px-4 py-3 rounded-2xl bg-fuchsia-600 hover:bg-fuchsia-700 text-white text-sm md:text-base shadow">Send</button>
        </div>
        <div class="mt-2 flex items-center gap-3">
          <button id="notBtn" type="button" class="px-3 py-2 rounded-xl bg-white/20 text-white border border-white/30 hover:bg-white/30 text-xs md:text-sm">Not satisfied 👎</button>
          <span class="text-white/80 text-xs md:text-sm">Enter to send • Shift+Enter for newline</span>
          <form method="post" action="/reset" class="ml-auto">
            <button class="px-3 py-2 rounded-xl bg-white/20 text-white border border-white/30 hover:bg-white/30 text-xs md:text-sm">Reset</button>
          </form>
        </div>
      </form>
    </div>

    <div class="text-white/80 text-center text-xs mt-4">Logs: <code>{{log_file}}</code></div>
  </div>

<script>
  const chat = document.getElementById('chat');
  const typing = document.getElementById('typing');
  const form = document.getElementById('askForm');
  const input = document.getElementById('q');
  const notBtn = document.getElementById('notBtn');
  let dissatisfied = false;

  function addMsg(text, role, category="", complaint=false){
    const wrap = document.createElement('div');
    if(role === 'user'){
      wrap.className = "flex justify-end";
      wrap.innerHTML = '<div class="bubble max-w-[80%] rounded-2xl rounded-br-sm px-4 py-3 bg-rose-600 text-white shadow"><div class="text-sm md:text-[15px] whitespace-pre-wrap"></div></div>';
      wrap.querySelector('div > div').textContent = text;
    } else {
      wrap.className = "flex items-start gap-3";
      wrap.innerHTML = `
        <img src="{{avatar_url}}" class="w-9 h-9 rounded-xl ring-2 ring-white/30 object-cover" />
        <div class="bubble max-w-[80%] rounded-2xl rounded-bl-sm px-4 py-3 bg-white/90 text-slate-900 shadow">
          <div class="mb-1 flex items-center gap-2">
            ${category ? '<span class="text-[10px] px-2 py-0.5 rounded-full bg-slate-200 text-slate-700 uppercase tracking-wide">'+category+'</span>' : ''}
            ${complaint ? '<span class="text-[10px] px-2 py-0.5 rounded-full bg-rose-200 text-rose-700">Escalated</span>' : ''}
          </div>
          <div class="text-sm md:text-[15px] whitespace-pre-wrap"></div>
        </div>`;
      wrap.querySelector('div > div:last-child').textContent = text;
    }
    chat.appendChild(wrap);
    chat.scrollTop = chat.scrollHeight;
  }

  // Enter submits, Shift+Enter newline
  input.addEventListener('keydown', (e) => {
    if(e.key === 'Enter' && !e.shiftKey){
      e.preventDefault();
      form.requestSubmit();
    }
  });

  notBtn.addEventListener('click', () => {
    dissatisfied = true;
    notBtn.textContent = "Not satisfied marked ✅";
    setTimeout(()=> notBtn.textContent = "Not satisfied 👎", 1500);
  });

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const text = input.value.trim();
    if(!text) return;
    addMsg(text, 'user');
    input.value = '';
    typing.classList.remove('hidden');

    const res = await fetch('/chat', {
      method:'POST',
      headers:{'Content-Type':'application/json'},
      body: JSON.stringify({ message: text, dissatisfied })
    });
    const data = await res.json();
    typing.classList.add('hidden');
    addMsg(data.reply, 'assistant', data.category || "", data.complaint || false);
    dissatisfied = false;
  });
</script>
</body>
</html>
"""

# ---------- HELPERS ----------
def parse_category(content: str) -> str:
    m = re.search(r"\{.*\}", content, re.S)
    cat = "general"
    if m:
        try:
            cat = json.loads(m.group(0)).get("category", "general").lower()
        except:
            pass
    return cat if cat in REP_NUMBERS else "general"

def log_interaction(user_id, q, a, category, complaint, rep):
    with open(LOG_FILE, "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([datetime.now(), user_id, q, a, category, complaint, rep])

# ---------- ROUTES ----------
@app.route("/", methods=["GET"])
def home():
    session.setdefault("history", [])
    session.setdefault("user_count", 0)
    session.setdefault("escalated", False)
    return render_template_string(
        PAGE,
        history=session["history"],
        user_count=session["user_count"],
        min_messages=MIN_MESSAGES,
        log_file=LOG_FILE,
        avatar_url="https://images.unsplash.com/photo-1517841905240-472988babdf9?q=80&w=400&auto=format&fit=crop",  # replace with your own
    )

@app.route("/reset", methods=["POST"])
def reset():
    session.clear()
    return ("", 204)

@app.route("/chat", methods=["POST"])
def chat_route():
    session.setdefault("history", [])
    session.setdefault("user_count", 0)
    session.setdefault("escalated", False)

    data = request.get_json(force=True)
    user_msg = (data.get("message") or "").strip()
    dissatisfied = bool(data.get("dissatisfied"))

    if not user_msg:
        return jsonify({"reply": "Please type a message."})

    # Build conversation context from history (short)
    def hist_to_messages():
        msgs = [{"role":"system","content":SYSTEM_PROMPT}]
        for m in session["history"][-8:]:  # recent turns
            msgs.append({"role": m["role"], "content": m["content"]})
        msgs.append({"role":"user","content": user_msg})
        return msgs

    # Call model
    if not client:
        assistant_text = "⚠️ OPENAI_API_KEY not set. Set it and restart."
    else:
        try:
            resp = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=hist_to_messages(),
                temperature=0.3,
            )
            assistant_text = resp.choices[0].message.content
        except Exception as e:
            assistant_text = f"Sorry, there was an error contacting the AI: {e}\n" + '{"category": "general"}'

    category = parse_category(assistant_text)

    # increment message count
    session["user_count"] = session.get("user_count", 0) + 1

    # dissatisfaction handling & escalation threshold
    complaint = False
    rep_number = ""
    if dissatisfied and session["user_count"] >= MIN_MESSAGES and not session.get("escalated"):
        rep_number = REP_NUMBERS.get(category, REP_NUMBERS["general"])
        assistant_text += f"\n\n➡ Complaint launched. Please contact our {category.title()} team at {rep_number}"
        complaint = True
        session["escalated"] = True
    elif dissatisfied and session["user_count"] < MIN_MESSAGES:
        remaining = max(0, MIN_MESSAGES - session["user_count"])
        assistant_text += f"\n\n(Thanks for the feedback. A representative can be assigned after {remaining} more message(s).)"

    # update history
    session["history"].append({"role":"user","content": user_msg})
    session["history"].append({"role":"assistant","content": assistant_text, "category": category, "complaint": complaint})

    # log
    user_id = session.get("_id", request.remote_addr or "anon")
    log_interaction(user_id, user_msg, assistant_text, category, complaint, rep_number)

    return jsonify({"reply": assistant_text, "category": category, "complaint": complaint})

# ---------- ENTRY ----------
if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=True)


































# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------




