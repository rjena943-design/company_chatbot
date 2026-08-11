const loginForm = document.getElementById("loginForm");

const employeeIdInput =
    document.getElementById("employeeId");

const passwordInput =
    document.getElementById("password");

const loginButton =
    document.getElementById("loginButton");

const message =
    document.getElementById("message");


loginForm.addEventListener("submit", async function(event) {

    event.preventDefault();


    const employeeId =
        employeeIdInput.value.trim();

    const password =
        passwordInput.value;


    if (!employeeId || !password) {

        showMessage(
            "Please enter Employee ID and Password.",
            "error"
        );

        return;

    }


    loginButton.disabled = true;

    loginButton.textContent = "Logging in...";


    try {

        const response = await fetch(
            "/auth/login",
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    employee_id: employeeId,
                    password: password
                })
            }
        );


        const data = await response.json();


        if (!response.ok) {

            showMessage(
                data.detail || "Login failed.",
                "error"
            );

            return;

        }


        showMessage(
            "Login successful! Welcome " +
            data.employee.name,
            "success"
        );


        // Temporarily store employee information
        localStorage.setItem(
            "employee",
            JSON.stringify(data.employee)
        );


        // Chat screen will be added in the next step
        localStorage.setItem(

            "employee",
             JSON.stringify(data.employee)
        );

        window.location.href = "/chat";


    } catch (error) {

        showMessage(
            "Unable to connect to server.",
            "error"
        );

        console.error(error);

    } finally {

        loginButton.disabled = false;

        loginButton.textContent = "Login";

    }

});


function showMessage(text, type) {

    message.textContent = text;

    message.className =
        "message " + type;

}