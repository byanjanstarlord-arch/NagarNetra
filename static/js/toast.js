/* NagarNetra - Dynamic Toast Notifications */

class NagarNetraToast {
    static container = null;

    static initContainer() {
        if (!this.container) {
            this.container = document.getElementById("toast-container");
            if (!this.container) {
                this.container = document.createElement("div");
                this.container.id = "toast-container";
                document.body.appendChild(this.container);
            }
        }
    }

    static show(message, type = "info", duration = 4000) {
        this.initContainer();

        const toast = document.createElement("div");
        toast.className = `toast-item toast-${type} animate-fade-in`;
        
        // Define icons depending on toast type
        let icon = "info";
        if (type === "success") icon = "check-circle";
        if (type === "warning") icon = "alert-triangle";
        if (type === "error") icon = "alert-circle";
        if (type === "ai") icon = "eye";

        toast.innerHTML = `
            <i data-lucide="${icon}" class="toast-icon"></i>
            <div class="toast-content">${message}</div>
            <button class="toast-close-btn">&times;</button>
        `;

        this.container.appendChild(toast);
        
        // Process Lucide Icons
        if (window.lucide) {
            lucide.createIcons();
        }

        // Close button listener
        toast.querySelector(".toast-close-btn").addEventListener("click", () => {
            this.removeToast(toast);
        });

        // Auto Close timeout
        setTimeout(() => {
            this.removeToast(toast);
        }, duration);
    }

    static removeToast(toast) {
        if (!toast.parentNode) return;
        
        if (window.gsap) {
            gsap.to(toast, {
                x: 100,
                opacity: 0,
                duration: 0.3,
                ease: "power2.in",
                onComplete: () => {
                    toast.remove();
                }
            });
        } else {
            toast.remove();
        }
    }
}

// Global exposure
window.showToast = function (message, type, duration) {
    NagarNetraToast.show(message, type, duration);
};
