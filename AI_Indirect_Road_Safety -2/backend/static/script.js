let chart;
let live = true;
let labels = [];
let speedData = [];
let riskData = [];

// Initialize Chart
function initChart() {
    const ctx = document.getElementById('chart').getContext('2d');
    chart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [
                { label: 'Safe Speed', data: speedData, borderColor: '#00f7ff', tension: 0.4 },
                { label: 'Risk Level', data: riskData, borderColor: '#b266ff', tension: 0.4 }
            ]
        },
        options: { responsive: true, scales: { y: { min: 0, max: 120 } } }
    });
}

// Randomize Sensor Values on UI
function randomize() {
    document.getElementById("weather").innerText = (Math.random() * 2).toFixed(0); // 0-2
    document.getElementById("traffic").innerText = (Math.random() * 2).toFixed(0); // 0-2
    document.getElementById("visibility").innerText = (Math.random() * 500 + 100).toFixed(0);
    document.getElementById("road").innerText = (Math.random() * 1).toFixed(0); // 0-1
    document.getElementById("heavy").innerText = (Math.random() * 50).toFixed(1);
}

// Send Data to Flask and Update UI
async function runPrediction() {
    const payload = {
        weather: document.getElementById("weather").innerText,
        traffic: document.getElementById("traffic").innerText,
        visibility: document.getElementById("visibility").innerText,
        road: document.getElementById("road").innerText,
        heavy: document.getElementById("heavy").innerText
    };

    try {
        const response = await fetch("/predict", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload)
        });
        const result = await response.json();

        // Update Text
        document.getElementById("speed").innerText = result.safe_speed;
        document.getElementById("severity").innerText = result.severity;

        // Update Chart
        const time = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' });
        if (labels.length > 10) { labels.shift(); speedData.shift(); riskData.shift(); }
        
        labels.push(time);
        speedData.push(result.safe_speed);
        
        const riskMap = { "Critical": 90, "Serious": 70, "Moderate": 40, "Low": 20 };
        riskData.push(riskMap[result.severity] || 30);
        
        chart.update();
    } catch (e) { console.error("Prediction Error:", e); }
}

function toggleLive() {
    live = !live;
    const btn = document.querySelector(".buttons button");
    btn.innerText = live ? "Pause Live Feed" : "Resume Live Feed";
}

// Auto-Loop
setInterval(() => {
    if (live) {
        randomize();
        runPrediction();
    }
}, 3000);

window.onload = () => {
    initChart();
    randomize();
    runPrediction();
};