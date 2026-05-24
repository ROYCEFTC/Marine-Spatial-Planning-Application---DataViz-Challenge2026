class OceanGlobe {
    constructor() {
        this.map = null;
        this.activeLayers = {};
        this.layerConfigs = {
            nitrates: {
                name: 'Nitrates (NO3)',
                imageUrl: 'web/tiles/overlays/nitrates.png',
                bounds: [[-36, 14], [-26, 34]],
                legendColors: ['#440154', '#31688e', '#35b779', '#fdcc8a', '#fde725'],
                legendLabels: ['0 umol/L', '5', '10', '15', '20+ umol/L'],
                attribution: 'Data: Copernicus Marine Service'
            },
            salinity: {
                name: 'Salinity (PSU)',
                imageUrl: 'web/tiles/overlays/salinity.png',
                bounds: [[-36, 14], [-26, 34]],
                legendColors: ['#440154', '#31688e', '#35b779', '#fde725', '#fc8961'],
                legendLabels: ['30 PSU', '32', '34', '36', '38+ PSU'],
                attribution: 'Data: Copernicus Marine Service'
            },
            chlorophyll: {
                name: 'Chlorophyll-a',
                imageUrl: 'web/tiles/overlays/chlorophyll.png',
                bounds: [[-36, 14], [-26, 34]],
                legendColors: ['#08306b', '#238b45', '#fed976', '#fd8d3c', '#800026'],
                legendLabels: ['0.01', '0.1', '0.5', '1.0', '10+ mg/m3'],
                attribution: 'Data: Copernicus Marine Service'
            },
            sst: {
                name: 'Sea Surface Temperature',
                imageUrl: 'web/tiles/overlays/sst.png',
                bounds: [[-36, 14], [-26, 34]],
                legendColors: ['#08306b', '#238b45', '#fed976', '#fd8d3c', '#800026'],
                legendLabels: ['10 C', '15', '20', '25', '30+ C'],
                attribution: 'Data: Copernicus Marine Service'
            },
            spm: {
                name: 'Suspended Particulate Matter',
                imageUrl: 'web/tiles/overlays/spm.png',
                bounds: [[-36, 14], [-26, 34]],
                legendColors: ['#ffffff', '#a6cee3', '#1f78b4', '#b2df8a', '#33a02c'],
                legendLabels: ['0', '10', '20', '30', '40+ mg/L'],
                attribution: 'Data: Copernicus Marine Service'
            }
        };
        this.initialize();
    }

    initialize() {
        this.createMap();
        this.setupLayerControls();
        this.updateTimestamp();
    }

    createMap() {
        this.map = L.map('map', {
            center: [-30, 24],
            zoom: 5,
            minZoom: 3,
            maxZoom: 8
        });

        L.tileLayer('https://{s}.basemaps.cartocdn.com/light_all/{z}/{x}/{y}.png', {
            attribution: '&copy; OpenStreetMap contributors &copy; CARTO',
            subdomains: 'abcd',
            maxZoom: 20
        }).addTo(this.map);

        L.control.scale({position: 'bottomleft'}).addTo(this.map);
    }

    setupLayerControls() {
        Object.keys(this.layerConfigs).forEach(layerKey => {
            const checkbox = document.getElementById(layerKey);
            if (checkbox) {
                checkbox.addEventListener('change', (e) => {
                    if (e.target.checked) {
                        this.addLayer(layerKey);
                    } else {
                        this.removeLayer(layerKey);
                    }
                });
            }
        });
    }

    addLayer(layerKey) {
        const config = this.layerConfigs[layerKey];
        if (this.activeLayers[layerKey]) return;

        const overlay = L.imageOverlay(config.imageUrl, config.bounds, {
            opacity: 0.8,
            attribution: config.attribution
        });

        overlay.addTo(this.map);
        this.activeLayers[layerKey] = overlay;

        const checkbox = document.getElementById(layerKey);
        if (checkbox) checkbox.parentElement.classList.add('active');

        this.updateLegend(config);
    }

    removeLayer(layerKey) {
        const layer = this.activeLayers[layerKey];
        if (layer) {
            this.map.removeLayer(layer);
            delete this.activeLayers[layerKey];

            const checkbox = document.getElementById(layerKey);
            if (checkbox) checkbox.parentElement.classList.remove('active');
        }

        if (Object.keys(this.activeLayers).length === 0) {
            this.resetLegend();
        }
    }

    updateLegend(config) {
        const colorBar = document.getElementById('color-bar');
        const legendText = document.getElementById('legend-text');

        if (colorBar && legendText) {
            const gradient = 'linear-gradient(to right, ' + config.legendColors.join(', ') + ')';
            colorBar.style.background = gradient;

            const labels = colorBar.querySelectorAll('.labels span');
            if (labels.length >= 2 && config.legendLabels.length >= 2) {
                labels[0].textContent = config.legendLabels[0];
                labels[labels.length - 1].textContent = config.legendLabels[config.legendLabels.length - 1];
            }

            legendText.textContent = config.name + ' concentration';
        }
    }

    resetLegend() {
        const colorBar = document.getElementById('color-bar');
        const legendText = document.getElementById('legend-text');

        if (colorBar && legendText) {
            colorBar.style.background = '#eee';
            const labels = colorBar.querySelectorAll('.labels span');
            if (labels.length >= 2) {
                labels[0].textContent = 'Low';
                labels[labels.length - 1].textContent = 'High';
            }
            legendText.textContent = 'Select a layer to see legend';
        }
    }

    updateTimestamp() {
        const timestampEl = document.getElementById('timestamp');
        if (timestampEl) {
            fetch('/api/last_update')
                .then(r => r.json())
                .then(data => {
                    timestampEl.textContent = 'Last update: ' + (data.timestamp || new Date().toLocaleString());
                })
                .catch(() => {
                    timestampEl.textContent = 'Last update: 2026-04-28 (Copernicus MyOcean data)';
                });
        }
    }
}

document.addEventListener('DOMContentLoaded', () => {
    window.oceanGlobe = new OceanGlobe();
});
window.OceanGlobe = OceanGlobe;
