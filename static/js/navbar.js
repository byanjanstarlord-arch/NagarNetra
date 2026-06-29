/* NagarNetra - Navbar Interaction Handler */

document.addEventListener("DOMContentLoaded", () => {
    // Notifications Dropdown Handler
    const notifyBtn = document.getElementById("navbar-notify-btn");
    const notifyDropdown = document.getElementById("navbar-notify-dropdown");

    if (notifyBtn && notifyDropdown) {
        notifyBtn.addEventListener("click", (e) => {
            e.stopPropagation();
            notifyDropdown.classList.toggle("active");
        });
        
        document.addEventListener("click", () => {
            notifyDropdown.classList.remove("active");
        });
    }

    // Profile Dropdown Handler
    const profileBtn = document.getElementById("navbar-profile-btn");
    const profileDropdown = document.getElementById("navbar-profile-dropdown");

    if (profileBtn && profileDropdown) {
        profileBtn.addEventListener("click", (e) => {
            e.stopPropagation();
            profileDropdown.classList.toggle("active");
        });

        document.addEventListener("click", () => {
            profileDropdown.classList.remove("active");
        });
    }
});
