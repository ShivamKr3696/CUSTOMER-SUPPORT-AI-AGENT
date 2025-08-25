let user_id = Date.now(); // unique per session
let dissatisfaction = false;

document.getElementById("send-btn").addEventListener("click", sendMessage);
document.getElementById("not-satisfied-btn").addEventListener("click", () => {
    dissatisfaction = true;
    alert("Not satisfied marked for next reply!");
});

function sendMessage() {
    let input = document.getElementById("user-input");
    let message = input.value.trim();
    if (!message) return;

    addMessage(message, "user");
    input.value = "";

    fetch("/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ user_id, message, satisfied: !dissatisfaction })
    })
    .then(res => res.json())
    .then(data => {
        addMessage(data.reply, "bot");
        dissatisfaction = false; // reset after sending
    });
}

function addMessage(text, sender) {
    let chatBox = document.getElementById("chat-box");
    let div = document.createElement("div");
    div.classList.add("msg", sender);
    div.innerText = text;
    chatBox.appendChild(div);
    chatBox.scrollTop = chatBox.scrollHeight;
}
