
document.addEventListener("DOMContentLoaded", function () {

    // Prevent duplicate initialization if script is loaded more than once
    if (document.body.dataset.adminDashboardInitialized === "true") {
        return;
    }

    document.body.dataset.adminDashboardInitialized = "true";


    // =====================================
    // THEME MANAGEMENT
    // =====================================

    const themeToggle = document.getElementById("adminThemeToggle");
    const themeIcon = document.getElementById("adminThemeIcon");
    const body = document.body;

    function applyTheme(theme) {

        body.setAttribute("data-admin-theme", theme);

        if (themeIcon) {
            themeIcon.className = theme === "dark"
                ? "bi bi-sun-fill"
                : "bi bi-moon-stars-fill";
        }

        if (themeToggle) {
            const label = theme === "dark"
                ? "Switch to Light Mode"
                : "Switch to Dark Mode";

            themeToggle.setAttribute("aria-label", label);
            themeToggle.setAttribute(
                "title",
                theme === "dark" ? "Light Mode" : "Dark Mode"
            );
        }

        try {
            localStorage.setItem("adminTheme", theme);
        } catch (error) {
            console.warn("Could not save theme preference:", error);
        }
    }

    // Load saved theme
    let savedTheme = "light";

    try {
        savedTheme = localStorage.getItem("adminTheme") || "light";
    } catch (error) {
        console.warn("Could not read saved theme:", error);
    }

    applyTheme(savedTheme);

    // Theme toggle click
    if (themeToggle) {

        themeToggle.addEventListener("click", function (event) {

            event.preventDefault();

            const currentTheme =
                body.getAttribute("data-admin-theme") || "light";

            const newTheme =
                currentTheme === "dark" ? "light" : "dark";

            applyTheme(newTheme);

        });

    }


    // =====================================
    // GLOBAL SEARCH
    // =====================================

    const searchInput = document.querySelector(
        ".admin-global-search input"
    );

    function searchCurrentPage(query) {

        const normalizedQuery = query.toLowerCase().trim();

        const tableRows = document.querySelectorAll(
            ".admin-main-content table tbody tr"
        );

        tableRows.forEach(function (row) {

            if (
                row.classList.contains("empty-row") ||
                row.id === "categoryEmptyState"
            ) {
                return;
            }

            const matched = row.textContent
                .toLowerCase()
                .includes(normalizedQuery);

            row.style.display =
                normalizedQuery === "" || matched ? "" : "none";

        });

        const dashboardItems = document.querySelectorAll(
            ".admin-main-content .searchable-item"
        );

        dashboardItems.forEach(function (item) {

            const matched = item.textContent
                .toLowerCase()
                .includes(normalizedQuery);

            item.style.display =
                normalizedQuery === "" || matched ? "" : "none";

        });

    }

    if (searchInput) {

        searchInput.addEventListener("input", function () {
            searchCurrentPage(this.value);
        });

        searchInput.addEventListener("keydown", function (event) {

            if (event.key === "Escape") {
                this.value = "";
                searchCurrentPage("");
                this.blur();
            }

        });

    }


    // =====================================
    // SEARCH SHORTCUT: CTRL + K
    // =====================================

    document.addEventListener("keydown", function (event) {

        if (
            (event.ctrlKey || event.metaKey) &&
            event.key.toLowerCase() === "k"
        ) {

            if (searchInput) {
                event.preventDefault();
                searchInput.focus();
                searchInput.select();
            }

        }

    });


    // =====================================
    // SIDEBAR MANAGEMENT
    // =====================================

    const sidebar = document.getElementById("adminSidebar");
    const toggleButton = document.getElementById("sidebarToggle");
    const overlay = document.querySelector(".sidebar-overlay");

    function openSidebar() {

        if (!sidebar) return;

        sidebar.classList.add("show");

        if (overlay) {
            overlay.classList.add("show");
        }

        body.style.overflow = "hidden";
    }

    function closeSidebar() {

        if (!sidebar) return;

        sidebar.classList.remove("show");

        if (overlay) {
            overlay.classList.remove("show");
        }

        body.style.overflow = "";
    }

    if (sidebar && toggleButton) {

        toggleButton.addEventListener("click", function () {

            if (sidebar.classList.contains("show")) {
                closeSidebar();
            } else {
                openSidebar();
            }

        });

    }

    if (overlay) {
        overlay.addEventListener("click", closeSidebar);
    }

    if (sidebar) {

        sidebar.querySelectorAll(".sidebar-link").forEach(function (link) {

            link.addEventListener("click", function () {

                if (window.innerWidth <= 991) {
                    closeSidebar();
                }

            });

        });

    }

    document.addEventListener("keydown", function (event) {

        if (event.key === "Escape") {
            closeSidebar();
        }

    });

    window.addEventListener("resize", function () {

        if (window.innerWidth > 991) {
            closeSidebar();
        }

    });


    // =====================================
    // DASHBOARD STATISTICS ANIMATION
    // =====================================

    const statCards = document.querySelectorAll(".stat-card");

    statCards.forEach(function (card, index) {

        card.style.opacity = "0";
        card.style.transform = "translateY(15px)";

        setTimeout(function () {

            card.style.transition =
                "opacity 0.4s ease, transform 0.4s ease";

            card.style.opacity = "1";
            card.style.transform = "translateY(0)";

        }, index * 80);

    });

});
