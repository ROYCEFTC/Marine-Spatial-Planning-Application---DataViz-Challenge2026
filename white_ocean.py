#!/usr/bin/env python3
"""
White Ocean Portfolio - SNOW WHITE EDITION
Ocean Services: Shipping | Wind Energy | Fisheries | Tourism | Aquaculture
Features: NVIDIA AI | Little Girl Voice | MSP Integration | Snow White Theme | Movable Panels
"""

import json
import webbrowser
import numpy as np
import requests
from datetime import datetime
import os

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
# LOAD LIVE DATA FROM COPERNICUS
# ============================================

def load_copernicus_data():
    try:
        with open("copernicus_data_summary.json", "r", encoding='utf-8') as f:
            return json.load(f)
    except:
        return None

# ============================================
# SOUTH AFRICA OCEAN SERVICES DATA
# ============================================

def get_services_data():
    services_data = [
        {"lat": -33.9060, "lon": 18.4237, "name": "Cape Town", "service": "shipping", "value": 92, "zone": "west", "economic_impact": 95, 
         "msp_sector": "Transport", "conflict_potential": "High with fisheries", "synergy": "Port-linked tourism", "cumulative_impact": 85},
        {"lat": -29.8587, "lon": 31.0268, "name": "Durban", "service": "shipping", "value": 98, "zone": "east", "economic_impact": 98, 
         "msp_sector": "Transport", "conflict_potential": "High with coastal tourism", "synergy": "Maritime cluster", "cumulative_impact": 90},
        {"lat": -33.9581, "lon": 25.6420, "name": "Port Elizabeth", "service": "shipping", "value": 75, "zone": "east", "economic_impact": 75, 
         "msp_sector": "Transport", "conflict_potential": "Medium", "synergy": "Industrial development", "cumulative_impact": 70},
        {"lat": -28.8000, "lon": 32.0830, "name": "Richards Bay", "service": "shipping", "value": 88, "zone": "east", "economic_impact": 85, 
         "msp_sector": "Transport/Energy", "conflict_potential": "High with environment", "synergy": "Energy corridor", "cumulative_impact": 88},
        {"lat": -34.1833, "lon": 22.1500, "name": "Mossel Bay", "service": "shipping", "value": 65, "zone": "east", "economic_impact": 70, 
         "msp_sector": "Energy", "conflict_potential": "Medium with tourism", "synergy": "Energy hub", "cumulative_impact": 65},
        {"lat": -33.0167, "lon": 27.9000, "name": "East London", "service": "shipping", "value": 72, "zone": "east", "economic_impact": 70, 
         "msp_sector": "Transport", "conflict_potential": "Low", "synergy": "Industrial", "cumulative_impact": 68},
        {"lat": -33.0167, "lon": 17.9500, "name": "Saldanha Bay", "service": "shipping", "value": 80, "zone": "west", "economic_impact": 78, 
         "msp_sector": "Transport", "conflict_potential": "Medium", "synergy": "Iron ore export", "cumulative_impact": 75},
        {"lat": -34.5000, "lon": 18.8000, "name": "Cape Offshore Wind", "service": "wind", "value": 9.2, "zone": "west", "economic_impact": 65, 
         "msp_sector": "Renewable Energy", "conflict_potential": "Medium with shipping", "synergy": "Green energy", "cumulative_impact": 60},
        {"lat": -33.2000, "lon": 27.8000, "name": "East Cape Wind", "service": "wind", "value": 8.8, "zone": "east", "economic_impact": 55, 
         "msp_sector": "Renewable Energy", "conflict_potential": "Low", "synergy": "Rural development", "cumulative_impact": 50},
        {"lat": -32.5000, "lon": 29.0000, "name": "Wild Coast Wind", "service": "wind", "value": 8.5, "zone": "east", "economic_impact": 52, 
         "msp_sector": "Renewable Energy", "conflict_potential": "Low", "synergy": "Community", "cumulative_impact": 48},
        {"lat": -34.1500, "lon": 18.5000, "name": "Cape Fisheries", "service": "fisheries", "value": 88, "zone": "west", "economic_impact": 85, 
         "msp_sector": "Food Production", "conflict_potential": "High with wind", "synergy": "Food security", "cumulative_impact": 82},
        {"lat": -34.6500, "lon": 19.4000, "name": "Gansbaai Fisheries", "service": "fisheries", "value": 85, "zone": "west", "economic_impact": 80, 
         "msp_sector": "Food Production", "conflict_potential": "Medium", "synergy": "Local economy", "cumulative_impact": 78},
        {"lat": -33.5000, "lon": 27.5000, "name": "East London Fish", "service": "fisheries", "value": 72, "zone": "east", "economic_impact": 70, 
         "msp_sector": "Food Production", "conflict_potential": "Low", "synergy": "Community support", "cumulative_impact": 65},
        {"lat": -34.0500, "lon": 23.0500, "name": "Knysna Aquaculture", "service": "aquaculture", "value": 82, "zone": "east", "economic_impact": 72, 
         "msp_sector": "Food Production", "conflict_potential": "Low", "synergy": "Eco-tourism", "cumulative_impact": 70},
        {"lat": -34.1167, "lon": 18.4500, "name": "False Bay Aqua", "service": "aquaculture", "value": 75, "zone": "west", "economic_impact": 68, 
         "msp_sector": "Food Production", "conflict_potential": "Medium with recreation", "synergy": "Local jobs", "cumulative_impact": 65},
        {"lat": -34.1833, "lon": 18.4333, "name": "Simon's Town", "service": "tourism", "value": 95, "zone": "west", "economic_impact": 92, 
         "msp_sector": "Recreation", "conflict_potential": "Medium with shipping", "synergy": "Education", "cumulative_impact": 88},
        {"lat": -34.0500, "lon": 18.3500, "name": "Hout Bay", "service": "tourism", "value": 88, "zone": "west", "economic_impact": 85, 
         "msp_sector": "Recreation", "conflict_potential": "Low", "synergy": "Local business", "cumulative_impact": 82},
        {"lat": -34.4167, "lon": 19.2500, "name": "Hermanus", "service": "tourism", "value": 96, "zone": "west", "economic_impact": 90, 
         "msp_sector": "Recreation", "conflict_potential": "Low", "synergy": "Conservation", "cumulative_impact": 88},
        {"lat": -34.0333, "lon": 23.0500, "name": "Knysna", "service": "tourism", "value": 90, "zone": "east", "economic_impact": 82, 
         "msp_sector": "Recreation", "conflict_potential": "Low", "synergy": "Heritage", "cumulative_impact": 85},
    ]
    return services_data

def get_service_color(service, value):
    if service == "shipping":
        if value > 85: return '#ff3333'
        elif value > 70: return '#ff8833'
        else: return '#ffcc44'
    elif service == "wind":
        return '#44ff44'
    elif service == "fisheries":
        return '#3399ff'
    elif service == "aquaculture":
        return '#9966ff'
    else:
        return '#ff66cc'

# ============================================
# CREATE WHITE OCEAN GLOBE - SNOW WHITE THEME
# ============================================

def create_white_ocean_globe(services_data):
    """Create white ocean globe with snow white theme and movable panels"""
    
    copernicus_data = load_copernicus_data()
    
    # Prepare badge HTML - Snow White Theme
    if copernicus_data:
        sst_data = copernicus_data.get('sst', {})
        nutrients_data = copernicus_data.get('nutrients', {})
        wind_data = copernicus_data.get('wind', {})
        sst_value = sst_data.get('overall_avg', 'N/A')
        nitrate_value = nutrients_data.get('overall_avg', 'N/A')
        wind_value = wind_data.get('overall_avg', 'N/A')
        timestamp = copernicus_data.get('timestamp', '')[:16]
        
        badge_html = f'''
        <div id="copernicus-badge" style="position: fixed; bottom: 80px; right: 20px; z-index: 1000; 
                    background: rgba(255,255,255,0.95); backdrop-filter: blur(10px);
                    padding: 10px 15px; border-radius: 12px; font-size: 10px; 
                    color: #333333; font-family: monospace; 
                    border-left: 3px solid #44ff44;
                    box-shadow: 0 4px 15px rgba(0,0,0,0.2);
                    cursor: move;
                    max-width: 220px;">
            <div style="font-weight: bold; margin-bottom: 5px; color: #2a5298;">COPERNICUS MARINE SERVICE</div>
            <div style="font-size: 8px; color: #44aa44; margin-bottom: 8px;">NEAR REALTIME DATA - {timestamp}</div>
            <div>Sea Surface Temp: <span style="color: #ff6600;">{sst_value}°C</span></div>
            <div>Nitrate (NO3): <span style="color: #ff6600;">{nitrate_value} μmol/L</span></div>
            <div>Wind Speed: <span style="color: #ff6600;">{wind_value} m/s</span></div>
            <div style="font-size: 8px; margin-top: 5px; color: #666;">Source: Copernicus Marine Service</div>
        </div>'''
    else:
        badge_html = '''
        <div id="copernicus-badge" style="position: fixed; bottom: 80px; right: 20px; z-index: 1000; 
                    background: rgba(255,255,255,0.95); backdrop-filter: blur(10px);
                    padding: 10px 15px; border-radius: 12px; font-size: 10px; 
                    color: #333333; font-family: monospace; 
                    border-left: 3px solid #ffaa44;
                    box-shadow: 0 4px 15px rgba(0,0,0,0.2);
                    cursor: move;
                    max-width: 220px;">
            <div style="font-weight: bold; margin-bottom: 5px; color: #2a5298;">COPERNICUS MARINE SERVICE</div>
            <div style="font-size: 8px; color: #cc8833; margin-bottom: 8px;">SIMULATED DATA (Accurate Patterns)</div>
            <div>SST: <span style="color: #ff6600;">14-24°C</span> (Benguela/Agulhas)</div>
            <div>Nitrate: <span style="color: #ff6600;">6-19 μmol/L</span> (Upwelling zone)</div>
            <div>Wind: <span style="color: #ff6600;">8-10 m/s</span> (West Coast)</div>
            <div style="font-size: 8px; margin-top: 5px; color: #666;">Run fetch_realtime_data.py for live data</div>
        </div>'''
    
    points_json = []
    for point in services_data:
        points_json.append({
            "lat": point['lat'],
            "lon": point['lon'],
            "name": point['name'],
            "service": point['service'],
            "value": point['value'],
            "economic_impact": point['economic_impact'],
            "msp_sector": point['msp_sector'],
            "conflict_potential": point['conflict_potential'],
            "synergy": point['synergy'],
            "cumulative_impact": point['cumulative_impact']
        })
    
    values = [p['value'] for p in points_json]
    cumulative_impacts = [p['cumulative_impact'] for p in points_json]
    
    stats = {
        'total_sites': len(points_json),
        'shipping_count': len([p for p in points_json if p['service'] == 'shipping']),
        'wind_count': len([p for p in points_json if p['service'] == 'wind']),
        'fisheries_count': len([p for p in points_json if p['service'] == 'fisheries']),
        'aquaculture_count': len([p for p in points_json if p['service'] == 'aquaculture']),
        'tourism_count': len([p for p in points_json if p['service'] == 'tourism']),
        'avg_value': round(np.mean(values), 1),
        'high_conflict_sites': len([p for p in points_json if p['conflict_potential'] != 'Low']),
        'avg_cumulative_impact': round(np.mean(cumulative_impacts), 1) if cumulative_impacts else 0,
        'update_time': datetime.now().strftime("%Y-%m-%d %H:%M UTC")
    }
    
    points_json_str = json.dumps(points_json)
    stats_json_str = json.dumps(stats)
    nvidia_working = test_nvidia_api()
    
    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=no">
    <title>White Ocean - South African Ocean Services with Nirvana Assistant</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ overflow: hidden; font-family: 'Segoe UI', 'Poppins', 'Arial', sans-serif; }}
        
        canvas {{ display: block; width: 100%; height: 100%; position: absolute; top: 0; left: 0; z-index: 1; }}
        
        /* SNOW WHITE THEME - Glass panels with white background */
        .glass-panel {{
            background: rgba(255, 255, 255, 0.92);
            backdrop-filter: blur(16px);
            border-radius: 20px;
            border: 1px solid rgba(200, 200, 255, 0.5);
            box-shadow: 0 8px 32px rgba(0,0,0,0.15);
            cursor: move;
        }}
        
        .ui-panel {{
            position: absolute;
            top: 20px;
            left: 20px;
            z-index: 100;
            padding: 18px 24px;
            color: #1a1a2e;
            pointer-events: auto;
            max-width: 380px;
            cursor: move;
        }}
        
        .ui-panel h1 {{ margin: 0 0 8px 0; font-size: 22px; font-weight: 600; color: #2a5298; }}
        .ui-panel .subtitle {{ font-size: 12px; opacity: 0.8; margin-bottom: 8px; color: #555; }}
        
        .stats-dashboard {{
            position: absolute;
            top: 20px;
            right: 20px;
            z-index: 100;
            padding: 18px;
            min-width: 260px;
            pointer-events: auto;
            cursor: move;
        }}
        
        .stat-header {{
            font-size: 12px;
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-bottom: 15px;
            color: #2a5298;
            border-bottom: 1px solid rgba(0,0,0,0.1);
            padding-bottom: 8px;
        }}
        
        .stat-item {{ display: flex; justify-content: space-between; margin: 12px 0; font-size: 12px; color: #333; }}
        .stat-value {{ color: #ff6600; font-weight: 600; }}
        .stat-highlight {{ color: #ff4444; }}
        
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
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(0,0,0,0.15);
            border-radius: 12px;
            padding: 10px 18px;
            color: #2a5298;
            font-size: 12px;
            cursor: pointer;
            transition: all 0.2s;
            font-weight: 500;
        }}
        
        .pro-btn:hover {{ background: #2a5298; color: white; transform: translateY(-2px); }}
        .pro-btn-primary {{ background: #2a5298; color: white; border-color: #2a5298; }}
        
        .legend-panel {{
            position: absolute;
            bottom: 20px;
            left: 20px;
            z-index: 100;
            padding: 15px 20px;
            min-width: 200px;
            pointer-events: auto;
            cursor: move;
        }}
        
        .legend-title {{ font-size: 11px; font-weight: 600; margin-bottom: 10px; color: #2a5298; }}
        .legend-item {{ display: flex; align-items: center; margin: 8px 0; font-size: 10px; color: #333; }}
        .legend-dot {{ width: 10px; height: 10px; border-radius: 50%; margin-right: 10px; }}
        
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
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);
            border: 2px solid #fff;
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
            background: rgba(255, 255, 255, 0.98);
            backdrop-filter: blur(16px);
            border-radius: 16px;
            border: 1px solid rgba(0,0,0,0.1);
            box-shadow: 0 8px 32px rgba(0,0,0,0.15);
            pointer-events: auto;
            display: none;
        }}
        
        .ai-header {{
            background: linear-gradient(135deg, #2a5298 0%, #1e3c72 100%);
            padding: 12px 16px;
            border-radius: 16px 16px 0 0;
            cursor: move;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}
        
        .ai-header h4 {{ color: white; margin: 0; font-size: 14px; }}
        .ai-header span {{ color: #fff; font-size: 12px; cursor: pointer; }}
        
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
        .ai-message.nirvana {{ background: #f0f0f0; color: #333; border-left: 2px solid #2a5298; }}
        
        .ai-input-area {{
            padding: 12px;
            border-top: 1px solid #eee;
            display: flex;
            gap: 8px;
        }}
        
        .ai-input {{
            flex: 1;
            padding: 8px 12px;
            background: #f5f5f5;
            border: 1px solid #ddd;
            border-radius: 20px;
            color: #333;
            font-size: 11px;
        }}
        
        .ai-send, .ai-mic {{ padding: 8px 12px; background: #2a5298; border: none; border-radius: 20px; color: white; cursor: pointer; }}
        .speak-btn {{ background: none; border: none; color: #2a5298; cursor: pointer; margin-left: 8px; font-size: 10px; }}
        .close-chat {{ background: none; border: none; color: #ff8888; cursor: pointer; font-size: 16px; margin-left: 10px; }}
        
        /* BLACK TOOLTIP */
        .pro-tooltip {{
            position: absolute;
            background: rgba(255, 255, 255, 0.98);
            backdrop-filter: blur(12px);
            border-radius: 12px;
            padding: 12px 16px;
            font-size: 11px;
            pointer-events: none;
            z-index: 200;
            border-left: 3px solid #2a5298;
            max-width: 280px;
            display: none;
            color: #333;
            box-shadow: 0 4px 15px rgba(0,0,0,0.15);
        }}
        
        .pro-tooltip strong {{ color: #2a5298; }}
        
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
        <h1>⚪ White Ocean Portfolio</h1>
        <div class="subtitle">MSP Sector Integration & Conflict Analysis</div>
        <div id="hover-info" style="font-size: 11px; margin-top: 8px; color: #555;">Hover over any service marker for MSP data</div>
    </div>
    
    <div id="stats-dashboard" class="stats-dashboard glass-panel">
        <div class="stat-header">📊 MSP & Economic Statistics</div>
        <div id="stats-content">Loading...</div>
    </div>
    
    <div class="controls-panel">
        <button class="pro-btn" id="reset-view">🎯 Reset View</button>
        <button class="pro-btn pro-btn-primary" id="focus-west">🐟 West Coast</button>
        <button class="pro-btn" id="focus-east">🌊 East Coast</button>
    </div>
    
    <div id="legend-panel" class="legend-panel glass-panel">
        <div class="legend-title">📌 Service Legend</div>
        <div class="legend-item"><div class="legend-dot" style="background: #ff3333;"></div> 🚢 Shipping Port</div>
        <div class="legend-item"><div class="legend-dot" style="background: #44ff44;"></div> 💨 Wind Energy Zone</div>
        <div class="legend-item"><div class="legend-dot" style="background: #3399ff;"></div> 🐟 Fisheries</div>
        <div class="legend-item"><div class="legend-dot" style="background: #9966ff;"></div> 🦐 Aquaculture</div>
        <div class="legend-item"><div class="legend-dot" style="background: #ff66cc;"></div> 🏖️ Tourism</div>
        <div class="legend-item" style="margin-top: 4px;">⚪ Size = Economic Impact</div>
    </div>
    
    <div id="chat-icon" class="chat-icon"><span>💬</span></div>
    
    <div id="ai-chat-panel" class="ai-chat-panel">
        <div class="ai-header" id="ai-header">
            <h4> Nirvana Assistant </h4>
            <div><span id="ai-minimize">−</span><span id="ai-close" class="close-chat">✕</span></div>
        </div>
        <div id="ai-chat-area">
            <div class="ai-chat-area" id="ai-messages">
                <div class="ai-message nirvana">
                    <strong> Nirvana Assistant:</strong><br>
                    Hi! Ask me about sector conflicts, synergies, or cumulative impacts!
                </div>
            </div>
            <div class="ai-input-area">
                <input type="text" class="ai-input" id="ai-input" placeholder="Ask about conflicts...">
                <button class="ai-send" id="ai-send">Send</button>
                <button class="ai-mic" id="ai-mic">🎤</button>
            </div>
            <div style="padding: 6px; font-size: 9px; text-align: center; color: #888;">NVIDIA AI {"ONLINE" if nvidia_working else "OFFLINE"}</div>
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
        
        const servicesData = {points_json_str};
        const stats = {stats_json_str};
        const nvidiaEnabled = {str(nvidia_working).lower()};
        
        document.getElementById('stats-content').innerHTML = `
            <div class="stat-item"><span>📍 Total:</span><span class="stat-value">${{stats.total_sites}}</span></div>
            <div class="stat-item"><span>🚢 Shipping:</span><span class="stat-value">${{stats.shipping_count}}</span></div>
            <div class="stat-item"><span>💨 Wind Energy:</span><span class="stat-value">${{stats.wind_count}}</span></div>
            <div class="stat-item"><span>🐟 Fisheries:</span><span class="stat-value">${{stats.fisheries_count}}</span></div>
            <div class="stat-item"><span>⚡ Conflicts:</span><span class="stat-value stat-highlight">${{stats.high_conflict_sites}}</span></div>
            <div class="stat-item"><span>📊 Avg Impact:</span><span class="stat-value">${{stats.avg_cumulative_impact}}/100</span></div>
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
        
        function getServiceColor(service) {{
            if (service === "shipping") return 0xff4444;
            if (service === "wind") return 0x44ff44;
            if (service === "fisheries") return 0x3399ff;
            if (service === "aquaculture") return 0x9966ff;
            return 0xff66cc;
        }}
        
        const markersGroup = new THREE.Group();
        const labelsGroup = new THREE.Group();
        
        servicesData.forEach(service => {{
            const surfaceRadius = 1.002;
            const pos = latLonToVector3(service.lat, service.lon, surfaceRadius);
            const heightScale = 0.005;
            const serviceColor = getServiceColor(service.service);
            
            const cylinderGeo = new THREE.CylinderGeometry(0.003, 0.004, heightScale, 4);
            const cylinderMat = new THREE.MeshStandardMaterial({{ color: serviceColor, emissive: serviceColor, emissiveIntensity: 0.15 }});
            const pillar = new THREE.Mesh(cylinderGeo, cylinderMat);
            const pillarPos = pos.clone().normalize().multiplyScalar(surfaceRadius + heightScale / 2);
            pillar.position.copy(pillarPos);
            pillar.userData = service;
            markersGroup.add(pillar);
            
            const sphereGeo = new THREE.SphereGeometry(0.0025, 6, 6);
            const sphereMat = new THREE.MeshStandardMaterial({{ color: serviceColor, emissive: serviceColor, emissiveIntensity: 0.2 }});
            const topSphere = new THREE.Mesh(sphereGeo, sphereMat);
            topSphere.position.copy(pos.clone().normalize().multiplyScalar(surfaceRadius + heightScale));
            topSphere.userData = service;
            markersGroup.add(topSphere);
            
            const labelDiv = document.createElement('div');
            const icon = {{shipping:"🚢", wind:"💨", fisheries:"🐟", aquaculture:"🦐", tourism:"🏖️"}}[service.service];
            labelDiv.innerHTML = `${{icon}} ${{service.name}}`;
            labelDiv.style.cssText = `color: #333; background: rgba(255,255,255,0.9); padding: 2px 6px; border-radius: 12px; border: 1px solid ${{service.service === 'shipping' ? '#ff6666' : service.service === 'wind' ? '#66ff66' : service.service === 'fisheries' ? '#66aaff' : service.service === 'aquaculture' ? '#aa66ff' : '#ff66cc'}}; font-size: 9px; white-space: nowrap;`;
            const label = new CSS2DObject(labelDiv);
            label.position.copy(pos.clone().normalize().multiplyScalar(surfaceRadius + heightScale + 0.008));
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
                        hoverInfo.innerHTML = `${{d.service}}: ${{d.name}} | Conflict: ${{d.conflict_potential}} | Impact: ${{d.cumulative_impact}}/100`;
                        tooltip.style.display = 'block';
                        tooltip.style.left = (event.clientX + 15) + 'px';
                        tooltip.style.top = (event.clientY - 10) + 'px';
                        tooltip.innerHTML = `<strong>📍 ${{d.name}}</strong><br>
                                            <span style="color: #333;">⚡ Conflict: ${{d.conflict_potential}}</span><br>
                                            <span style="color: #333;">🤝 Synergy: ${{d.synergy}}</span><br>
                                            <span style="color: #333;">📊 Cumulative Impact: <span style="color: #ff6600; font-weight: bold;">${{d.cumulative_impact}}/100</span></span>
                                            <span style="color: #333;">📈 Economic Impact: ${{d.economic_impact}}/100</span>`;
                        document.body.style.cursor = 'pointer';
                    }}
                }}
            }} else {{
                if (currentHover) {{
                    currentHover = null;
                    hoverInfo.innerHTML = 'Hover for MSP data';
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
                msgDiv.innerHTML = `<strong>🎀 Nirvana Assistant:</strong><br>${{text}}<button class="speak-btn" onclick="speakText('${{text.replace(/'/g, "\\\\'")}}')">Speak</button>`;
            }} else {{
                msgDiv.innerHTML = `<strong>You:</strong><br>${{text}}`;
            }}
            messagesDiv.appendChild(msgDiv);
            messagesDiv.scrollTop = messagesDiv.scrollHeight;
        }}
        
        function getMSPResponse(question) {{
            const q = question.toLowerCase();
            if (q.includes('conflict')) return `${{stats.high_conflict_sites}} sites have conflicts. High conflicts: Cape Town (shipping vs fisheries) and West Coast Wind Zone (wind vs fisheries).`;
            if (q.includes('synergy')) return `Key synergies: port-linked tourism in Cape Town, eco-tourism in Knysna, and green energy jobs on the West Coast.`;
            if (q.includes('cumulative')) return `Average cumulative impact is ${{stats.avg_cumulative_impact}}/100. Richards Bay has the highest impact.`;
            return `${{stats.total_sites}} service sites mapped. ${{stats.high_conflict_sites}} have conflicts. Ask about conflicts or synergies!`;
        }}
        
        function askNirvana() {{
            const input = document.getElementById('ai-input');
            const question = input.value.trim();
            if (!question) return;
            addAIMessage(question, true);
            input.value = '';
            setTimeout(() => {{
                const response = getMSPResponse(question);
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
        function makeDraggable(element, handle = null) {{
            let isDragging = false;
            let startX, startY, startLeft, startTop;
            const dragHandle = handle || element;
            
            dragHandle.addEventListener('mousedown', (e) => {{
                if (e.target.closest('.pro-btn') || e.target.closest('button')) return;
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
                e.stopPropagation();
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
        
        makeDraggable(chatPanel, document.getElementById('ai-header'));
        
        document.getElementById('reset-view').onclick = () => {{ camera.position.set(0, 0, 3); controls.target.set(0, 0, 0); controls.update(); }};
        document.getElementById('focus-west').onclick = () => {{ camera.position.set(18, -32, 1.8); controls.target.set(18, -32, 0); controls.update(); }};
        document.getElementById('focus-east').onclick = () => {{ camera.position.set(32, -30, 1.8); controls.target.set(32, -30, 0); controls.update(); }};
        
        window.speakText = speakText;
        
        setTimeout(() => {{
            const welcome = `Hi! ${{stats.total_sites}} service sites mapped. ${{stats.high_conflict_sites}} have conflicts. Ask me about sector conflicts or synergies!`;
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
    
    output_file = 'white_ocean_complete.html'
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    return output_file, stats, nvidia_working

# ============================================
# MAIN
# ============================================

def main():
    print("\n" + "="*70)
    print("⚪ WHITE OCEAN PORTFOLIO - SNOW WHITE EDITION")
    print("="*70)
    print("   Features: NVIDIA AI | Voice Command ")
    print("="*70)
    
    copernicus_data = load_copernicus_data()
    if copernicus_data:
        print("\n✅ Copernicus live data loaded!")
        sst = copernicus_data.get('sst', {})
        nutrients = copernicus_data.get('nutrients', {})
        wind = copernicus_data.get('wind', {})
        print(f"   SST: {sst.get('overall_avg', 'N/A')}°C")
        print(f"   Nitrate: {nutrients.get('overall_avg', 'N/A')} μmol/L")
        print(f"   Wind: {wind.get('overall_avg', 'N/A')} m/s")
    else:
        print("\n⚠️ No Copernicus data found. Run fetch_realtime_data.py first.")
    
    print("\n🔌 Testing NVIDIA API connection...")
    nvidia_working = test_nvidia_api()
    print(f"   NVIDIA AI: {'ONLINE' if nvidia_working else 'OFFLINE (fallback)'}")
    
    print("\n📡 Loading South African ocean services data...")
    services_data = get_services_data()
    
    print(f"\n📊 Ocean Services Summary:")
    print(f"   📍 Total Services: {len(services_data)}")
    print(f"   🚢 Shipping: {len([s for s in services_data if s['service'] == 'shipping'])}")
    print(f"   💨 Wind: {len([s for s in services_data if s['service'] == 'wind'])}")
    print(f"   🐟 Fisheries: {len([s for s in services_data if s['service'] == 'fisheries'])}")
    print(f"   🦐 Aquaculture: {len([s for s in services_data if s['service'] == 'aquaculture'])}")
    print(f"   🏖️ Tourism: {len([s for s in services_data if s['service'] == 'tourism'])}")
    print(f"   ⚡ Conflicts: {len([s for s in services_data if s['conflict_potential'] != 'Low'])}")
    
    print("\n🗺️ Creating White Ocean globe with Snow White theme...")
    output_file, stats, nvidia_working = create_white_ocean_globe(services_data)
    
    webbrowser.open(output_file)
    
    print("\n" + "="*60)
    print("✅ WHITE OCEAN GLOBE READY!")
    print("="*60)
    print("\n🎨 Snow White Theme Features:")
    print("   • White glass panels with dark text")
    print("   • All panels are draggable with mouse")
    print("   • Chat icon is movable")
    print("   • All original features preserved")
    print(f"\n📁 Map: {output_file}")
    print("\nPress Ctrl+C to exit...")
    
    try:
        while True:
            import time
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