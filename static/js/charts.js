/* NagarNetra - Chart.js Wrapper Setup */

// Listen for theme changing events to refresh chart styles
document.addEventListener("themeChanged", (e) => {
    const activeTheme = e.detail.theme;
    updateAllChartsTheme(activeTheme);
});

function updateAllChartsTheme(theme) {
    if (!window.Chart) return;
    
    // Configure defaults for Chart.js depending on active theme
    const textColor = theme === "dark" ? "#D1D5DB" : "#475569";
    const gridColor = theme === "dark" ? "rgba(255, 255, 255, 0.08)" : "rgba(0, 0, 0, 0.06)";

    Chart.defaults.color = textColor;
    Chart.defaults.scale.grid.color = gridColor;

    // Update active instances if any
    Object.values(Chart.instances).forEach(chart => {
        if (chart.options.scales) {
            if (chart.options.scales.x && chart.options.scales.x.grid) {
                chart.options.scales.x.grid.color = gridColor;
            }
            if (chart.options.scales.y && chart.options.scales.y.grid) {
                chart.options.scales.y.grid.color = gridColor;
            }
        }
        chart.update();
    });
}
