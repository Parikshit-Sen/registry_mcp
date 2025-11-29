document.getElementById("update_server").addEventListener("submit", async (event) => {
  event.preventDefault(); // stop default form submit

  const mcpId = document.getElementById("mcp_id").value.trim();
  if (!mcpId) {
    alert("Please enter a valid MCP ID!");
    return;
  }

  const formData = new FormData();
  formData.append("name", document.getElementById("name").value);
  formData.append("url", document.getElementById("url").value);
  formData.append("description", document.getElementById("description").value);
  formData.append("tags", document.getElementById("tags").value);
  formData.append("approval_status", document.getElementById("approval_status").value);
  formData.append("provisioned_status", document.getElementById("provisioned_status").value);
  formData.append("version", document.getElementById("version").value);
  formData.append("extensions", document.getElementById("extensions").value);
  console.log("🚀 Updating server with MCP ID:", mcpId);

  try {
    const res = await fetch(`/registry/v1/update/${mcpId}`, {
      method: "PUT",
      body: formData,
    });

    const data = await res.json();

    if (!res.ok) {
      console.error("❌ Update failed:", data);
      alert(`Error: ${data.detail || data.error || "Update failed"}`);
    } else {
      console.log("✅ Server updated:", data);
      alert("Server updated successfully!");
    }
  } catch (err) {
    console.error("❌ Network error:", err);
    alert("Failed to connect to server");
  }
});
