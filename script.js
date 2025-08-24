// script.js

const form = document.getElementById("subject-form");
const formMessage = document.getElementById("form-message");
const generateBtn = document.getElementById("generate-btn");
const scheduleOutput = document.getElementById("schedule-output");

// Add subject
form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const name = document.getElementById("name").value;
    const units = parseInt(document.getElementById("units").value);
    const exam_date = document.getElementById("exam_date").value;

    try {
        const res = await fetch("http://127.0.0.1:5000/add_subject", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ name, units, exam_date })
        });
        const data = await res.json();

        if (data.status === "success") {
            formMessage.textContent = data.message;
            formMessage.style.color = "green";
            form.reset();
        } else {
            formMessage.textContent = data.message;
            formMessage.style.color = "red";
        }
    } catch (err) {
        formMessage.textContent = "Failed to add subject.";
        formMessage.style.color = "red";
    }
});

// Generate schedule
generateBtn.addEventListener("click", async () => {
    try {
        const res = await fetch("http://127.0.0.1:5000/generate_schedule");
        const data = await res.json();

        if (data.status === "success") {
            const schedule = data.schedule;
            scheduleOutput.innerHTML = "";

            schedule.forEach(item => {
                const div = document.createElement("div");
                div.className = "schedule-item";
                div.textContent = `${item.subject}: ${item.date}`;
                scheduleOutput.appendChild(div);
            });
        } else {
            scheduleOutput.textContent = data.message;
        }
    } catch (err) {
        scheduleOutput.textContent = "Failed to generate schedule.";
    }
});
