/* NagarNetra - Modals Handler Utility */

class NagarNetraModal {
    constructor(modalId) {
        this.modal = document.getElementById(modalId);
        if (this.modal) {
            this.setupListeners();
        }
    }

    setupListeners() {
        // Find close buttons
        const closeButtons = this.modal.querySelectorAll("[data-dismiss='modal']");
        closeButtons.forEach(btn => {
            btn.addEventListener("click", () => this.hide());
        });

        // Click outside modal content to close
        this.modal.addEventListener("click", (e) => {
            if (e.target === this.modal) {
                this.hide();
            }
        });
    }

    show() {
        if (!this.modal) return;
        
        // Body scroll block
        document.body.style.overflow = "hidden";
        this.modal.classList.add("active");
        
        if (window.gsap) {
            gsap.fromTo(this.modal.querySelector(".modal-content"), 
                { scale: 0.9, opacity: 0 },
                { scale: 1, opacity: 1, duration: 0.3, ease: "power2.out" }
            );
        }
    }

    hide() {
        if (!this.modal) return;
        
        if (window.gsap) {
            gsap.to(this.modal.querySelector(".modal-content"), {
                scale: 0.9,
                opacity: 0,
                duration: 0.2,
                ease: "power2.in",
                onComplete: () => {
                    this.modal.classList.remove("active");
                    document.body.style.overflow = "";
                }
            });
        } else {
            this.modal.classList.remove("active");
            document.body.style.overflow = "";
        }
    }
}

window.NagarNetraModal = NagarNetraModal;
