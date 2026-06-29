/* NagarNetra - Theme Engine */

(function () {
    const THEME_KEY = 'nagarnetra-theme';
    const DEFAULT_THEME = 'light';

    // Retrieve theme preference
    function getSavedTheme() {
        return localStorage.getItem(THEME_KEY);
    }

    // Determine system preference
    function getSystemTheme() {
        if (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) {
            return 'dark';
        }
        return DEFAULT_THEME;
    }

    function getCookie(name) {
        let cookieValue = null;
        if (document.cookie && document.cookie !== '') {
            const cookies = document.cookie.split(';');
            for (let i = 0; i < cookies.length; i++) {
                const cookie = cookies[i].trim();
                if (cookie.substring(0, name.length + 1) === (name + '=')) {
                    cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                    break;
                }
            }
        }
        return cookieValue;
    }

    // Apply theme changes to DOM
    function applyTheme(theme) {
        document.documentElement.setAttribute('data-theme', theme);
        localStorage.setItem(THEME_KEY, theme);
        
        // Save theme to user profile via API if logged in
        fetch('/auth/api/theme/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': getCookie('csrftoken') || ''
            },
            body: JSON.stringify({ theme: theme })
        }).catch(() => {});

        // Dispatch custom theme changed event
        const event = new CustomEvent('themeChanged', { detail: { theme: theme } });
        document.dispatchEvent(event);
    }


    // Initialize theme configuration
    function initTheme() {
        const savedTheme = getSavedTheme();
        const activeTheme = savedTheme || getSystemTheme();
        applyTheme(activeTheme);
    }

    // Global toggle theme function
    window.toggleTheme = function () {
        const currentTheme = document.documentElement.getAttribute('data-theme') || DEFAULT_THEME;
        const nextTheme = currentTheme === 'dark' ? 'light' : 'dark';
        applyTheme(nextTheme);
        return nextTheme;
    };

    // Run theme initialization instantly before DOM parsing to prevent flashes
    initTheme();
    
    document.addEventListener('DOMContentLoaded', () => {
        const savedTheme = getSavedTheme() || getSystemTheme();
        const event = new CustomEvent('themeLoaded', { detail: { theme: savedTheme } });
        document.dispatchEvent(event);
    });
})();
