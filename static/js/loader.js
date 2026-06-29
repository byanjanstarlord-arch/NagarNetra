/* NagarNetra - Page Transition Loader Handler */

window.addEventListener("load", () => {
    const pageLoader = document.getElementById("page-loader");
    if (pageLoader) {
        if (window.gsap) {
            gsap.to(pageLoader, {
                opacity: 0,
                duration: 0.4,
                ease: "power2.out",
                onComplete: () => {
                    pageLoader.style.display = "none";
                }
            });
        } else {
            pageLoader.style.opacity = 0;
            setTimeout(() => {
                pageLoader.style.display = "none";
            }, 400);
        }
    }
});

window.showPageLoader = function () {
    const pageLoader = document.getElementById("page-loader");
    if (pageLoader) {
        pageLoader.style.display = "flex";
        if (window.gsap) {
            gsap.fromTo(pageLoader, { opacity: 0 }, { opacity: 1, duration: 0.3 });
        } else {
            pageLoader.style.opacity = 1;
        }
    }
};

window.hidePageLoader = function () {
    const pageLoader = document.getElementById("page-loader");
    if (pageLoader) {
        if (window.gsap) {
            gsap.to(pageLoader, {
                opacity: 0,
                duration: 0.3,
                onComplete: () => { pageLoader.style.display = "none"; }
            });
        } else {
            pageLoader.style.opacity = 0;
            setTimeout(() => { pageLoader.style.display = "none"; }, 300);
        }
    }
};
