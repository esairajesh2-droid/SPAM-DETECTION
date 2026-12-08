// ---------------- CHARACTER COUNTER ----------------

const messageInput = document.getElementById("message");

const count = document.getElementById("count");


messageInput.addEventListener("input", function () {

    count.textContent = messageInput.value.length;

});


// ---------------- PREDICTION FUNCTION ----------------

async function checkMessage() {

    const message = messageInput.value.trim();

    const result = document.getElementById("result");

    const error = document.getElementById("error");

    const loading = document.getElementById("loading");

    const checkBtn = document.getElementById("checkBtn");


    // Empty message validation

    if (!message) {

        error.textContent = "Please enter an SMS message.";

        error.classList.remove("hidden");

        result.classList.add("hidden");

        return;

    }


    // Hide previous results

    error.classList.add("hidden");

    result.classList.add("hidden");


    // Show loading

    loading.classList.remove("hidden");

    checkBtn.disabled = true;


    try {

        const response = await fetch("/predict", {

            method: "POST",

            headers: {

                "Content-Type": "application/json"

            },

            body: JSON.stringify({

                message: message

            })

        });


        const data = await response.json();


        // Handle server errors (400, 422, 500 ...)

        if (!response.ok) {

            const msg = typeof data.detail === "string"
                ? data.detail
                : "Prediction failed.";

            throw new Error(msg);

        }


        // Display prediction

        const resultTitle = document.getElementById("resultTitle");

        const resultDescription = document.getElementById("resultDescription");


        result.classList.remove("hidden", "spam", "ham");


        if (data.is_spam) {

            result.classList.add("spam");

            resultTitle.textContent = "⚠ SPAM MESSAGE";

            resultDescription.textContent =
                "This message has been classified as Spam.";

        }

        else {

            result.classList.add("ham");

            resultTitle.textContent = "✓ HAM MESSAGE";

            resultDescription.textContent =
                "This message has been classified as Ham (Legitimate Message).";

        }

    }

    catch (err) {

        error.textContent = err.message;

        error.classList.remove("hidden");

    }

    finally {

        loading.classList.add("hidden");

        checkBtn.disabled = false;

    }

}


// ---------------- CLEAR FUNCTION ----------------

function clearMessage() {

    messageInput.value = "";

    count.textContent = "0";

    document.getElementById("result").classList.add("hidden");

    document.getElementById("error").classList.add("hidden");

}