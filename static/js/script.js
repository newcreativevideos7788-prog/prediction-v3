async function loadData() {
    try {
        const response = await fetch("/api/live");
        const data = await response.json();

        if (!data.success) {
            document.getElementById("status").innerText = "OFFLINE";
            return;
        }

        document.getElementById("status").innerText = "ONLINE";
        document.getElementById("period").innerText = data.period;
        document.getElementById("number").innerText = data.number;
document.getElementById("prediction").innerText =
(() => {
    const n = Number(data.number);

    if (isNaN(n)) {
        return "Waiting...";
    }

    const size = n <= 4 ? "Small" : "Big";
    const parity = n % 2 === 0 ? "Even" : "Odd";

    return `${size} | ${parity}`;
})()
        const history = document.getElementById("history");
        history.innerHTML = "";

        if (Array.isArray(data.history)) {
            data.history.forEach(item => {
                history.innerHTML += `
                    <tr>
                        <td>${item.period}</td>
                        <td>${item.number}</td>
                    </tr>
                `;
            });
        }

    } catch (err) {
        console.log(err);
        document.getElementById("status").innerText = "ERROR";
    }
}

async function updateTimer() {
    try {
        const response = await fetch("/api/timer");
        const data = await response.json();

        document.getElementById("timer").innerText =
            data.seconds + "s";

    } catch (err) {
        console.log(err);
    }
}

loadData();
updateTimer();

setInterval(loadData, 3000);
setInterval(updateTimer, 1000);
