const output = document.getElementById("output");
const analyzeBtn = document.getElementById("analyzeBtn");
const topBtn = document.getElementById("topBtn");
const themeToggle = document.getElementById("themeToggle");

/* DARK MODE SETUP */
if (window.matchMedia("(prefers-color-scheme: dark)").matches) {
    document.body.classList.add("dark");
    themeToggle.checked = true;
}

themeToggle.addEventListener("change", () => {
    document.body.classList.toggle("dark");
    showToast(themeToggle.checked ? "Dark mode enabled" : "Light mode enabled");
});

/* TOAST NOTIFICATIONS */
function showToast(message, type = "success") {
    const toast = document.createElement("div");
    toast.className = "toast " + (type === "error" ? "error" : "");
    toast.textContent = message;

    document.getElementById("toast").appendChild(toast);

    setTimeout(() => toast.remove(), 3500);
}

/* API CALL WRAPPER */
async function fetchAPI(endpoint) {
    const text = document.getElementById("json").value.trim();
    const strategy = document.getElementById("strategy").value;

    if (!text) return showToast("Please enter JSON.", "error");

    let tasks;
    try {
        tasks = JSON.parse(text);
    } catch {
        return showToast("Invalid JSON format!", "error");
    }

    output.innerHTML = `<div class="loading fade-in">⏳ Analyzing...</div>`;

    try {
        const res = await fetch(`http://127.0.0.1:8000/api/tasks/${endpoint}/`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ tasks, strategy }),
        });

        if (!res.ok) return showToast("Backend error!", "error");

        const data = await res.json();
        displayResults(data);
        showToast("Analysis successful!");
    } catch {
        showToast("Server connection failed!", "error");
    }
}

/* DISPLAY RESULTS */
function displayResults(tasks) {
    output.innerHTML = "";

    tasks.forEach(t => {
        output.innerHTML += `
            <div class="glass result-card fade-in">
                <div class="task-title">${t.title}</div>
                <div class="score">Score: ${t.score}</div>
                <div class="details">
                    ${t.explanation}<br><br>
                    <b>Due:</b> ${t.due_date} |
                    <b>Hours:</b> ${t.estimated_hours} |
                    <b>Importance:</b> ${t.importance}
                </div>
            </div>
        `;
    });
}

analyzeBtn.onclick = () => fetchAPI("analyze");
topBtn.onclick = () => fetchAPI("suggest");
