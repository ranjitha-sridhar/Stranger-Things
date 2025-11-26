function sendMessage() {
    const userInput = document.getElementById("user-input").value;
    if (!userInput) return;

    const chatBox = document.getElementById("chat-box");

    // Display user message
    const userMsgDiv = document.createElement("div");
    userMsgDiv.className = "user-msg";
    userMsgDiv.textContent = "You: " + userInput;
    chatBox.appendChild(userMsgDiv);

    // Send to server
    fetch("/get_response", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ mood: userInput })
    })
    .then(response => response.json())
    .then(data => {
        const botMsgDiv = document.createElement("div");
        botMsgDiv.className = "bot-msg";
        botMsgDiv.innerHTML = "Bot: " + data.response;
        chatBox.appendChild(botMsgDiv);

        if (data.gif) {
            const gifImg = document.createElement("img");
            gifImg.src = data.gif;
            gifImg.style.width = "100%";
            gifImg.style.borderRadius = "10px";
            chatBox.appendChild(gifImg);
        }

        chatBox.scrollTop = chatBox.scrollHeight;
    });

    document.getElementById("user-input").value = "";
}
