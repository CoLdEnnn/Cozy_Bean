(function () {
  const form = document.getElementById("booking-form");
  if (form) {
    form.addEventListener("submit", function (event) {
      event.preventDefault();
      const payload = {
        code: "CB-" + Math.floor(100000 + Math.random() * 900000),
        name: document.getElementById("guest-name").value.trim(),
        email: document.getElementById("guest-email").value.trim(),
        date: document.getElementById("booking-date").value,
        guests: document.getElementById("guests-count").value,
      };
      localStorage.setItem("cozyBeanBooking", JSON.stringify(payload));
      window.location.href = "confirmation.html";
    });
  }

  const codeEl = document.getElementById("booking-code");
  if (codeEl) {
    const raw = localStorage.getItem("cozyBeanBooking");
    if (raw) {
      const data = JSON.parse(raw);
      codeEl.textContent = data.code || "—";
      document.getElementById("summary-name").textContent = data.name || "—";
      document.getElementById("summary-email").textContent = data.email || "—";
      document.getElementById("summary-date").textContent = data.date || "—";
      document.getElementById("summary-guests").textContent = data.guests || "—";
    }
  }
})();