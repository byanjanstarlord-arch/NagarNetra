/* NagarNetra - Common Core Script */

document.addEventListener("DOMContentLoaded", () => {
    // 1. Initialize Lucide Icons
    if (window.lucide) {
        lucide.createIcons();
    }

    // 2. Clear out any message alerts automatically after 5 seconds
    const alerts = document.querySelectorAll(".alert-dismissible");
    alerts.forEach(alert => {
        setTimeout(() => {
            if (window.gsap) {
                gsap.to(alert, {
                    opacity: 0,
                    y: -10,
                    duration: 0.3,
                    onComplete: () => alert.remove()
                });
            } else {
                alert.style.opacity = 0;
                setTimeout(() => alert.remove(), 350);
            }
        }, 5000);
    });
});
