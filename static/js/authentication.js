/* NagarNetra - Client Side Form Validation & Authentication Interactions */

document.addEventListener("DOMContentLoaded", () => {
    // 1. Password Visibility Toggle
    const passwordToggles = document.querySelectorAll(".password-toggle-btn");
    passwordToggles.forEach(btn => {
        btn.addEventListener("click", () => {
            const inputId = btn.getAttribute("data-toggle");
            const input = document.getElementById(inputId);
            if (input) {
                const isPassword = input.getAttribute("type") === "password";
                input.setAttribute("type", isPassword ? "text" : "password");
                
                // Toggle eye slash icon using Lucide
                const icon = btn.querySelector("i");
                if (icon && window.lucide) {
                    const nextIcon = isPassword ? "eye" : "eye-off";
                    icon.setAttribute("data-lucide", nextIcon);
                    lucide.createIcons();
                }
            }
        });
    });

    // 2. Real-Time Password Strength Verification
    const passwordInput = document.getElementById("password-input");
    const confirmInput = document.getElementById("confirm-password-input");
    
    // Requirements checklist elements
    const reqLength = document.getElementById("req-length");
    const reqUpper = document.getElementById("req-upper");
    const reqLower = document.getElementById("req-lower");
    const reqDigit = document.getElementById("req-digit");
    const reqSpecial = document.getElementById("req-special");
    const reqMatch = document.getElementById("req-match");

    if (passwordInput) {
        passwordInput.addEventListener("input", validateStrength);
    }
    if (confirmInput) {
        confirmInput.addEventListener("input", validateMatch);
    }

    function validateStrength() {
        const value = passwordInput.value;

        // Rule validations
        const lenValid = value.length >= 8;
        const upperValid = /[A-Z]/.test(value);
        const lowerValid = /[a-z]/.test(value);
        const digitValid = /\d/.test(value);
        const specialValid = /[!@#$%^&*(),.?":{}|<>]/.test(value);

        // Update Indicators classes
        toggleReqClass(reqLength, lenValid);
        toggleReqClass(reqUpper, upperValid);
        toggleReqClass(reqLower, lowerValid);
        toggleReqClass(reqDigit, digitValid);
        toggleReqClass(reqSpecial, specialValid);

        // Re-run match validation
        if (confirmInput) {
            validateMatch();
        }
    }

    function validateMatch() {
        if (!passwordInput || !confirmInput) return;
        const match = passwordInput.value === confirmInput.value && confirmInput.value.length > 0;
        toggleReqClass(reqMatch, match);
    }

    function toggleReqClass(element, isValid) {
        if (!element) return;
        if (isValid) {
            element.classList.remove("text-danger-color");
            element.classList.add("text-success-color");
            const icon = element.querySelector("i");
            if (icon) {
                icon.setAttribute("data-lucide", "check-circle-2");
                if (window.lucide) lucide.createIcons();
            }
        } else {
            element.classList.remove("text-success-color");
            element.classList.add("text-danger-color");
            const icon = element.querySelector("i");
            if (icon) {
                icon.setAttribute("data-lucide", "x-circle");
                if (window.lucide) lucide.createIcons();
            }
        }
    }
});
