const chatForm = document.getElementById("chatForm");
const bookingForm = document.getElementById("bookingForm");
const chatWindow = document.getElementById("chatWindow");
const bookingStatus = document.getElementById("bookingStatus");
const slotSelect = document.getElementById("slot");
const recentBookings = document.getElementById("recentBookings");
const appointmentDateInput = document.getElementById("appointmentDate");
const themeToggle = document.getElementById("themeToggle");

appointmentDateInput.min = new Date().toISOString().split("T")[0];

function applyTheme(mode) {
    document.body.classList.toggle("dark-mode", mode === "dark");
    themeToggle.textContent = mode === "dark" ? "Light mode" : "Dark mode";
    localStorage.setItem("theme", mode);
}

applyTheme(localStorage.getItem("theme") === "dark" ? "dark" : "light");

themeToggle.addEventListener("click", () => {
    const nextTheme = document.body.classList.contains("dark-mode") ? "light" : "dark";
    applyTheme(nextTheme);
});

function addMessage(text, sender) {
    const wrapper = document.createElement("div");
    wrapper.className = `message ${sender}`;
    const bubble = document.createElement("p");
    bubble.textContent = text;
    wrapper.appendChild(bubble);
    chatWindow.appendChild(wrapper);
    chatWindow.scrollTop = chatWindow.scrollHeight;
}

function populateBookingFields(result, patientName, symptoms) {
    document.getElementById("bookPatientName").value = patientName || "";
    document.getElementById("bookSymptoms").value = symptoms;
    document.getElementById("department").value = result.department;
    document.getElementById("doctorName").value = result.doctor_name;

    slotSelect.innerHTML = '<option value="">Select slot</option>';
    (result.available_slots || []).forEach((slot) => {
        const option = document.createElement("option");
        option.value = slot;
        option.textContent = slot;
        slotSelect.appendChild(option);
    });
}

async function loadRecentBookings() {
    try {
        const response = await fetch("/api/bookings");
        const result = await response.json();

        if (!response.ok) {
            throw new Error("Unable to load recent appointments.");
        }

        if (!result.bookings.length) {
            recentBookings.innerHTML = '<p class="empty-state">No appointments booked yet.</p>';
            return;
        }

        recentBookings.innerHTML = result.bookings
            .map((booking) => `
                <article class="booking-item">
                    <h3>${booking.patient_name} · ${booking.department}</h3>
                    <p class="booking-meta">
                        Doctor: ${booking.doctor_name}<br>
                        Date: ${booking.appointment_date}<br>
                        Slot: ${booking.slot}<br>
                        Phone: ${booking.phone}
                    </p>
                </article>
            `)
            .join("");
    } catch (error) {
        recentBookings.innerHTML = `<p class="empty-state">${error.message}</p>`;
    }
}

chatForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const patientName = document.getElementById("patientName").value.trim();
    const symptoms = document.getElementById("symptoms").value.trim();

    if (!symptoms) {
        addMessage("Please type your symptoms or ask a hospital-related question.", "bot");
        return;
    }

    addMessage(`${patientName || "Patient"}: ${symptoms}`, "user");

    try {
        const response = await fetch("/api/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                patient_name: patientName,
                symptoms
            })
        });

        const result = await response.json();
        if (!response.ok) {
            throw new Error(result.error || "Unable to process symptoms.");
        }

        const slotText = result.available_slots?.length
            ? ` Available slots: ${result.available_slots.join(", ")}`
            : "";
        const botReply = `${result.summary} ${result.advice}${slotText}`;
        addMessage(botReply, "bot");
        populateBookingFields(result, patientName, symptoms);
    } catch (error) {
        addMessage(error.message, "bot");
    }
});

bookingForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    bookingStatus.textContent = "Booking your appointment...";
    bookingStatus.className = "status-box";

    const payload = {
        patient_name: document.getElementById("bookPatientName").value.trim(),
        age: document.getElementById("age").value ? Number(document.getElementById("age").value) : null,
        phone: document.getElementById("phone").value.trim(),
        symptoms: document.getElementById("bookSymptoms").value.trim(),
        department: document.getElementById("department").value.trim(),
        doctor_name: document.getElementById("doctorName").value.trim(),
        appointment_date: document.getElementById("appointmentDate").value,
        slot: document.getElementById("slot").value,
        notes: document.getElementById("notes").value.trim()
    };

    try {
        const response = await fetch("/api/book", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload)
        });

        const result = await response.json();
        if (!response.ok) {
            throw new Error(result.error || "Booking failed.");
        }

        bookingStatus.textContent = `Appointment confirmed successfully. Your booking number is ${result.appointment_id}.`;
        bookingStatus.className = "status-box success";
        addMessage(`Your appointment is booked with ${payload.doctor_name} on ${payload.appointment_date} at ${payload.slot}.`, "bot");
        bookingForm.reset();
        appointmentDateInput.min = new Date().toISOString().split("T")[0];
        slotSelect.innerHTML = '<option value="">Select slot</option>';
        loadRecentBookings();
    } catch (error) {
        bookingStatus.textContent = error.message;
        bookingStatus.className = "status-box error";
    }
});

loadRecentBookings();
