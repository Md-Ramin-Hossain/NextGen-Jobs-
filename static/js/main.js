
document.addEventListener("DOMContentLoaded", function () {

    // =================================
    // 1. NAVBAR SCROLL EFFECT
    // =================================

    const navbar = document.querySelector(".main-navbar");

    function handleNavbarScroll() {
        if (navbar) {
            navbar.classList.toggle("scrolled", window.scrollY > 30);
        }
    }

    handleNavbarScroll();

    window.addEventListener("scroll", handleNavbarScroll, {
        passive: true
    });


    // =================================
    // 2. SCROLL REVEAL ANIMATION
    // =================================

    const revealSections = document.querySelectorAll(".reveal-section");

    const revealObserver = new IntersectionObserver(function (entries, observer) {

        entries.forEach(function (entry) {

            if (entry.isIntersecting) {
                entry.target.classList.add("is-visible");
                observer.unobserve(entry.target);
            }

        });

    }, {
        threshold: 0.12
    });

    revealSections.forEach(function (section) {
        revealObserver.observe(section);
    });


    // =================================
    // 3. ANIMATED STATISTICS COUNTER
    // =================================

    const counters = document.querySelectorAll(".counter");

    function animateCounter(counter) {

        const target = Number(counter.dataset.target);

        if (!Number.isFinite(target) || target <= 0) {
            counter.textContent = "0";
            return;
        }

        const duration = 1500;
        const startTime = performance.now();

        function updateCounter(currentTime) {

            const elapsed = currentTime - startTime;
            const progress = Math.min(elapsed / duration, 1);

            const easedProgress = 1 - Math.pow(1 - progress, 3);

            const currentValue = Math.floor(target * easedProgress);

            counter.textContent = currentValue.toLocaleString();

            if (progress < 1) {
                requestAnimationFrame(updateCounter);
            } else {
                counter.textContent = target.toLocaleString();
            }

        }

        requestAnimationFrame(updateCounter);
    }

    const counterObserver = new IntersectionObserver(function (entries, observer) {

        entries.forEach(function (entry) {

            if (entry.isIntersecting) {

                animateCounter(entry.target);

                observer.unobserve(entry.target);

            }

        });

    }, {
        threshold: 0.5
    });

    counters.forEach(function (counter) {
        counterObserver.observe(counter);
    });


    // =================================
    // 4. PREVENT EMPTY SEARCH
    // =================================

    const searchForm = document.querySelector(".hero-search-form");

    if (searchForm) {

        searchForm.addEventListener("submit", function (event) {

            const searchInput = searchForm.querySelector('input[name="q"]');

            if (!searchInput || !searchInput.value.trim()) {
                event.preventDefault();

                if (searchInput) {
                    searchInput.focus();
                    searchInput.placeholder = "Please enter a job title or keyword";
                }
            }

        });

    }

});
