document.getElementById("delete_server").addEventListener("submit", async (event) => {
  event.preventDefault(); // stop default form submit
    const mcpId = document.getElementById("mcp_id").value.trim();
    if (!mcpId) {
        alert("Please enter a valid MCP ID!");
        return;
    }
    console.log("🚀 Deleting server with MCP ID:", mcpId);
    try {
        const res = await fetch(`/registry/v1/delete/${mcpId}`, {
            method: "DELETE",
        });

        const data = await res.json();
        if (!res.ok) {
            console.error("❌ Deletion failed:", data);
            alert(`Error: ${data.detail || data.error || "Deletion failed"}`);
        } else {
            console.log("✅ Server deleted:", data);
            alert("Server deleted successfully!");
        }
    } catch (err) {
        console.error("❌ Network error:", err);
        alert("Failed to connect to server");
    }
});