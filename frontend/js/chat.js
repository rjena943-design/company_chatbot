const employeeName =
    document.getElementById("employeeName");

const chatMessages =
    document.getElementById("chatMessages");

const chatForm =
    document.getElementById("chatForm");

const messageInput =
    document.getElementById("messageInput");

const logoutButton =
    document.getElementById("logoutButton");


/* =========================
   CHECK LOGIN
========================= */

const employee =
    JSON.parse(
        localStorage.getItem("employee")
    );

if (!employee) {

    window.location.href = "/login";

}


/* =========================
   SHOW EMPLOYEE
========================= */

if (employee) {

    employeeName.textContent =
        employee.name;

}


/* =========================
   SEND MESSAGE
========================= */

chatForm.addEventListener(
    "submit",
    async function(event) {

        event.preventDefault();

        const message =
            messageInput.value.trim();

        if (!message) {
            return;
        }


        // Show employee message
        addUserMessage(message);


        // Clear input
        messageInput.value = "";


        // Disable input while waiting
        messageInput.disabled = true;


        try {

            const response =
                await fetch(
                    "/chat",
                    {
                        method: "POST",

                        headers: {
                            "Content-Type":
                                "application/json"
                        },

                        body: JSON.stringify({
                            employee_id:
                                employee.id,

                            message:
                                message
                        })
                    }
                );


            const data =
                await response.json();


            /* =========================
               API ERROR
            ========================= */

            if (!response.ok) {

                addBotMessage(
                    data.detail ||
                    "Unable to process your message."
                );

                return;
            }


            /* =========================
               BOT RESPONSE
            ========================= */

            addBotMessage(
                data.response,
                data.image_url
            );


        } catch (error) {

            console.error(
                "Chat error:",
                error
            );

            addBotMessage(
                "Unable to connect to the chatbot server."
            );

        } finally {

            // Enable input again
            messageInput.disabled = false;

            messageInput.focus();

        }

    }
);


/* =========================
   USER MESSAGE
========================= */

function addUserMessage(message) {

    const row =
        document.createElement("div");

    row.className =
        "message-row user-row";

    row.innerHTML = `
        <div class="message user-message">
            ${escapeHtml(message)}
        </div>
    `;

    chatMessages.appendChild(row);

    scrollToBottom();
}


/* =========================
   BOT MESSAGE
========================= */

function addBotMessage(
    message,
    imageUrl = null
) {

    const row =
        document.createElement("div");

    row.className =
        "message-row bot-row";


    /* =========================
       IMAGE
    ========================= */

    let imageHtml = "";


    if (imageUrl) {

        imageHtml = `
            <img
                src="${imageUrl}"
                class="chat-policy-image"
                alt="Human Resource Policy"
                onclick="window.open(
                    '${imageUrl}',
                    '_blank'
                )"
            >
        `;

    }


    /* =========================
       BOT HTML
    ========================= */

    row.innerHTML = `
        <div class="message-avatar">
            🤖
        </div>

        <div class="message bot-message">

            <p>
                ${escapeHtml(message)}
            </p>

            ${imageHtml}

        </div>
    `;


    chatMessages.appendChild(row);

    scrollToBottom();
}


/* =========================
   LOGOUT
========================= */

logoutButton.addEventListener(
    "click",
    function() {

        localStorage.removeItem(
            "employee"
        );

        window.location.href =
            "/login";

    }
);


/* =========================
   SCROLL
========================= */

function scrollToBottom() {

    chatMessages.scrollTop =
        chatMessages.scrollHeight;

}


/* =========================
   SECURITY
========================= */

function escapeHtml(text) {

    const div =
        document.createElement("div");

    div.textContent = text;

    return div.innerHTML;

}