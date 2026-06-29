/* NagarNetra - Landing Experience Dynamic Operations */

document.addEventListener("DOMContentLoaded", () => {
    // 1. FAQ Accordion Collapsible Handler (One open at a time)
    const faqItems = document.querySelectorAll(".faq-item");
    faqItems.forEach(item => {
        const trigger = item.querySelector(".faq-trigger");
        const content = item.querySelector(".faq-content");
        
        if (trigger && content) {
            trigger.addEventListener("click", () => {
                const isActive = item.classList.contains("active");
                
                // Collapse all other accordions
                faqItems.forEach(otherItem => {
                    otherItem.classList.remove("active");
                    const otherContent = otherItem.querySelector(".faq-content");
                    if (otherContent) {
                        otherContent.style.maxHeight = null;
                    }
                });
                
                if (!isActive) {
                    item.classList.add("active");
                    content.style.maxHeight = content.scrollHeight + "px";
                }
            });
        }
    });

    // 2. GSAP Counters Animation (Count up to target value)
    const counters = document.querySelectorAll(".hero-stat-number");
    if (window.gsap && window.ScrollTrigger) {
        // If ScrollTrigger is available, trigger on scroll, otherwise trigger instantly
        counters.forEach(counter => {
            const target = parseInt(counter.getAttribute("data-target"), 10);
            gsap.fromTo(counter, 
                { textContent: 0 },
                {
                    textContent: target,
                    duration: 2,
                    ease: "power1.out",
                    snap: { textContent: 1 },
                    scrollTrigger: {
                        trigger: counter,
                        start: "top 85%",
                        toggleActions: "play none none none"
                    },
                    onUpdate: function() {
                        // Format formatting for display
                        if (target >= 1000) {
                            const val = parseFloat((this.targets()[0].textContent / 1000).toFixed(1));
                            this.targets()[0].innerHTML = val + "K+";
                        } else if (target === 85) {
                            this.targets()[0].innerHTML = this.targets()[0].textContent + "%";
                        }
                    }
                }
            );
        });
    } else {
        // Fallback simple counters loader
        counters.forEach(counter => {
            const target = parseInt(counter.getAttribute("data-target"), 10);
            let current = 0;
            const increment = target / 50;
            const timer = setInterval(() => {
                current += increment;
                if (current >= target) {
                    clearInterval(timer);
                    if (target >= 1000) {
                        counter.innerHTML = (target / 1000).toFixed(1) + "K+";
                    } else if (target === 85) {
                        counter.innerHTML = "85%";
                    } else {
                        counter.innerHTML = target;
                    }
                } else {
                    counter.innerHTML = Math.floor(current);
                }
            }, 30);
        });
    }

    // 3. AI Showcase Demonstration Upload Simulation
    const uploadBox = document.getElementById("showcase-upload-box");
    const resultPanel = document.getElementById("showcase-result-panel");
    const scanGlow = document.getElementById("showcase-scan-glow");

    if (uploadBox && resultPanel) {
        uploadBox.addEventListener("click", () => {
            uploadBox.style.pointerEvents = "none";
            uploadBox.innerHTML = `
                <div class="animate-spin-custom mb-12 text-primary-color" style="font-size: 32px;">
                    <i data-lucide="loader-2"></i>
                </div>
                <h4>Analyzing Civic Report...</h4>
                <p class="text-xs">Executing Multi-Provider AI analysis model</p>
            `;
            if (window.lucide) lucide.createIcons();

            // Run scanner GSAP animation if scanGlow exists
            if (window.gsap && scanGlow) {
                gsap.fromTo(scanGlow, 
                    { y: -10, opacity: 0 },
                    { y: 220, opacity: 1, duration: 1.5, repeat: 1, yoyo: true, ease: "power1.inOut" }
                );
            }

            // Mock response timeout
            setTimeout(() => {
                uploadBox.innerHTML = `
                    <img src="/static/images/pothole-test.jpg" alt="Analyzed Report" style="height: 100%; width: 100%; object-fit: cover; border-radius: var(--radius-md);" onerror="this.style.display='none'; document.getElementById('success-upload-icon').style.display='block';" />
                    <div id="success-upload-icon" style="display: none;" class="text-success-color mb-12">
                        <i data-lucide="check-circle-2" style="width: 48px; height: 48px;"></i>
                    </div>
                    <h4>Analysis Completed</h4>
                    <p class="text-xs text-success-color text-bold">Gemini 1.5 Flash Verified</p>
                `;
                if (window.lucide) lucide.createIcons();
                
                resultPanel.classList.add("active");
                showToast("AI Analysis succeeded! Priority determined.", "ai");

                // Cascade animate results cards
                const items = resultPanel.querySelectorAll(".showcase-badge-item");
                if (window.gsap) {
                    gsap.fromTo(items, 
                        { scale: 0.8, opacity: 0 },
                        { scale: 1, opacity: 1, duration: 0.4, stagger: 0.15, ease: "back.out(1.7)" }
                    );
                }
            }, 3000);
        });
    }
});
