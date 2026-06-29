/* NagarNetra - Sidebar Collapse Interactions */

document.addEventListener("DOMContentLoaded", () => {
    const sidebar = document.querySelector(".main-sidebar");
    const toggleBtn = document.getElementById("sidebar-toggle-btn");

    if (sidebar && toggleBtn) {
        // Toggle Sidebar
        toggleBtn.addEventListener("click", () => {
            sidebar.classList.toggle("collapsed");
            
            // Save state in LocalStorage
            const isCollapsed = sidebar.classList.contains("collapsed");
            localStorage.setItem("nagarnetra-sidebar-collapsed", isCollapsed ? "true" : "false");
            
            // Dispatch window resize event so charts/maps can redraw to fits new dimensions
            setTimeout(() => {
                window.dispatchEvent(new Event('resize'));
            }, 300);
        });

        // Restore saved state
        const savedState = localStorage.getItem("nagarnetra-sidebar-collapsed");
        if (savedState === "true") {
            sidebar.classList.add("collapsed");
        }
    }
});
