/* NagarNetra - Netra Eye Theme Switcher Animation */

document.addEventListener("DOMContentLoaded", () => {
    const btns = document.querySelectorAll(".netra-eye-btn");
    if (!btns.length) return;

    btns.forEach(btn => {
        const wrapper = btn.querySelector(".netra-eye-wrapper");
    const lidTop = btn.querySelector(".lid-top");
    const lidBottom = btn.querySelector(".lid-bottom");
    const iris = btn.querySelector(".eye-iris");
    const pupil = btn.querySelector(".eye-pupil");
    const nodes = btn.querySelectorAll(".eye-node, .eye-node-line");
    const scanLine = btn.querySelector(".netra-scan-line");

    let isTransitioning = false;

    btn.addEventListener("click", () => {
        if (isTransitioning) return;
        isTransitioning = true;

        if (window.gsap) {
            const tl = gsap.timeline({
                onComplete: () => {
                    isTransitioning = false;
                }
            });

            // 0ms - 150ms: Eye Closes
            tl.to([iris, pupil, nodes], { scale: 0.05, opacity: 0, duration: 0.15, ease: "power1.inOut" }, 0)
              .to(lidTop, { attr: { d: "M10,50 Q50,50 90,50" }, duration: 0.15, ease: "power1.inOut" }, 0)
              .to(lidBottom, { attr: { d: "M10,50 Q50,50 90,50" }, duration: 0.15, ease: "power1.inOut" }, 0);

            // 250ms: Scan Line triggers
            tl.set(wrapper, { className: "+=scanning" }, 0.2);
            tl.fromTo(scanLine, { y: -5, opacity: 0 }, { y: 55, opacity: 1, duration: 0.25, ease: "none" }, 0.2);

            // 450ms: Theme Switch variables updated
            tl.call(() => {
                const newTheme = window.toggleTheme();
                showToast(`Theme switched to ${newTheme.toUpperCase()}`, "ai", 1500);
            }, null, 0.45);

            // 550ms: Scan Line fades out
            tl.to(scanLine, { opacity: 0, duration: 0.1, ease: "none" }, 0.5);
            tl.set(wrapper, { className: "-=scanning" }, 0.55);

            // 600ms - 700ms: Eye Opens
            tl.to(lidTop, { attr: { d: "M10,50 Q50,20 90,50" }, duration: 0.15, ease: "power2.out" }, 0.55)
              .to(lidBottom, { attr: { d: "M10,50 Q50,80 90,50" }, duration: 0.15, ease: "power2.out" }, 0.55)
              .to([iris, pupil, nodes], { scale: 1, opacity: 1, duration: 0.15, ease: "power2.out" }, 0.55);
        } else {
            // Fallback if GSAP fails to load
            const nextTheme = window.toggleTheme();
            showToast(`Theme switched to ${nextTheme.toUpperCase()}`, "info", 1500);
            isTransitioning = false;
        }
    });
});
});
