// Update Dashboard Data
async function updateDashboard() {
    try {
        const res = await fetch('/api/analytics/daily');
        if (!res.ok) return;
        const data = await res.json();

        // Update Stats
        document.getElementById('time-productive').innerText = formatSeconds(data.productive);
        document.getElementById('time-distracting').innerText = formatSeconds(data.distracting);
        document.getElementById('time-idle').innerText = formatSeconds(data.idle);
        document.getElementById('time-neutral').innerText = formatSeconds(data.neutral);
        document.getElementById('focus-score').innerText = data.focus_score + '%';

        // Render Chart
        renderChart(data.productive, data.distracting, data.idle, data.neutral);
    } catch (e) {
        console.error("Failed to load dashboard data", e);
    }
}

function formatSeconds(seconds) {
    const h = Math.floor(seconds / 3600);
    const m = Math.floor((seconds % 3600) / 60);
    return `${h}h ${m}m`;
}

function renderChart(productive, distracting, idle, neutral) {
    const ctx = document.getElementById('productivityPieChart');
    if (!ctx) return;

    if (window.myChart) {
        window.myChart.destroy();
    }

    window.myChart = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: ['Productive', 'Distracting', 'Idle', 'Neutral'],
            datasets: [{
                data: [productive, distracting, idle, neutral],
                backgroundColor: ['#10b981', '#ef4444', '#f59e0b', '#6b7280'],
                borderWidth: 0,
                hoverOffset: 4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: { color: '#ffffff' }
                }
            }
        }
    });
}

// Load Logs
async function loadLogs() {
    try {
        const res = await fetch('/api/logs');
        if (!res.ok) return;
        const logs = await res.json();

        const tbody = document.querySelector('#logsTable tbody');
        if (!tbody) return;

        tbody.innerHTML = '';
        logs.forEach(log => {
            const tr = document.createElement('tr');
            const badgeClass = `badge-${log.category.toLowerCase()}`;

            tr.innerHTML = `
                <td>${log.start_time}</td>
                <td style="font-weight: 500;">${log.app_name}</td>
                <td><span class="badge ${badgeClass}">${log.category}</span></td>
                <td>${log.duration_str}</td>
            `;
            tbody.appendChild(tr);
        });
    } catch (e) {
        console.error("Failed to load logs", e);
    }
}

// Pomodoro Timer Logic
let pomodoroInterval = null;

function startPomodoro() {
    const overlay = document.getElementById('pomodoro-overlay');
    const timerDisplay = document.getElementById('pomodoro-timer');
    if (!overlay || !timerDisplay) return;

    overlay.classList.remove('hidden');
    let timeLeft = 25 * 60; // 25 minutes

    const cancelBtn = document.getElementById('pomodoro-cancel');

    cancelBtn.onclick = () => {
        clearInterval(pomodoroInterval);
        overlay.classList.add('hidden');
    };

    pomodoroInterval = setInterval(() => {
        timeLeft--;
        const m = Math.floor(timeLeft / 60).toString().padStart(2, '0');
        const s = (timeLeft % 60).toString().padStart(2, '0');
        timerDisplay.innerText = `${m}:${s}`;

        if (timeLeft <= 0) {
            clearInterval(pomodoroInterval);
            document.getElementById('pomodoro-message').innerText = "Session Complete! Take a break.";
            document.getElementById('pomodoro-message').style.color = "var(--productive)";
            cancelBtn.innerText = "Close";
        }
    }, 1000);
}

// Settings Save Rule
document.addEventListener('DOMContentLoaded', () => {
    const saveRuleForm = document.getElementById('save-rule-form');
    if (saveRuleForm) {
        saveRuleForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const appName = document.getElementById('app-name-input').value;
            const category = document.getElementById('app-category-select').value;
            const messageDiv = document.getElementById('save-rule-message');
            messageDiv.innerText = "Saving...";
            messageDiv.style.color = "var(--text-muted)";

            try {
                const res = await fetch('/api/rules', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ app_name: appName, category: category })
                });

                const data = await res.json();

                if (res.ok) {
                    messageDiv.innerText = "Rule saved successfully!";
                    messageDiv.style.color = "var(--productive)";
                    saveRuleForm.reset();
                } else {
                    messageDiv.innerText = data.error || "Failed to save rule.";
                    messageDiv.style.color = "var(--distracting)";
                }
            } catch (err) {
                console.error(err);
                messageDiv.innerText = "An error occurred.";
                messageDiv.style.color = "var(--distracting)";
            }
        });
    }
});
