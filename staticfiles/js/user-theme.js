
/* =========================================
   USER THEME SYSTEM
   SEEKER + RECRUITER
========================================= */

document.addEventListener('DOMContentLoaded', function () {

    const themeToggle = document.getElementById('userThemeToggle');
    const themeIcon = document.getElementById('userThemeIcon');

    const STORAGE_KEY = 'userDashboardTheme';

    // Stop if theme button does not exist
    if (!themeToggle || !themeIcon) {
        return;
    }


    /* =====================================
       APPLY THEME
    ===================================== */

    function applyTheme(theme, save = true) {

        if (theme !== 'dark' && theme !== 'light') {
            theme = 'light';
        }

        document.documentElement.setAttribute(
            'data-user-theme',
            theme
        );


        // Save selected theme
        if (save) {
            localStorage.setItem(STORAGE_KEY, theme);
        }


        // Update icon and tooltip
        if (theme === 'dark') {

            themeIcon.className = 'bi bi-sun-fill';

            themeToggle.title = 'Switch to Light Mode';

            themeToggle.setAttribute(
                'aria-label',
                'Switch to Light Mode'
            );

        } else {

            themeIcon.className = 'bi bi-moon-stars-fill';

            themeToggle.title = 'Switch to Dark Mode';

            themeToggle.setAttribute(
                'aria-label',
                'Switch to Dark Mode'
            );
        }
    }


    /* =====================================
       LOAD SAVED THEME
    ===================================== */

    const savedTheme =
        localStorage.getItem(STORAGE_KEY) || 'light';

    applyTheme(savedTheme, false);


    /* =====================================
       THEME TOGGLE CLICK
    ===================================== */

    themeToggle.addEventListener('click', function () {

        const currentTheme =
            document.documentElement.getAttribute('data-user-theme');

        const newTheme =
            currentTheme === 'dark' ? 'light' : 'dark';

        applyTheme(newTheme);

    });

});
