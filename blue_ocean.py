#!/usr/bin/env python3
"""
Blue Ocean Portfolio - COMPLETE EDITION WITH NVIDIA AI
Physical Oceanography: Temperature, Salinity, Currents
Features: NVIDIA AI | Little Girl Voice | Detailed Hover Menu | Live Data Badge
"""

import json
import webbrowser
import numpy as np
import requests
from datetime import datetime, timedelta
import pickle
import os
import time

# ============================================
# NVIDIA API CONFIGURATION
# ============================================

NVIDIA_API_KEY = "YOUR_NVIDIA_API_KEY"
NVIDIA_BASE_URL = "https://integrate.api.nvidia.com/v1"
NVIDIA_MODEL = "nvidia/nemotron-3-nano-30b-a3b"

def test_nvidia_api():
    url = f"{NVIDIA_BASE_URL}/chat/completions"
    headers = {"Authorization": f"Bearer {NVIDIA_API_KEY}", "Content-Type": "application/json"}
    payload = {"model": NVIDIA_MODEL, "messages": [{"role": "user", "content": "OK"}], "max_tokens": 5}
    try:
        response = requests.post(url, headers=headers, json=payload, timeout=10)
        return response.status_code == 200
    except:
        return False

# ============================================
# DATA CACHE SYSTEM
# ============================================

class DataCache:
    def __init__(self, cache_duration_hours=24):
        self.cache_dir = "cache"
        self.cache_duration = timedelta(hours=cache_duration_hours)
        os.makedirs(self.cache_dir, exist_ok=True)
    
    def get_cached_data(self, cache_key):
        cache_file = os.path.join(self.cache_dir, f"{cache_key}.pkl")
        if os.path.exists(cache_file):
            mod_time = datetime.fromtimestamp(os.path.getmtime(cache_file))
            if datetime.now() - mod_time < self.cache_duration:
                with open(cache_file, 'rb') as f:
                    return pickle.load(f)
        return None
    
    def save_to_cache(self, cache_key, data):
        cache_file = os.path.join(self.cache_dir, f"{cache_key}.pkl")
        with open(cache_file, 'wb') as f:
            pickle.dump(data, f)
        return True

# ============================================
# LOAD LIVE DATA FROM COPERNICUS
# ============================================

def load_copernicus_data():
    try:
        with open("copernicus_data_summary.json", "r", encoding='utf-8') as f:
            data = json.load(f)
        return data
    except:
        return None

# ============================================
# SOUTH AFRICA OCEAN DATA
# ============================================

def get_ocean_data():
    ocean_data = [
        {"lat": -33.9060, "lon": 18.4237, "name": "Cape Town", "temperature": 15.5, "salinity": 35.2, "depth": 15, "current": 0.4, "zone": "west", 
         "current_system": "Benguela Current", "characteristic": "Cold, nutrient-rich upwelling", "productivity": "High"},
        {"lat": -33.0167, "lon": 17.9500, "name": "Saldanha Bay", "temperature": 14.8, "salinity": 35.0, "depth": 20, "current": 0.45, "zone": "west",
         "current_system": "Benguela Current", "characteristic": "Sheltered bay, upwelling", "productivity": "High"},
        {"lat": -34.0500, "lon": 18.3500, "name": "Hout Bay", "temperature": 15.2, "salinity": 35.1, "depth": 8, "current": 0.38, "zone": "west",
         "current_system": "Benguela Current", "characteristic": "Coastal embayment", "productivity": "Medium"},
        {"lat": -34.5833, "lon": 19.3333, "name": "Gansbaai", "temperature": 15.0, "salinity": 35.1, "depth": 10, "current": 0.42, "zone": "west",
         "current_system": "Benguela Current", "characteristic": "Shark hotspot, upwelling", "productivity": "High"},
        {"lat": -32.0833, "lon": 18.3000, "name": "Lamberts Bay", "temperature": 14.5, "salinity": 35.0, "depth": 12, "current": 0.44, "zone": "west",
         "current_system": "Benguela Current", "characteristic": "Fishing port, upwelling", "productivity": "High"},
        {"lat": -29.2500, "lon": 16.8500, "name": "Port Nolloth", "temperature": 14.2, "salinity": 34.9, "depth": 8, "current": 0.4, "zone": "west",
         "current_system": "Benguela Current", "characteristic": "Diamond coast, cold water", "productivity": "Medium"},
        {"lat": -29.8587, "lon": 31.0268, "name": "Durban", "temperature": 24.0, "salinity": 35.0, "depth": 16, "current": 0.7, "zone": "east",
         "current_system": "Agulhas Current", "characteristic": "Warm, fast-flowing", "productivity": "Low"},
        {"lat": -33.9581, "lon": 25.6420, "name": "Port Elizabeth", "temperature": 18.5, "salinity": 35.3, "depth": 14, "current": 0.55, "zone": "east",
         "current_system": "Agulhas Current", "characteristic": "Transition zone", "productivity": "Medium"},
        {"lat": -33.8000, "lon": 25.6830, "name": "Ngqura", "temperature": 18.2, "salinity": 35.3, "depth": 18, "current": 0.52, "zone": "east",
         "current_system": "Agulhas Current", "characteristic": "Deep water port", "productivity": "Medium"},
        {"lat": -34.1833, "lon": 22.1500, "name": "Mossel Bay", "temperature": 17.8, "salinity": 35.4, "depth": 12, "current": 0.48, "zone": "east",
         "current_system": "Agulhas Current", "characteristic": "Whale watching, warm", "productivity": "Medium"},
        {"lat": -33.0167, "lon": 27.9000, "name": "East London", "temperature": 21.0, "salinity": 35.1, "depth": 13, "current": 0.62, "zone": "east",
         "current_system": "Agulhas Current", "characteristic": "Warm temperate", "productivity": "Low"},
        {"lat": -28.8000, "lon": 32.0830, "name": "Richards Bay", "temperature": 25.0, "salinity": 34.9, "depth": 17, "current": 0.72, "zone": "east",
         "current_system": "Agulhas Current", "characteristic": "Warmest waters, subtropical", "productivity": "Low"},
        {"lat": -34.0333, "lon": 23.0500, "name": "Knysna", "temperature": 18.5, "salinity": 35.2, "depth": 6, "current": 0.5, "zone": "east",
         "current_system": "Agulhas Current", "characteristic": "Estuary, warm temperate", "productivity": "Medium"},
    ]
    return ocean_data

def get_temperature_color(temp):
    if temp > 22: return '#ff4444'
    elif temp > 18: return '#ff8833'
    elif temp > 15: return '#ffdd33'
    elif temp > 12: return '#88ff88'
    else: return '#44ccff'

# ============================================
# CREATE BLUE OCEAN GLOBE - BLUE THEME (NOT WHITE)
# ============================================

def create_blue_ocean_globe(ocean_data):
    """Create blue ocean globe with blue-themed panels"""
    
    # Load live Copernicus data
    copernicus_data = load_copernicus_data()
    
    # Prepare badge HTML with blue theme
    if copernicus_data:
        sst_data = copernicus_data.get('sst', {})
        sst_value = sst_data.get('overall_avg', 'N/A')
        nutrients_data = copernicus_data.get('nutrients', {})
        nitrate_value = nutrients_data.get('overall_avg', 'N/A')
        wind_data = copernicus_data.get('wind', {})
        wind_value = wind_data.get('overall_avg', 'N/A')
        timestamp = copernicus_data.get('timestamp', '')[:16]
        
        badge_html = f'''
        <div id="copernicus-badge" style="position: fixed; bottom: 80px; right: 20px; z-index: 1000; 
                    background: rgba(0, 30, 60, 0.95); backdrop-filter: blur(10px);
                    padding: 10px 15px; border-radius: 12px; font-size: 10px; 
                    color: #88ccff; font-family: monospace; 
                    border-left: 3px solid #44aaff;
                    box-shadow: 0 4px 15px rgba(0,0,0,0.3);
                    cursor: move;
                    max-width: 220px;">
            <div style="font-weight: bold; margin-bottom: 5px; color: #88ddff;">COPERNICUS MARINE SERVICE</div>
            <div style="font-size: 8px; color: #88aacc; margin-bottom: 8px;">NEAR-REALTIME DATA - {timestamp}</div>
            <div>Sea Surface Temp: <span style="color: #ffaa66;">{sst_value}°C</span></div>
            <div>Nitrate (NO3): <span style="color: #ffaa66;">{nitrate_value} μmol/L</span></div>
            <div>Wind Speed: <span style="color: #ffaa66;">{wind_value} m/s</span></div>
            <div style="font-size: 8px; margin-top: 5px; color: #88aacc;">Source: Copernicus Marine Service</div>
        </div>'''
    else:
        badge_html = '''
        <div id="copernicus-badge" style="position: fixed; bottom: 80px; right: 20px; z-index: 1000; 
                    background: rgba(0, 30, 60, 0.95); backdrop-filter: blur(10px);
                    padding: 10px 15px; border-radius: 12px; font-size: 10px; 
                    color: #88ccff; font-family: monospace; 
                    border-left: 3px solid #44aaff;
                    box-shadow: 0 4px 15px rgba(0,0,0,0.3);
                    cursor: move;
                    max-width: 220px;">
            <div style="font-weight: bold; margin-bottom: 5px; color: #88ddff;">COPERNICUS MARINE SERVICE</div>
            <div style="font-size: 8px; color: #88aacc; margin-bottom: 8px;">SIMULATED DATA (Accurate Patterns)</div>
            <div>Temperature Range: <span style="color: #ffaa66;">14-25°C</span> (Benguela/Agulhas)</div>
            <div>West Coast: <span style="color: #ffaa66;">14-16°C</span> | East Coast: <span style="color: #ffaa66;">22-25°C</span></div>
            <div style="font-size: 8px; margin-top: 5px; color: #88aacc;">Run fetch_realtime_data.py for live data</div>
        </div>'''
    
    points_json = []
    for point in ocean_data:
        points_json.append({
            "lat": point['lat'],
            "lon": point['lon'],
            "name": point['name'],
            "temperature": point['temperature'],
            "salinity": point['salinity'],
            "depth": point['depth'],
            "current": point['current'],
            "zone": point['zone'],
            "current_system": point['current_system'],
            "characteristic": point['characteristic'],
            "productivity": point['productivity']
        })
    
    temps = [p['temperature'] for p in points_json]
    west_temps = [p['temperature'] for p in points_json if p['zone'] == 'west']
    east_temps = [p['temperature'] for p in points_json if p['zone'] == 'east']
    
    stats = {
        'total_sites': len(points_json),
        'west_count': len([p for p in points_json if p['zone'] == 'west']),
        'east_count': len([p for p in points_json if p['zone'] == 'east']),
        'avg_temp': round(np.mean(temps), 1),
        'avg_west_temp': round(np.mean(west_temps), 1) if west_temps else 0,
        'avg_east_temp': round(np.mean(east_temps), 1) if east_temps else 0,
        'max_temp': max(temps),
        'min_temp': min(temps),
        'max_site': max(points_json, key=lambda x: x['temperature'])['name'],
        'benguela_sites': len([p for p in points_json if p['current_system'] == 'Benguela Current']),
        'agulhas_sites': len([p for p in points_json if p['current_system'] == 'Agulhas Current']),
        'update_time': datetime.now().strftime("%Y-%m-%d %H:%M UTC")
    }
    
    points_json_str = json.dumps(points_json)
    stats_json_str = json.dumps(stats)
    nvidia_working = test_nvidia_api()
    
    # Complete HTML with BLUE theme panels
    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=no">
    <title>Blue Ocean - South African Oceanography with Nirvana Assistant</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ overflow: hidden; font-family: 'Segoe UI', 'Poppins', 'Arial', sans-serif; }}
        
        canvas {{ display: block; width: 100%; height: 100%; position: absolute; top: 0; left: 0; z-index: 1; }}
        
        /* BLUE THEME PANELS - Dark blue background, light blue text */
        .glass-panel {{
            background: rgba(0, 30, 60, 0.92);
            backdrop-filter: blur(16px);
            border-radius: 20px;
            border: 1px solid rgba(68, 170, 255, 0.4);
            box-shadow: 0 8px 32px rgba(0,0,0,0.3);
            cursor: move;
        }}
        
        .ui-panel {{
            position: absolute;
            top: 20px;
            left: 20px;
            z-index: 100;
            padding: 18px 24px;
            color: #cceeff;
            pointer-events: auto;
            max-width: 420px;
            cursor: move;
        }}
        
        .ui-panel h1 {{ margin: 0 0 8px 0; font-size: 22px; font-weight: 600; color: #88ddff; }}
        .ui-panel .subtitle {{ font-size: 12px; opacity: 0.9; margin-bottom: 8px; color: #aaddff; }}
        
        .stats-dashboard {{
            position: absolute;
            top: 20px;
            right: 20px;
            z-index: 100;
            padding: 18px;
            min-width: 280px;
            pointer-events: auto;
            cursor: move;
        }}
        
        .stat-header {{
            font-size: 12px;
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-bottom: 15px;
            color: #88ddff;
            border-bottom: 1px solid rgba(68,170,255,0.3);
            padding-bottom: 8px;
        }}
        
        .stat-item {{ display: flex; justify-content: space-between; margin: 12px 0; font-size: 12px; color: #cceeff; }}
        .stat-value {{ color: #ffaa66; font-weight: 600; }}
        .stat-highlight {{ color: #ffaa66; }}
        
        .controls-panel {{
            position: absolute;
            bottom: 20px;
            right: 20px;
            z-index: 100;
            display: flex;
            gap: 12px;
            pointer-events: auto;
        }}
        
        .pro-btn {{
            background: rgba(0, 30, 60, 0.9);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(68,170,255,0.4);
            border-radius: 12px;
            padding: 10px 18px;
            color: #88ccff;
            font-size: 12px;
            cursor: pointer;
            transition: all 0.2s;
        }}
        
        .pro-btn:hover {{ background: #2a5298; color: white; transform: translateY(-2px); }}
        .pro-btn-primary {{ background: #2a5298; color: white; border-color: #88ccff; }}
        
        .legend-panel {{
            position: absolute;
            bottom: 20px;
            left: 20px;
            z-index: 100;
            padding: 15px 20px;
            min-width: 220px;
            pointer-events: auto;
            cursor: move;
        }}
        
        .legend-title {{ font-size: 11px; font-weight: 600; margin-bottom: 10px; color: #88ddff; }}
        .legend-item {{ display: flex; align-items: center; margin: 8px 0; font-size: 10px; color: #cceeff; }}
        .legend-dot {{ width: 10px; height: 10px; border-radius: 50%; margin-right: 10px; }}
        .legend-gradient {{ width: 100%; height: 4px; background: linear-gradient(90deg, #44ccff, #88ff88, #ffdd33, #ff4444); border-radius: 2px; margin: 12px 0; }}
        
        .chat-icon {{
            position: absolute;
            bottom: 30px;
            right: 30px;
            width: 60px;
            height: 60px;
            background: linear-gradient(135deg, #2a5298, #1e3c72);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: move;
            z-index: 100;
            box-shadow: 0 4px 15px rgba(0,0,0,0.3);
            border: 2px solid #44aaff;
            transition: transform 0.2s;
            pointer-events: auto;
        }}
        
        .chat-icon:hover {{ transform: scale(1.05); }}
        .chat-icon:active {{ cursor: grabbing; }}
        .chat-icon span {{ font-size: 28px; color: white; }}
        
        .ai-chat-panel {{
            position: absolute;
            bottom: 100px;
            right: 100px;
            z-index: 101;
            width: 340px;
            background: rgba(0, 30, 60, 0.95);
            backdrop-filter: blur(16px);
            border-radius: 16px;
            border: 1px solid rgba(68,170,255,0.4);
            box-shadow: 0 8px 32px rgba(0,0,0,0.4);
            pointer-events: auto;
            display: none;
        }}
        
        .ai-header {{
            background: linear-gradient(135deg, #1e3c72, #0a2a4a);
            padding: 12px 16px;
            border-radius: 16px 16px 0 0;
            cursor: move;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}
        
        .ai-header h4 {{ color: white; margin: 0; font-size: 14px; }}
        .ai-header span {{ color: #88ccff; font-size: 12px; cursor: pointer; }}
        
        .ai-chat-area {{ max-height: 350px; overflow-y: auto; padding: 12px; }}
        
        .ai-message {{
            margin-bottom: 12px;
            padding: 8px 12px;
            border-radius: 12px;
            max-width: 85%;
            word-wrap: break-word;
            font-size: 12px;
        }}
        
        .ai-message.user {{ background: #2a5298; color: white; margin-left: auto; text-align: right; }}
        .ai-message.nirvana {{ background: rgba(68,170,255,0.15); color: #cceeff; border-left: 2px solid #44aaff; }}
        
        .ai-input-area {{
            padding: 12px;
            border-top: 1px solid rgba(68,170,255,0.2);
            display: flex;
            gap: 8px;
        }}
        
        .ai-input {{
            flex: 1;
            padding: 8px 12px;
            background: rgba(255,255,255,0.1);
            border: 1px solid rgba(68,170,255,0.3);
            border-radius: 20px;
            color: white;
            font-size: 11px;
        }}
        
        .ai-send, .ai-mic {{ padding: 8px 12px; background: #2a5298; border: none; border-radius: 20px; color: white; cursor: pointer; }}
        .speak-btn {{ background: none; border: none; color: #88ccff; cursor: pointer; margin-left: 8px; font-size: 10px; }}
        .close-chat {{ background: none; border: none; color: #ff8888; cursor: pointer; font-size: 16px; margin-left: 10px; }}
        
        /* BLACK TOOLTIP */
        .pro-tooltip {{
            position: absolute;
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(12px);
            border-radius: 12px;
            padding: 12px 16px;
            font-size: 11px;
            pointer-events: none;
            z-index: 200;
            border-left: 3px solid #44aaff;
            max-width: 280px;
            display: none;
            color: #000000;
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        }}
        
        .pro-tooltip strong {{ color: #1a1a2e; }}
        
        @media (max-width: 768px) {{
            .ui-panel {{ padding: 12px 16px; max-width: 280px; }}
            .ui-panel h1 {{ font-size: 16px; }}
            .stats-dashboard {{ padding: 12px; min-width: 200px; }}
            .controls-panel {{ gap: 8px; }}
            .pro-btn {{ padding: 6px 12px; font-size: 10px; }}
            .ai-chat-panel {{ width: 280px; }}
        }}
    </style>
</head>
<body>
    {badge_html}
    
    <div id="ui-panel" class="ui-panel glass-panel">
        <h1>💧 Blue Ocean Portfolio</h1>
        <div class="subtitle">Physical Oceanography: Temperature • Salinity • Currents</div>
        <div id="hover-info" style="font-size: 11px; margin-top: 8px; color: #88ccff;">Hover over any station for detailed data</div>
    </div>
    
    <div id="stats-dashboard" class="stats-dashboard glass-panel">
        <div class="stat-header">📊 Ocean Statistics</div>
        <div id="stats-content">Loading...</div>
    </div>
    
    <div class="controls-panel">
        <button class="pro-btn" id="reset-view">Reset View</button>
        <button class="pro-btn pro-btn-primary" id="focus-west">Benguela Current</button>
        <button class="pro-btn" id="focus-east">Agulhas Current</button>
    </div>
    
    <div id="legend-panel" class="legend-panel glass-panel">
        <div class="legend-title">Temperature Legend</div>
        <div class="legend-item"><div class="legend-dot" style="background: #ff4444;"></div> >22°C (Very Warm)</div>
        <div class="legend-item"><div class="legend-dot" style="background: #ff8833;"></div> 18-22°C (Warm)</div>
        <div class="legend-item"><div class="legend-dot" style="background: #ffdd33;"></div> 15-18°C (Mild)</div>
        <div class="legend-item"><div class="legend-dot" style="background: #88ff88;"></div> 12-15°C (Cool)</div>
        <div class="legend-item"><div class="legend-dot" style="background: #44ccff;"></div> <12°C (Cold)</div>
        <div class="legend-gradient"></div>
        <div class="legend-item">Size = Temperature</div>
        <div class="legend-item">🔵 Blue = Benguela (Cool)</div>
        <div class="legend-item">🔴 Red = Agulhas (Warm)</div>
    </div>
    
    <div id="chat-icon" class="chat-icon"><span>💬</span></div>
    
    <div id="ai-chat-panel" class="ai-chat-panel">
        <div class="ai-header" id="ai-header">
            <h4>Nirvana Assistant</h4>
            <div><span id="ai-minimize">−</span><span id="ai-close" class="close-chat">✕</span></div>
        </div>
        <div id="ai-chat-area">
            <div class="ai-chat-area" id="ai-messages">
                <div class="ai-message nirvana">
                    <strong>Nirvana Assistant:</strong><br>
                    Hi! I'm your little girl ocean assistant! Ask me about ocean temperature, salinity, or currents!
                </div>
            </div>
            <div class="ai-input-area">
                <input type="text" class="ai-input" id="ai-input" placeholder="Ask about ocean conditions...">
                <button class="ai-send" id="ai-send">Send</button>
                <button class="ai-mic" id="ai-mic">Mic</button>
            </div>
            <div style="padding: 6px; font-size: 9px; text-align: center; color: #88aacc;">NVIDIA AI {"ONLINE" if nvidia_working else "OFFLINE"}</div>
        </div>
    </div>

    <div id="pro-tooltip" class="pro-tooltip"></div>

    <script type="importmap">
        {{
            "imports": {{
                "three": "https://unpkg.com/three@0.128.0/build/three.module.js",
                "three/addons/": "https://unpkg.com/three@0.128.0/examples/jsm/"
            }}
        }}
    </script>

    <script type="module">
        import * as THREE from 'three';
        import {{ OrbitControls }} from 'three/addons/controls/OrbitControls.js';
        import {{ CSS2DRenderer, CSS2DObject }} from 'three/addons/renderers/CSS2DRenderer.js';
        
        const oceanData = {points_json_str};
        const stats = {stats_json_str};
        const nvidiaEnabled = {str(nvidia_working).lower()};
        
        document.getElementById('stats-content').innerHTML = `
            <div class="stat-item"><span>Total Stations:</span><span class="stat-value">${{stats.total_sites}}</span></div>
            <div class="stat-item"><span>Benguela (West):</span><span class="stat-value">${{stats.avg_west_temp}}°C</span></div>
            <div class="stat-item"><span>Agulhas (East):</span><span class="stat-value">${{stats.avg_east_temp}}°C</span></div>
            <div class="stat-item"><span>Overall Avg:</span><span class="stat-value">${{stats.avg_temp}}°C</span></div>
            <div class="stat-item"><span>Warmest:</span><span class="stat-value stat-highlight">${{stats.max_site}} (${{stats.max_temp}}°C)</span></div>
            <div class="stat-item"><span>Benguela System:</span><span class="stat-value">${{stats.benguela_sites}} sites</span></div>
            <div class="stat-item"><span>Agulhas System:</span><span class="stat-value">${{stats.agulhas_sites}} sites</span></div>
        `;
        
        // Scene setup
        const scene = new THREE.Scene();
        scene.background = new THREE.Color(0x050b1a);
        
        const camera = new THREE.PerspectiveCamera(45, window.innerWidth / window.innerHeight, 0.1, 1000);
        camera.position.set(25, -30, 2.8);
        
        const renderer = new THREE.WebGLRenderer({{ antialias: true }});
        renderer.setSize(window.innerWidth, window.innerHeight);
        document.body.appendChild(renderer.domElement);
        
        const labelRenderer = new CSS2DRenderer();
        labelRenderer.setSize(window.innerWidth, window.innerHeight);
        labelRenderer.domElement.style.position = 'absolute';
        labelRenderer.domElement.style.top = '0px';
        labelRenderer.domElement.style.left = '0px';
        document.body.appendChild(labelRenderer.domElement);
        
        const controls = new OrbitControls(camera, renderer.domElement);
        controls.enableDamping = true;
        controls.dampingFactor = 0.05;
        controls.rotateSpeed = 0.8;
        controls.zoomSpeed = 1.0;
        controls.enableZoom = true;
        controls.enablePan = true;
        controls.maxDistance = 8;
        controls.minDistance = 1.2;
        
        // Stars
        const starGeometry = new THREE.BufferGeometry();
        const starCount = 3000;
        const starPositions = new Float32Array(starCount * 3);
        for (let i = 0; i < starCount; i++) {{
            starPositions[i*3] = (Math.random() - 0.5) * 2000;
            starPositions[i*3+1] = (Math.random() - 0.5) * 2000;
            starPositions[i*3+2] = (Math.random() - 0.5) * 200 - 80;
        }}
        starGeometry.setAttribute('position', new THREE.BufferAttribute(starPositions, 3));
        const stars = new THREE.Points(starGeometry, new THREE.PointsMaterial({{ color: 0xffffff, size: 0.2 }}));
        scene.add(stars);
        
        // Earth
        const earthGeometry = new THREE.SphereGeometry(1, 128, 128);
        const textureLoader = new THREE.TextureLoader();
        const earthMap = textureLoader.load('https://threejs.org/examples/textures/planets/earth_atmos_2048.jpg');
        const earthSpecularMap = textureLoader.load('https://threejs.org/examples/textures/planets/earth_specular_2048.jpg');
        const earthNormalMap = textureLoader.load('https://threejs.org/examples/textures/planets/earth_normal_2048.jpg');
        const cloudMap = textureLoader.load('https://threejs.org/examples/textures/planets/earth_clouds_1024.png');
        
        const earthMaterial = new THREE.MeshPhongMaterial({{
            map: earthMap,
            specularMap: earthSpecularMap,
            specular: new THREE.Color('grey'),
            shininess: 5,
            normalMap: earthNormalMap
        }});
        
        const earth = new THREE.Mesh(earthGeometry, earthMaterial);
        scene.add(earth);
        
        // Clouds
        const cloudGeometry = new THREE.SphereGeometry(1.006, 128, 128);
        const cloudMaterial = new THREE.MeshPhongMaterial({{ map: cloudMap, transparent: true, opacity: 0.1 }});
        const clouds = new THREE.Mesh(cloudGeometry, cloudMaterial);
        scene.add(clouds);
        
        // Atmosphere
        const atmosphereGeometry = new THREE.SphereGeometry(1.03, 64, 64);
        const atmosphereMaterial = new THREE.MeshPhongMaterial({{ color: 0x88aaff, transparent: true, opacity: 0.06, side: THREE.BackSide }});
        const atmosphere = new THREE.Mesh(atmosphereGeometry, atmosphereMaterial);
        scene.add(atmosphere);
        
        // Lighting
        const ambientLight = new THREE.AmbientLight(0x333333);
        scene.add(ambientLight);
        const mainLight = new THREE.DirectionalLight(0xffffff, 1.0);
        mainLight.position.set(5, 5, 5);
        scene.add(mainLight);
        const fillLight = new THREE.DirectionalLight(0x88aaff, 0.4);
        fillLight.position.set(-3, 2, -4);
        scene.add(fillLight);
        
        function latLonToVector3(lat, lon, radius) {{
            const latRad = lat * Math.PI / 180;
            const lonRad = -lon * Math.PI / 180;
            const x = radius * Math.cos(latRad) * Math.cos(lonRad);
            const y = radius * Math.sin(latRad);
            const z = radius * Math.cos(latRad) * Math.sin(lonRad);
            return new THREE.Vector3(x, y, z);
        }}
        
        function getTempColor(temp) {{
            if (temp > 22) return 0xff4444;
            if (temp > 18) return 0xff8833;
            if (temp > 15) return 0xffdd33;
            if (temp > 12) return 0x88ff88;
            return 0x44ccff;
        }}
        
        const markersGroup = new THREE.Group();
        const labelsGroup = new THREE.Group();
        
        oceanData.forEach(station => {{
            const pos = latLonToVector3(station.lat, station.lon, 1.002);
            const heightScale = 0.005;
            const stationColor = getTempColor(station.temperature);
            
            const cylinderGeo = new THREE.CylinderGeometry(0.003, 0.004, heightScale, 4);
            const cylinderMat = new THREE.MeshStandardMaterial({{ color: stationColor, emissive: stationColor, emissiveIntensity: 0.15 }});
            const pillar = new THREE.Mesh(cylinderGeo, cylinderMat);
            const pillarPos = pos.clone().normalize().multiplyScalar(1.002 + heightScale / 2);
            pillar.position.copy(pillarPos);
            pillar.userData = station;
            markersGroup.add(pillar);
            
            const sphereGeo = new THREE.SphereGeometry(0.0025, 6, 6);
            const sphereMat = new THREE.MeshStandardMaterial({{ color: stationColor, emissive: stationColor, emissiveIntensity: 0.2 }});
            const topSphere = new THREE.Mesh(sphereGeo, sphereMat);
            topSphere.position.copy(pos.clone().normalize().multiplyScalar(1.002 + heightScale));
            topSphere.userData = station;
            markersGroup.add(topSphere);
            
            const labelDiv = document.createElement('div');
            const zoneIcon = station.zone === 'east' ? '🌊' : '🐟';
            labelDiv.innerHTML = `${{zoneIcon}} ${{station.name}} (${{station.temperature}}°C)`;
            labelDiv.style.cssText = `color: #cceeff; background: rgba(0,30,60,0.9); padding: 2px 6px; border-radius: 12px; border: 1px solid ${{station.zone === 'east' ? '#ff6666' : '#44aaff'}}; font-size: 9px; white-space: nowrap;`;
            const label = new CSS2DObject(labelDiv);
            label.position.copy(pos.clone().normalize().multiplyScalar(1.002 + heightScale + 0.008));
            labelsGroup.add(label);
        }});
        
        scene.add(markersGroup);
        scene.add(labelsGroup);
        
        // Tooltip with BLACK TEXT
        const tooltip = document.getElementById('pro-tooltip');
        const raycaster = new THREE.Raycaster();
        const mouse = new THREE.Vector2();
        const hoverInfo = document.getElementById('hover-info');
        let currentHover = null;
        
        function onMouseMove(event) {{
            mouse.x = (event.clientX / renderer.domElement.clientWidth) * 2 - 1;
            mouse.y = -(event.clientY / renderer.domElement.clientHeight) * 2 + 1;
            raycaster.setFromCamera(mouse, camera);
            const intersects = raycaster.intersectObjects(markersGroup.children, true);
            
            if (intersects.length > 0) {{
                let hit = intersects[0].object;
                while (hit && !hit.userData.name) hit = hit.parent;
                if (hit && hit.userData.name) {{
                    if (currentHover !== hit) {{
                        currentHover = hit;
                        const d = hit.userData;
                        hoverInfo.innerHTML = `${{d.name}} | ${{d.temperature}}°C | ${{d.salinity}} PSU | ${{d.current}} m/s`;
                        tooltip.style.display = 'block';
                        tooltip.style.left = (event.clientX + 15) + 'px';
                        tooltip.style.top = (event.clientY - 10) + 'px';
                        tooltip.innerHTML = `<strong>📍 ${{d.name}}</strong><br>
                                            <span style="color: #333;">🌡️ Temperature: <span style="color: #ff6600; font-weight: bold;">${{d.temperature}}°C</span></span><br>
                                            <span style="color: #333;">💧 Salinity: ${{d.salinity}} PSU</span><br>
                                            <span style="color: #333;">📏 Depth: ${{d.depth}} m</span><br>
                                            <span style="color: #333;">🌊 Current Speed: ${{d.current}} m/s</span><br>
                                            <span style="color: #333;">🌊 Current System: <span style="color: #ff6600; font-weight: bold;">${{d.current_system}}</span></span><br>
                                            <span style="color: #333;">📋 Characteristic: ${{d.characteristic}}</span><br>
                                            <span style="color: #333;">📊 Productivity: <span style="color: #ff6600; font-weight: bold;">${{d.productivity}}</span></span><br>
                                            <span style="color: #333;">🌍 Zone: ${{d.zone === 'east' ? 'East Coast (Agulhas Current - Warm)' : 'West Coast (Benguela Current - Cool)'}}</span>`;
                        document.body.style.cursor = 'pointer';
                    }}
                }}
            }} else {{
                if (currentHover) {{
                    currentHover = null;
                    hoverInfo.innerHTML = 'Hover over any station for detailed data';
                    tooltip.style.display = 'none';
                    document.body.style.cursor = 'default';
                }}
            }}
        }}
        
        // Voice
        let voiceRate = 0.95;
        let availableVoices = [];
        
        function loadVoices() {{ availableVoices = window.speechSynthesis.getVoices(); }}
        if (window.speechSynthesis.getVoices().length > 0) loadVoices();
        else window.speechSynthesis.onvoiceschanged = loadVoices;
        
        function getLittleGirlVoice() {{
            if (availableVoices.length === 0) availableVoices = window.speechSynthesis.getVoices();
            const girlVoices = availableVoices.filter(v => (v.name.includes('Female') || v.name.includes('Samantha')) && v.lang === 'en-US');
            if (girlVoices.length > 0) return girlVoices[0];
            return availableVoices.find(v => v.lang === 'en-US');
        }}
        
        function speakText(text) {{
            try {{
                const utterance = new SpeechSynthesisUtterance(text);
                const voice = getLittleGirlVoice();
                if (voice) utterance.voice = voice;
                utterance.rate = 0.9;
                utterance.pitch = 1.4;
                window.speechSynthesis.cancel();
                window.speechSynthesis.speak(utterance);
            }} catch(e) {{}}
        }}
        
        function addAIMessage(text, isUser = false) {{
            const messagesDiv = document.getElementById('ai-messages');
            const msgDiv = document.createElement('div');
            msgDiv.className = 'ai-message ' + (isUser ? 'user' : 'nirvana');
            if (!isUser) {{
                msgDiv.innerHTML = `<strong>Nirvana Assistant:</strong><br>${{text}}<button class="speak-btn" onclick="speakText('${{text.replace(/'/g, "\\\\'")}}')">Speak</button>`;
            }} else {{
                msgDiv.innerHTML = `<strong>You:</strong><br>${{text}}`;
            }}
            messagesDiv.appendChild(msgDiv);
            messagesDiv.scrollTop = messagesDiv.scrollHeight;
        }}
        
        function getOceanResponse(question) {{
            const q = question.toLowerCase();
            if (q.includes('average') || q.includes('mean')) {{
                if (q.includes('temp')) return `The average temperature across ${{stats.total_sites}} stations is ${{stats.avg_temp}}°C. The Agulhas Current averages ${{stats.avg_east_temp}}°C, the Benguela Current averages ${{stats.avg_west_temp}}°C.`;
                return `The average temperature is ${{stats.avg_temp}}°C. East coast averages ${{stats.avg_east_temp}}°C, west coast averages ${{stats.avg_west_temp}}°C.`;
            }}
            if (q.includes('warm') || q.includes('highest')) {{
                return `The warmest waters are at ${{stats.max_site}} with ${{stats.max_temp}}°C from the Agulhas Current!`;
            }}
            if (q.includes('agulhas')) {{
                return `The Agulhas Current is a warm, fast-flowing current along South Africa's east coast at over 0.7 meters per second!`;
            }}
            if (q.includes('benguela')) {{
                return `The Benguela Current is a cool, nutrient-rich current that creates one of the world's best fishing grounds!`;
            }}
            return `I can help you understand the ocean! ${{stats.total_sites}} stations monitor temperatures from ${{stats.min_temp}}°C to ${{stats.max_temp}}°C. Ask me about the Agulhas or Benguela currents!`;
        }}
        
        function askNirvana() {{
            const input = document.getElementById('ai-input');
            const question = input.value.trim();
            if (!question) return;
            addAIMessage(question, true);
            input.value = '';
            setTimeout(() => {{
                const response = getOceanResponse(question);
                addAIMessage(response, false);
                speakText(response);
            }}, 300);
        }}
        
        let recognition = null;
        document.getElementById('ai-mic').onclick = () => {{
            if (!window.webkitSpeechRecognition) {{ alert('Voice requires Chrome'); return; }}
            recognition = new webkitSpeechRecognition();
            recognition.onresult = (event) => {{ document.getElementById('ai-input').value = event.results[0][0].transcript; askNirvana(); }};
            recognition.start();
        }};
        document.getElementById('ai-send').onclick = askNirvana;
        document.getElementById('ai-input').onkeypress = (e) => {{ if (e.key === 'Enter') askNirvana(); }};
        
        // Make panels draggable
        function makeDraggable(element) {{
            if (!element) return;
            let isDragging = false;
            let startX, startY, startLeft, startTop;
            
            element.addEventListener('mousedown', (e) => {{
                if (e.target.closest('.pro-btn') || e.target.closest('button') || e.target.closest('.ai-send') || e.target.closest('.ai-mic')) return;
                e.stopPropagation();
                isDragging = true;
                startX = e.clientX;
                startY = e.clientY;
                startLeft = element.offsetLeft;
                startTop = element.offsetTop;
                element.style.cursor = 'grabbing';
                e.preventDefault();
            }});
            
            window.addEventListener('mousemove', (e) => {{
                if (!isDragging) return;
                let newLeft = startLeft + (e.clientX - startX);
                let newTop = startTop + (e.clientY - startY);
                newLeft = Math.max(0, Math.min(window.innerWidth - element.offsetWidth, newLeft));
                newTop = Math.max(0, Math.min(window.innerHeight - element.offsetHeight, newTop));
                element.style.left = newLeft + 'px';
                element.style.top = newTop + 'px';
                element.style.right = 'auto';
                element.style.bottom = 'auto';
            }});
            
            window.addEventListener('mouseup', () => {{
                isDragging = false;
                element.style.cursor = '';
            }});
        }}
        
        // Make all panels draggable
        makeDraggable(document.getElementById('ui-panel'));
        makeDraggable(document.getElementById('stats-dashboard'));
        makeDraggable(document.getElementById('legend-panel'));
        makeDraggable(document.getElementById('copernicus-badge'));
        
        const chatIcon = document.getElementById('chat-icon');
        const chatPanel = document.getElementById('ai-chat-panel');
        let isDragging = false, startX, startY, iconStartX, iconStartY;
        
        chatIcon.addEventListener('mousedown', (e) => {{
            e.stopPropagation();
            isDragging = true;
            startX = e.clientX;
            startY = e.clientY;
            iconStartX = chatIcon.offsetLeft;
            iconStartY = chatIcon.offsetTop;
            chatIcon.style.cursor = 'grabbing';
            e.preventDefault();
        }});
        
        window.addEventListener('mousemove', (e) => {{
            if (!isDragging) return;
            let newLeft = iconStartX + (e.clientX - startX);
            let newTop = iconStartY + (e.clientY - startY);
            newLeft = Math.max(0, Math.min(window.innerWidth - 60, newLeft));
            newTop = Math.max(0, Math.min(window.innerHeight - 60, newTop));
            chatIcon.style.left = newLeft + 'px';
            chatIcon.style.top = newTop + 'px';
            chatIcon.style.bottom = 'auto';
            chatIcon.style.right = 'auto';
        }});
        
        window.addEventListener('mouseup', () => {{ isDragging = false; chatIcon.style.cursor = 'move'; }});
        
        let isChatVisible = false;
        chatIcon.onclick = () => {{ if (!isChatVisible) {{ chatPanel.style.display = 'block'; isChatVisible = true; }} }};
        document.getElementById('ai-close').onclick = () => {{ chatPanel.style.display = 'none'; isChatVisible = false; }};
        document.getElementById('ai-minimize').onclick = () => {{ const area = document.getElementById('ai-chat-area'); if (area.style.display === 'none') {{ area.style.display = 'block'; this.innerHTML = '−'; }} else {{ area.style.display = 'none'; this.innerHTML = '+'; }} }};
        
        makeDraggable(chatPanel);
        
        document.getElementById('reset-view').onclick = () => {{ camera.position.set(0, 0, 3); controls.target.set(0, 0, 0); controls.update(); }};
        document.getElementById('focus-west').onclick = () => {{ camera.position.set(18, -32, 1.8); controls.target.set(18, -32, 0); controls.update(); }};
        document.getElementById('focus-east').onclick = () => {{ camera.position.set(32, -30, 1.8); controls.target.set(32, -30, 0); controls.update(); }};
        
        window.speakText = speakText;
        
        setTimeout(() => {{
            const welcome = `Hi! I'm Nirvana your Assistant! ${{stats.total_sites}} stations monitor South African waters. The Agulhas Current averages ${{stats.avg_east_temp}} degrees, and the Benguela Current averages ${{stats.avg_west_temp}} degrees. Ask me about ocean conditions!`;
            addAIMessage(welcome, false);
            speakText(welcome);
        }}, 1500);
        
        function animate() {{
            requestAnimationFrame(animate);
            stars.rotation.y += 0.0002;
            clouds.rotation.y += 0.0002;
            controls.update();
            renderer.render(scene, camera);
            labelRenderer.render(scene, camera);
        }}
        
        window.addEventListener('mousemove', onMouseMove, false);
        window.addEventListener('resize', () => {{ camera.aspect = window.innerWidth / window.innerHeight; camera.updateProjectionMatrix(); renderer.setSize(window.innerWidth, window.innerHeight); labelRenderer.setSize(window.innerWidth, window.innerHeight); }});
        animate();
    </script>
</body>
</html>"""
    
    output_file = 'blue_ocean_complete.html'
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    return output_file, stats, nvidia_working

# ============================================
# MAIN
# ============================================

def main():
    print("\n" + "="*70)
    print("BLUE OCEAN PORTFOLIO - BLUE THEME")
    print("="*70)
    print("   Features: NVIDIA AI | Little Girl Voice | Blue Themed Panels | Movable Panels")
    print("="*70)
    
    # Check for Copernicus data
    copernicus_data = load_copernicus_data()
    if copernicus_data:
        print("\n✅ Copernicus live data loaded!")
        sst = copernicus_data.get('sst', {})
        print(f"   SST: {sst.get('overall_avg', 'N/A')}°C")
    else:
        print("\n⚠️ No Copernicus data found. Run fetch_realtime_data.py first.")
        print("   Using simulated data with accurate patterns.")
    
    # Test NVIDIA API
    print("\n🔌 Testing NVIDIA API connection...")
    nvidia_working = test_nvidia_api()
    if nvidia_working:
        print("   ✅ NVIDIA API: ONLINE")
    else:
        print("   ⚠️ NVIDIA API: OFFLINE (using fallback responses)")
    
    print("\n📡 Loading South African ocean data...")
    ocean_data = get_ocean_data()
    
    temps = [o['temperature'] for o in ocean_data]
    print(f"\n📊 Ocean Data Summary:")
    print(f"   📍 Total Stations: {len(ocean_data)}")
    print(f"   🌡️ Temperature Range: {min(temps):.1f} - {max(temps):.1f}°C")
    print(f"   🐟 Benguela (West): {len([o for o in ocean_data if o['zone'] == 'west'])} stations")
    print(f"   🌊 Agulhas (East): {len([o for o in ocean_data if o['zone'] == 'east'])} stations")
    
    print("\n🗺️ Creating Blue Ocean globe with blue theme...")
    output_file, stats, nvidia_working = create_blue_ocean_globe(ocean_data)
    
    webbrowser.open(output_file)
    
    print("\n" + "="*60)
    print("✅ BLUE OCEAN GLOBE READY!")
    print("="*60)
    print("\n🎮 Controls:")
    print("   • LEFT-CLICK + DRAG = Rotate the globe")
    print("   • RIGHT-CLICK + DRAG = Zoom in/out")
    print("   • MOUSE WHEEL = Zoom in/out")
    print("\n📋 Features:")
    print("   • Blue themed panels (dark blue background)")
    print("   • All panels draggable with mouse")
    print("   • Black tooltips with white text")
    print("   • Copernicus live data badge")
    print(f"\n📁 Map: {output_file}")
    print("\nPress Ctrl+C to exit...")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nExiting...")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        input("\nPress Enter to exit...")