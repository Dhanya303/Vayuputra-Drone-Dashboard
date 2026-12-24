
// Display live clock
function updateClock() {
    const now = new Date();

    document.getElementById("clock").textContent =
        now.toLocaleTimeString();
}

// Update clock every second
setInterval(updateClock, 1000);
updateClock();


// Check Flask backend status
async function checkServerStatus() {
    try {
        const response = await fetch("/api/status");

        if (!response.ok) {
            throw new Error("Server response error");
        }

        const data = await response.json();

        document.getElementById("serverStatus").textContent =
            data.server;

    } catch (error) {
        document.getElementById("serverStatus").textContent =
            "Offline";
    }
}

// Check backend every 3 seconds
checkServerStatus();
setInterval(checkServerStatus, 3000);
