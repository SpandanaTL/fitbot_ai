/* FitBot AI Frontend Controller */

const sidebar = document.getElementById("sidebar");
const sidebarOverlay = document.getElementById("sidebarOverlay");
const openSidebarBtn = document.getElementById("openSidebarBtn");
const closeSidebarBtn = document.getElementById("closeSidebarBtn");

const newChatBtn = document.getElementById("newChatBtn");
const welcomeScreen = document.getElementById("welcomeScreen");
const chatThread = document.getElementById("chatThread");
const chatScroll = document.getElementById("chatScroll");
const chatForm = document.getElementById("chatForm");
const chatInput = document.getElementById("chatInput");
const sendBtn = document.getElementById("sendBtn");

const profileForm = document.getElementById("profileForm");
const profName = document.getElementById("profName");
const profAge = document.getElementById("profAge");
const profLevel = document.getElementById("profLevel");
const profGoal = document.getElementById("profGoal");
const profileToast = document.getElementById("profileToast");
const activeProfilePill = document.getElementById("activeProfilePill");

const navButtons = document.querySelectorAll(".nav-btn");
const starterCards = document.querySelectorAll(".starter-card");

function openSidebar() {
  sidebar.classList.add("open");
  sidebarOverlay.classList.add("open");
}

function closeSidebar() {
  sidebar.classList.remove("open");
  sidebarOverlay.classList.remove("open");
}

function escapeHtml(text) {
  return String(text)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

function formatMessageText(text) {
  let safe = escapeHtml(text);
  safe = safe.replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>");
  safe = safe.replace(/\*(.+?)\*/g, "<em>$1</em>");
  return safe;
}

function formatServerRenderedMessages() {
  document.querySelectorAll(".msg-bubble[data-raw]").forEach((el) => {
    const raw = el.getAttribute("data-raw") || "";
    el.innerHTML = formatMessageText(raw);
    el.removeAttribute("data-raw");
  });
}

function showChatThread() {
  welcomeScreen.classList.add("hidden");
  chatThread.classList.remove("hidden");
}

function showWelcomeScreen() {
  chatThread.innerHTML = "";
  chatThread.classList.add("hidden");
  welcomeScreen.classList.remove("hidden");
}

function appendMessage(text, sender) {
  showChatThread();

  const row = document.createElement("div");
  row.className = `chat-row ${sender === "user" ? "user-row" : "bot-row"}`;

  const avatar = document.createElement("div");
  avatar.className = `avatar ${sender === "user" ? "user-avatar" : "bot-avatar"}`;
  avatar.textContent = sender === "user" ? "You" : "AI";

  const content = document.createElement("div");
  content.className = "msg-content";

  const bubble = document.createElement("div");
  bubble.className = "msg-bubble";
  bubble.innerHTML = sender === "user" ? escapeHtml(text) : formatMessageText(text);

  content.appendChild(bubble);
  row.appendChild(avatar);
  row.appendChild(content);
  chatThread.appendChild(row);

  chatScroll.scrollTop = chatScroll.scrollHeight;
}

function updateProfilePill(profile) {
  if (!profile) return;
  activeProfilePill.textContent = `${profile.experience} \u2022 ${profile.goal} \u2022 Age ${profile.age}`;
}

async function sendMessage(text) {
  const trimmed = text.trim();
  if (!trimmed) return;

  appendMessage(trimmed, "user");
  sendBtn.disabled = true;

  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: trimmed }),
    });
    const data = await response.json();
    if (!response.ok) {
      appendMessage(data.error || "Unable to process your request.", "bot");
    } else {
      appendMessage(data.reply, "bot");
      updateProfilePill(data.profile);
    }
  } catch (err) {
    appendMessage("Connection error: Please make sure the Flask server is running.", "bot");
  } finally {
    sendBtn.disabled = false;
    chatInput.focus();
  }
}

// Auto-resize textarea and submit on Enter (Shift+Enter for newline)
chatInput.addEventListener("input", () => {
  chatInput.style.height = "auto";
  chatInput.style.height = `${Math.min(chatInput.scrollHeight, 140)}px`;
});

chatInput.addEventListener("keydown", (event) => {
  if (event.key === "Enter" && !event.shiftKey) {
    event.preventDefault();
    chatForm.requestSubmit();
  }
});

chatForm.addEventListener("submit", (event) => {
  event.preventDefault();
  const msg = chatInput.value;
  chatInput.value = "";
  chatInput.style.height = "auto";
  sendMessage(msg);
});

navButtons.forEach((btn) => {
  btn.addEventListener("click", () => {
    navButtons.forEach((b) => b.classList.remove("active"));
    btn.classList.add("active");
    closeSidebar();
    sendMessage(btn.dataset.prompt);
  });
});

starterCards.forEach((card) => {
  card.addEventListener("click", () => {
    sendMessage(card.dataset.prompt);
  });
});

newChatBtn.addEventListener("click", async () => {
  try {
    await fetch("/api/clear", { method: "POST" });
  } catch (err) {
    // Still reset UI
  }
  navButtons.forEach((b) => b.classList.remove("active"));
  showWelcomeScreen();
  closeSidebar();
  chatInput.focus();
});

profileForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  const payload = {
    name: profName.value.trim() || "Member",
    age: Number(profAge.value),
    experience: profLevel.value,
    goal: profGoal.value,
  };

  try {
    const res = await fetch("/api/profile", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const data = await res.json();
    if (!res.ok) {
      profileToast.textContent = data.error || "Invalid profile.";
    } else {
      updateProfilePill(data.profile);
      profileToast.textContent = "Profile saved!";
    }
  } catch (err) {
    profileToast.textContent = "Server unavailable.";
  }
  profileToast.classList.remove("hidden");
  clearTimeout(profileForm._timer);
  profileForm._timer = setTimeout(() => profileToast.classList.add("hidden"), 2400);
});

openSidebarBtn.addEventListener("click", openSidebar);
closeSidebarBtn.addEventListener("click", closeSidebar);
sidebarOverlay.addEventListener("click", closeSidebar);

formatServerRenderedMessages();
if (!chatThread.classList.contains("hidden")) {
  chatScroll.scrollTop = chatScroll.scrollHeight;
}
