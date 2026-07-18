// Theme Toggle Logic for SecureVault
(function() {
    // Determine initially saved theme (default to dark)
    const savedTheme = localStorage.getItem('theme') || 'dark';
    document.documentElement.setAttribute('data-theme', savedTheme);
})();

document.addEventListener('DOMContentLoaded', () => {
    const themeToggleBtns = document.querySelectorAll('.theme-toggle-btn');
    
    themeToggleBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            const currentTheme = document.documentElement.getAttribute('data-theme') || 'dark';
            const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
            
            document.documentElement.setAttribute('data-theme', newTheme);
            localStorage.setItem('theme', newTheme);
            
            // Update icons
            const icon = btn.querySelector('i');
            if (icon) {
                if (newTheme === 'light') {
                    icon.className = 'bi bi-moon-fill';
                } else {
                    icon.className = 'bi bi-sun-fill';
                }
            }
            
            // Dispatch event for other components (like Chart.js) to redraw
            window.dispatchEvent(new CustomEvent('themechanged', { detail: newTheme }));
        });
        
        // Initialize Icon on load
        const currentTheme = document.documentElement.getAttribute('data-theme') || 'dark';
        const icon = btn.querySelector('i');
        if (icon) {
            if (currentTheme === 'light') {
                icon.className = 'bi bi-moon-fill';
            } else {
                icon.className = 'bi bi-sun-fill';
            }
        }
    });
});
