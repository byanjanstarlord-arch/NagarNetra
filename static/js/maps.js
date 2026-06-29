/* NagarNetra - Google Maps JavaScript API Configurations */

let gMapInstance = null;

// Map Theme Definitions
const MAP_THEMES = {
    dark: [
        { elementType: "geometry", stylers: [{ color: "#0b1528" }] },
        { elementType: "labels.text.stroke", stylers: [{ color: "#0b1528" }] },
        { elementType: "labels.text.fill", stylers: [{ color: "#64748b" }] },
        {
            featureType: "administrative.locality",
            elementType: "labels.text.fill",
            stylers: [{ color: "#2563eb" }]
        },
        {
            featureType: "poi",
            elementType: "labels.text.fill",
            stylers: [{ color: "#cbd5e1" }]
        },
        {
            featureType: "poi.park",
            elementType: "geometry",
            stylers: [{ color: "#091c33" }]
        },
        {
            featureType: "road",
            elementType: "geometry",
            stylers: [{ color: "#111827" }]
        },
        {
            featureType: "road",
            elementType: "geometry.stroke",
            stylers: [{ color: "#1f2937" }]
        },
        {
            featureType: "road",
            elementType: "labels.text.fill",
            stylers: [{ color: "#94a3b8" }]
        },
        {
            featureType: "water",
            elementType: "geometry",
            stylers: [{ color: "#020617" }]
        }
    ],
    light: [] // Default standard maps
};

document.addEventListener("themeChanged", (e) => {
    if (gMapInstance && window.google) {
        const theme = e.detail.theme;
        gMapInstance.setOptions({
            styles: MAP_THEMES[theme] || []
        });
    }
});

window.initNagarNetraMap = function (elementId, lat = 20.2961, lng = 85.8245, zoom = 13) {
    if (!window.google || !document.getElementById(elementId)) return null;

    const currentTheme = document.documentElement.getAttribute('data-theme') || 'light';
    
    gMapInstance = new google.maps.Map(document.getElementById(elementId), {
        center: { lat: lat, lng: lng },
        zoom: zoom,
        styles: MAP_THEMES[currentTheme] || [],
        mapTypeControl: false,
        streetViewControl: false,
        fullscreenControl: true
    });

    return gMapInstance;
};
