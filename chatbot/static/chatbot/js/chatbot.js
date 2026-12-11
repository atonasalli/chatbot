
const chatBody = document.getElementById("chatBody");
const userInput = document.getElementById("userInput");

function addMessage(message, className) {
    const div = document.createElement("div");

    div.className = className;
    div.textContent = message;

    chatBody.appendChild(div);
    chatBody.scrollTop = chatBody.scrollHeight;
}

function getCookie(name) {
    const cookies = document.cookie.split(";");

    for (let cookie of cookies) {
        const [key, ...value] = cookie.trim().split("=");

        if (key === name) {
            return decodeURIComponent(value.join("="));
        }
    }

    return "";
}

async function sendMessage() {

    const message = userInput.value.trim();

    if (!message) return;

    addMessage(message, "user-message");
    userInput.value = "";

    try {

        const response = await fetch("/chat/", {
            method: "POST",

            headers: {
                "Content-Type":
                    "application/x-www-form-urlencoded",
                "X-CSRFToken": getCookie("csrftoken")
            },

            body: new URLSearchParams({
                message: message
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.response || "Request failed");
        }

        addMessage(data.response, "bot-message");

    } catch (error) {

        addMessage(
            "Unable to connect. Please try again.",
            "bot-message"
        );

    }
}

function sendQuick(message) {
    userInput.value = message;
    sendMessage();
}

userInput.addEventListener("keypress", function(event) {
    if (event.key === "Enter") {
        sendMessage();
    }
});
