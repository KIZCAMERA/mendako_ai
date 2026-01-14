const tako = document.getElementById("tako");
const text = document.getElementById("thoughtText");
const bubble = document.getElementById("thought");
const input = document.getElementById("userInput");
const sendBtn = document.getElementById("sendBtn");
const message = document.getElementById("thought");


/* ===== 初期状態 ===== */
message.classList.add("hidden");
text.textContent = "";
sendBtn.disabled = true;

/* ===== タコをクリック ===== */
tako.addEventListener("click", () => {
  text.textContent = "なぁに？";
  bubble.classList.remove("hidden");

  tako.classList.remove("wobble");
  void tako.offsetWidth;
  tako.classList.add("wobble");

  setTimeout(() => {
    bubble.classList.add("hidden");
    tako.classList.remove("wobble");
  }, 3500);
});

/* ===== 入力処理 ===== */
sendBtn.addEventListener("click", sendMessage);

input.addEventListener("keydown", (e) => {
  if (e.key === "Enter") {
    e.preventDefault();
    sendMessage();
  }
});

input.addEventListener("input", () => {
  sendBtn.disabled = input.value.trim() === "";
});

async function sendMessage() {
  if (sendBtn.disabled) return;

  const userMessage = input.value.trim();
  if (userMessage === "") return;

  input.value = "";
  sendBtn.disabled = true;
  input.disabled = true;

  text.textContent = "きいてるよぉ～";
  bubble.classList.remove("hidden");

  try {
    const response = await fetch("/chat", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        text: userMessage
      })
    });

    const data = await response.json();
    text.textContent = data.reply ?? "なにか言ったぁ？";

  } catch (e) {
    console.error(e);
    text.textContent = "泡をふいている";
  } finally {
    sendBtn.disabled = false;
    input.disabled = false;
    input.focus();

    setTimeout(() => {
      bubble.classList.add("hidden");
    }, 5000);
  }
}


