(function () {
  const configuredUrl =
    (window.__ENV__ && typeof window.__ENV__.API_URL === "string"
      ? window.__ENV__.API_URL
      : ""
    )
      .trim()
      .replace(/\/+$/, "");

  const apiBaseUrl = configuredUrl || "http://localhost:8000";
  const endpoint = `${apiBaseUrl}/api/greeting`;

  const statusBadge = document.getElementById("status-badge");
  const greetingMessage = document.getElementById("greeting-message");
  const greetingId = document.getElementById("greeting-id");
  const greetingSource = document.getElementById("greeting-source");
  const greetingCreatedAt = document.getElementById("greeting-created-at");
  const apiEndpointEl = document.getElementById("api-endpoint");
  const errorBox = document.getElementById("error-box");
  const refreshBtn = document.getElementById("refresh-btn");

  apiEndpointEl.textContent = endpoint;

  function setStatus(state, text) {
    statusBadge.className = `badge badge-${state}`;
    statusBadge.textContent = text;
  }

  async function fetchGreeting() {
    refreshBtn.disabled = true;
    errorBox.hidden = true;
    errorBox.textContent = "";
    setStatus("loading", "Fetching…");

    try {
      const response = await fetch(endpoint, {
        method: "GET",
        headers: { Accept: "application/json" },
      });

      if (!response.ok) {
        const body = await response.text();
        throw new Error(`HTTP ${response.status}: ${body || response.statusText}`);
      }

      const data = await response.json();
      greetingMessage.textContent = data.message ?? "(empty message)";
      greetingId.textContent = data.id ?? "—";
      greetingSource.textContent = data.source ?? "postgres";
      greetingCreatedAt.textContent = data.created_at
        ? new Date(data.created_at).toLocaleString()
        : "—";
      setStatus("ok", "Connected");
    } catch (err) {
      greetingMessage.textContent = "Unable to load greeting";
      greetingId.textContent = "—";
      greetingSource.textContent = "—";
      greetingCreatedAt.textContent = "—";
      errorBox.hidden = false;
      errorBox.textContent = `Request to ${endpoint} failed: ${err.message}. Check that the API is running and FRONTEND_ORIGIN allows this page's origin.`;
      setStatus("error", "Error");
    } finally {
      refreshBtn.disabled = false;
    }
  }

  refreshBtn.addEventListener("click", fetchGreeting);
  fetchGreeting();
})();
