/* NagarNetra - GSAP Animations Library Wrappers */

document.addEventListener("DOMContentLoaded", () => {
    // Register global micro-interactions for lift-hover elements
    const hoverLifts = document.querySelectorAll(".hover-lift");
    hoverLifts.forEach(el => {
        el.addEventListener("mouseenter", () => {
            if (window.gsap) {
                gsap.to(el, {
                    y: -4,
                    scale: 1.01,
                    duration: 0.3,
                    ease: "power2.out",
                    boxShadow: "0 12px 32px rgba(0,0,0,0.12)"
                });
            }
        });
        
        el.addEventListener("mouseleave", () => {
            if (window.gsap) {
                gsap.to(el, {
                    y: 0,
                    scale: 1,
                    duration: 0.3,
                    ease: "power2.out",
                    boxShadow: "0 2px 8px rgba(0,0,0,0.08)"
                });
            }
        });
    });

    // Animate list elements entry
    const animateElements = document.querySelectorAll(".animate-fade-in");
    if (window.gsap && animateElements.length > 0) {
        gsap.from(animateElements, {
            opacity: 0,
            y: 20,
            stagger: 0.1,
            duration: 0.6,
            ease: "power2.out"
        });
    }
});

// Helper to animate custom Netra scan effect
window.triggerNetraScan = function (element, callback) {
    if (!window.gsap || !element) {
        if (callback) callback();
        return;
    }

    const scanLine = element.querySelector(".netra-scan-line");
    if (!scanLine) {
        if (callback) callback();
        return;
    }

    element.classList.add("scanning");
    gsap.set(scanLine, { opacity: 1, y: 0 });
    
    gsap.to(scanLine, {
        y: element.offsetHeight,
        duration: 1.2,
        repeat: 1,
        yoyo: true,
        ease: "power1.inOut",
        onComplete: () => {
            element.classList.remove("scanning");
            gsap.set(scanLine, { opacity: 0 });
            if (callback) callback();
        }
    });
};
