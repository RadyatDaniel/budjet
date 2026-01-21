document.addEventListener("DOMContentLoaded", () => {
  const loginForm = document.getElementById("loginForm");
  const registerForm = document.getElementById("registerForm");
  const transactionForm = document.getElementById("transactionForm");
  const goalForm = document.getElementById("goalForm");
  const accessToken = localStorage.getItem("access");
  const togglePassword = document.getElementById("togglePassword");
  const passwordInput = document.getElementById("password");
  const profileBox = document.getElementById("profileBox");

  if (profileBox) {
    fetch("/api/profile/", {
  headers: { Authorization: `Bearer ${localStorage.getItem("access")}` }
})

  
  .then(res => res.json())
  .then(data => {
    profileBox.innerHTML = `
      ${data.profile_photo ? `<img src="${data.profile_photo}" width="100"><br>` : ""}
      <p><strong>Full Name:</strong> ${data.full_name}</p>
      <p><strong>Mobile:</strong> ${data.mobile}</p>
      <p><strong>Email:</strong> ${data.email}</p>
      <p><strong>Address:</strong> ${data.address}</p>
      <p><strong>Last Login:</strong> ${data.last_login}</p>
      <h4>Linked Banks</h4>
      <ul>${data.linked_banks.map(b => `<li>${b.bank_name} - ${b.account_number} (${b.verified ? "Verified" : "Unverified"})</li>`).join("")}</ul>
    `;
  })
  .catch(() => {
    profileBox.textContent = "Failed to load profile.";
  });
}

  // SHOW/HIDE PASSWORD
  if (togglePassword && passwordInput) {
    togglePassword.addEventListener("change", () => {
      passwordInput.type = togglePassword.checked ? "text" : "password";
    });
  }

  // LOGIN
  if (loginForm) {
    loginForm.addEventListener("submit", async (e) => {
      e.preventDefault();
      const formData = new FormData(loginForm);
      const data = Object.fromEntries(formData.entries());

      const res = await fetch("/api/token/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data),
      });

      if (res.ok) {
        const tokens = await res.json();
        localStorage.setItem("access", tokens.access);
        window.location.href = "/dashboard/";
      } else {
        alert("Login failed");
      }
    });
  }

  // REGISTER
  if (registerForm) {
    registerForm.addEventListener("submit", async (e) => {
      e.preventDefault();
      const formData = new FormData(registerForm);
      const data = Object.fromEntries(formData.entries());

      const res = await fetch("/api/register/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data),
      });

      if (res.ok) {
        alert("Registration successful! Please log in.");
        window.location.href = "/";
      } else {
        const error = await res.json();
        alert("Registration failed: " + JSON.stringify(error));
      }
    });
  }

  // FETCH & DISPLAY DATA
  async function fetchData(endpoint, listId) {
    const res = await fetch(`/api/${endpoint}/`, {
      headers: { Authorization: `Bearer ${accessToken}` }
    });
    const data = await res.json();
    const list = document.getElementById(listId);
    list.innerHTML = "";
    data.forEach(item => {
      const li = document.createElement("li");
      li.textContent = JSON.stringify(item);
      list.appendChild(li);
    });
  }

  // CREATE TRANSACTION
  if (transactionForm) {
    transactionForm.addEventListener("submit", async (e) => {
      e.preventDefault();
      const formData = new FormData(transactionForm);
      const data = Object.fromEntries(formData.entries());

      await fetch("/api/transactions/", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${accessToken}`
        },
        body: JSON.stringify(data)
      });

      fetchData("transactions", "transactionList");
    });

    fetchData("transactions", "transactionList");
  }

  // CREATE GOAL
  if (goalForm) {
    goalForm.addEventListener("submit", async (e) => {
      e.preventDefault();
      const formData = new FormData(goalForm);
      const data = Object.fromEntries(formData.entries());

      await fetch("/api/goals/", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${accessToken}`
        },
        body: JSON.stringify(data)
      });

      fetchData("goals", "goalList");
    });

    fetchData("goals", "goalList");
  }
});


