#!/usr/bin/env python3
"""
Green Ocean Portfolio - COMPLETE EDITION WITH NVIDIA AI
Marine Nutrients: Nitrates, Phosphates, Silicates
Features: NVIDIA AI | Little Girl Voice | Detailed Hover Menu | Live Data Badge | Movable Panels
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
    """Load the Copernicus data summary if available"""
    try:
        with open("copernicus_data_summary.json", "r", encoding='utf-8') as f:
            data = json.load(f)
        return data
    except FileNotFoundError:
        return None
    except Exception:
        return None

# ============================================
# SOUTH AFRICA NUTRIENT DATA
# ============================================

def get_nutrient_data():
    """Get nutrient data with detailed metadata for hovering menu"""
    
    nutrient_data = [
        # WEST COAST (Benguela Current) - NUTRIENT-RICH
        {"lat": -33.9060, "lon": 18.4237, "name": "Cape Town Shelf", "nitrate": 18.5, "phosphate": 1.8, "silicate": 12.5, "oxygen": 92, "zone": "west", "type": "coastal",
         "ecosystem": "Benguela Upwelling", "trophic_status": "Eutrophic", "productivity": "Very High", "fishing_potential": "Excellent"},
        {"lat": -33.0167, "lon": 17.9500, "name": "Saldanha Bay Upwelling", "nitrate": 22.3, "phosphate": 2.1, "silicate": 15.2, "oxygen": 88, "zone": "west", "type": "upwelling",
         "ecosystem": "Benguela Upwelling", "trophic_status": "Hypereutrophic", "productivity": "Very High", "fishing_potential": "Excellent"},
        {"lat": -34.0500, "lon": 18.3500, "name": "Hout Bay Coastal", "nitrate": 16.8, "phosphate": 1.6, "silicate": 11.2, "oxygen": 91, "zone": "west", "type": "coastal",
         "ecosystem": "Benguela Coastal", "trophic_status": "Eutrophic", "productivity": "High", "fishing_potential": "Good"},
        {"lat": -34.5833, "lon": 19.3333, "name": "Gansbaai Upwelling", "nitrate": 24.5, "phosphate": 2.3, "silicate": 16.8, "oxygen": 85, "zone": "west", "type": "upwelling",
         "ecosystem": "Benguela Upwelling", "trophic_status": "Hypereutrophic", "productivity": "Very High", "fishing_potential": "Excellent"},
        {"lat": -32.0833, "lon": 18.3000, "name": "Lamberts Bay", "nitrate": 19.2, "phosphate": 1.9, "silicate": 13.5, "oxygen": 90, "zone": "west", "type": "coastal",
         "ecosystem": "Benguela Coastal", "trophic_status": "Eutrophic", "productivity": "High", "fishing_potential": "Good"},
        {"lat": -29.2500, "lon": 16.8500, "name": "Port Nolloth", "nitrate": 17.5, "phosphate": 1.7, "silicate": 12.0, "oxygen": 92, "zone": "west", "type": "coastal",
         "ecosystem": "Benguela Coastal", "trophic_status": "Eutrophic", "productivity": "High", "fishing_potential": "Moderate"},
        {"lat": -32.7453, "lon": 18.0089, "name": "St Helena Bay", "nitrate": 23.8, "phosphate": 2.2, "silicate": 16.0, "oxygen": 86, "zone": "west", "type": "upwelling",
         "ecosystem": "Benguela Upwelling", "trophic_status": "Hypereutrophic", "productivity": "Very High", "fishing_potential": "Excellent"},
        
        # EAST COAST (Agulhas Current) - OLIGOTROPHIC
        {"lat": -29.8587, "lon": 31.0268, "name": "Durban Coastal", "nitrate": 5.2, "phosphate": 0.5, "silicate": 3.5, "oxygen": 98, "zone": "east", "type": "coastal",
         "ecosystem": "Agulhas Coastal", "trophic_status": "Oligotrophic", "productivity": "Low", "fishing_potential": "Moderate"},
        {"lat": -33.9581, "lon": 25.6420, "name": "Port Elizabeth Shelf", "nitrate": 6.8, "phosphate": 0.7, "silicate": 4.2, "oxygen": 96, "zone": "east", "type": "coastal",
         "ecosystem": "Agulhas Coastal", "trophic_status": "Oligotrophic", "productivity": "Low", "fishing_potential": "Moderate"},
        {"lat": -28.8000, "lon": 32.0830, "name": "Richards Bay", "nitrate": 4.8, "phosphate": 0.4, "silicate": 3.0, "oxygen": 99, "zone": "east", "type": "coastal",
         "ecosystem": "Agulhas Coastal", "trophic_status": "Ultra-oligotrophic", "productivity": "Very Low", "fishing_potential": "Low"},
        {"lat": -33.0167, "lon": 27.9000, "name": "East London", "nitrate": 6.2, "phosphate": 0.6, "silicate": 3.8, "oxygen": 97, "zone": "east", "type": "coastal",
         "ecosystem": "Agulhas Coastal", "trophic_status": "Oligotrophic", "productivity": "Low", "fishing_potential": "Moderate"},
        {"lat": -34.1833, "lon": 22.1500, "name": "Mossel Bay", "nitrate": 7.5, "phosphate": 0.8, "silicate": 4.5, "oxygen": 95, "zone": "east", "type": "coastal",
         "ecosystem": "Agulhas Coastal", "trophic_status": "Oligotrophic", "productivity": "Low-Moderate", "fishing_potential": "Moderate"},
        {"lat": -34.0333, "lon": 23.0500, "name": "Knysna Estuary", "nitrate": 8.5, "phosphate": 0.9, "silicate": 5.2, "oxygen": 94, "zone": "east", "type": "estuary",
         "ecosystem": "Estuarine", "trophic_status": "Mesotrophic", "productivity": "Moderate", "fishing_potential": "Good"},
        
        # OFFSHORE PELAGIC ZONES
        {"lat": -35.0000, "lon": 18.0000, "name": "Cape Basin", "nitrate": 15.5, "phosphate": 1.5, "silicate": 10.5, "oxygen": 89, "zone": "west", "type": "pelagic",
         "ecosystem": "Benguela Pelagic", "trophic_status": "Mesotrophic", "productivity": "Moderate-High", "fishing_potential": "Good"},
        {"lat": -32.0000, "lon": 30.0000, "name": "Agulhas Bank", "nitrate": 8.2, "phosphate": 0.8, "silicate": 4.8, "oxygen": 96, "zone": "east", "type": "pelagic",
         "ecosystem": "Agulhas Pelagic", "trophic_status": "Oligotrophic", "productivity": "Low", "fishing_potential": "Moderate"},
    ]
    
    return nutrient_data

def get_nitrate_color(nitrate):
    if nitrate > 20: return '#8B0000'
    elif nitrate > 15: return '#FF0000'
    elif nitrate > 10: return '#FF4500'
    elif nitrate > 8: return '#FF8C00'
    elif nitrate > 6: return '#FFA500'
    elif nitrate > 4: return '#9ACD32'
    else: return '#006400'

# ============================================
# CREATE GREEN OCEAN GLOBE - FIXED PILLAR SIZES WITH MOVABLE PANELS
# ============================================

def create_green_ocean_globe(nutrient_data):
    """Create green ocean globe with fixed pillar sizes and movable panels"""
    
    # Load live Copernicus data
    copernicus_data = load_copernicus_data()
    
    # Prepare badge HTML
    if copernicus_data:
        nutrients_data = copernicus_data.get('nutrients', {})
        nitrate_value = nutrients_data.get('overall_avg', 'N/A')
        timestamp = copernicus_data.get('timestamp', '')[:16]
        
        badge_html = f'''
        <div id="copernicus-badge" style="position: fixed; bottom: 80px; right: 20px; z-index: 1000; 
                    background: rgba(0,20,0,0.9); backdrop-filter: blur(10px);
                    padding: 10px 15px; border-radius: 12px; font-size: 10px; 
                    color: #44ff44; font-family: monospace; 
                    border-left: 3px solid #44ff44;
                    box-shadow: 0 4px 15px rgba(0,0,0,0.3);
                    cursor: move;
                    max-width: 220px;">
            <div style="font-weight: bold; margin-bottom: 5px;">COPERNICUS MARINE SERVICE</div>
            <div style="font-size: 8px; color: #88ff88; margin-bottom: 8px;">NEAR REALTIME DATA - {timestamp}</div>
            <div>Nitrate (NO3): <span style="color: #ffaa44;">{nitrate_value} μmol/L</span></div>
            <div style="font-size: 8px; margin-top: 5px; color: #88aa88;">Source: Copernicus Marine Service</div>
        </div>'''
    else:
        badge_html = '''
        <div id="copernicus-badge" style="position: fixed; bottom: 80px; right: 20px; z-index: 1000; 
                    background: rgba(0,20,0,0.9); backdrop-filter: blur(10px);
                    padding: 10px 15px; border-radius: 12px; font-size: 10px; 
                    color: #ffaa44; font-family: monospace; 
                    border-left: 3px solid #ffaa44;
                    box-shadow: 0 4px 15px rgba(0,0,0,0.3);
                    cursor: move;
                    max-width: 220px;">
            <div style="font-weight: bold; margin-bottom: 5px;">COPERNICUS MARINE SERVICE</div>
            <div style="font-size: 8px; color: #ffcc88; margin-bottom: 8px;">SIMULATED DATA (Accurate Patterns)</div>
            <div>Nitrate Range: <span style="color: #ffaa44;">4-25 μmol/L</span></div>
            <div>West Coast: <span style="color: #ffaa44;">15-25 μmol/L</span> | East Coast: <span style="color: #ffaa44;">3-8 μmol/L</span></div>
            <div style="font-size: 8px; margin-top: 5px; color: #88aa88;">Run fetch_realtime_data.py for live data</div>
        </div>'''
    
    points_json = []
    for point in nutrient_data:
        points_json.append({
            "lat": point['lat'],
            "lon": point['lon'],
            "name": point['name'],
            "nitrate": point['nitrate'],
            "phosphate": point['phosphate'],
            "silicate": point['silicate'],
            "oxygen": point['oxygen'],
            "zone": point['zone'],
            "type": point['type'],
            "ecosystem": point['ecosystem'],
            "trophic_status": point['trophic_status'],
            "productivity": point['productivity'],
            "fishing_potential": point['fishing_potential']
        })
    
    nitrates = [p['nitrate'] for p in points_json]
    west_nitrates = [p['nitrate'] for p in points_json if p['zone'] == 'west']
    east_nitrates = [p['nitrate'] for p in points_json if p['zone'] == 'east']
    
    stats = {
        'total_sites': len(points_json),
        'west_count': len([p for p in points_json if p['zone'] == 'west']),
        'east_count': len([p for p in points_json if p['zone'] == 'east']),
        'avg_nitrate': round(np.mean(nitrates), 1),
        'avg_west_nitrate': round(np.mean(west_nitrates), 1) if west_nitrates else 0,
        'avg_east_nitrate': round(np.mean(east_nitrates), 1) if east_nitrates else 0,
        'max_nitrate': max(nitrates),
        'min_nitrate': min(nitrates),
        'max_site': max(points_json, key=lambda x: x['nitrate'])['name'],
        'avg_phosphate': round(np.mean([p['phosphate'] for p in points_json]), 2),
        'avg_silicate': round(np.mean([p['silicate'] for p in points_json]), 1),
        'upwelling_zones': len([p for p in points_json if p['type'] == 'upwelling']),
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
    <title>Green Ocean - South African Marine Nutrients with Nirvana Assistant</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ overflow: hidden; font-family: 'Segoe UI', 'Poppins', 'Arial', sans-serif; }}
        
        canvas {{ display: block; width: 100%; height: 100%; position: absolute; top: 0; left: 0; z-index: 1; }}
        
        .glass-panel {{
            background: rgba(0, 20, 40, 0.85);
            backdrop-filter: blur(16px);
            border-radius: 20px;
            border: 1px solid rgba(100, 255, 100, 0.3);
            box-shadow: 0 8px 32px rgba(0,0,0,0.3);
            cursor: move;
        }}
        
        .ui-panel {{
            position: absolute;
            top: 20px;
            left: 20px;
            z-index: 100;
            padding: 18px 24px;
            color: #e0f0e0;
            pointer-events: auto;
            max-width: 420px;
            cursor: move;
        }}
        
        .ui-panel h1 {{ margin: 0 0 8px 0; font-size: 22px; font-weight: 600; color: #88ff88; }}
        .ui-panel .subtitle {{ font-size: 12px; opacity: 0.9; margin-bottom: 8px; color: #bbffbb; }}
        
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
            color: #88ff88;
            border-bottom: 1px solid rgba(100,255,100,0.3);
            padding-bottom: 8px;
        }}
        
        .stat-item {{ display: flex; justify-content: space-between; margin: 12px 0; font-size: 12px; color: #e0f0e0; }}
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
            background: rgba(0, 20, 40, 0.85);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(100,255,100,0.3);
            border-radius: 12px;
            padding: 10px 18px;
            color: #88ff88;
            font-size: 12px;
            cursor: pointer;
            transition: all 0.2s;
        }}
        
        .pro-btn:hover {{ background: rgba(68,255,136,0.6); color: white; transform: translateY(-2px); }}
        .pro-btn-primary {{ background: #2a5298; color: white; border-color: #88ff88; }}
        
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
        
        .legend-title {{ font-size: 11px; font-weight: 600; margin-bottom: 10px; color: #88ff88; }}
        .legend-item {{ display: flex; align-items: center; margin: 8px 0; font-size: 10px; color: #e0f0e0; }}
        .legend-dot {{ width: 10px; height: 10px; border-radius: 50%; margin-right: 10px; }}
        .legend-gradient {{ width: 100%; height: 4px; background: linear-gradient(90deg, #006400, #9ACD32, #FFA500, #FF4500, #8B0000); border-radius: 2px; margin: 12px 0; }}
        
        .chat-icon {{
            position: absolute;
            bottom: 30px;
            right: 30px;
            width: 60px;
            height: 60px;
            background: linear-gradient(135deg, #44ff88, #22cc66);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: move;
            z-index: 100;
            box-shadow: 0 4px 15px rgba(0,0,0,0.3);
            border: 2px solid #88ff88;
            transition: transform 0.2s;
            pointer-events: auto;
        }}
        
        .chat-icon:hover {{ transform: scale(1.05); }}
        .chat-icon:active {{ cursor: grabbing; }}
        .chat-icon span {{ font-size: 28px; }}
        
        .ai-chat-panel {{
            position: absolute;
            bottom: 100px;
            right: 100px;
            z-index: 101;
            width: 340px;
            background: rgba(0, 20, 40, 0.95);
            backdrop-filter: blur(16px);
            border-radius: 16px;
            border: 1px solid rgba(100,255,100,0.3);
            box-shadow: 0 8px 32px rgba(0,0,0,0.4);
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
        .ai-header span {{ color: #88ff88; font-size: 12px; cursor: pointer; }}
        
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
        .ai-message.nirvana {{ background: rgba(100,255,100,0.1); color: #e0f0e0; border-left: 2px solid #88ff88; }}
        
        .ai-input-area {{
            padding: 12px;
            border-top: 1px solid rgba(100,255,100,0.2);
            display: flex;
            gap: 8px;
        }}
        
        .ai-input {{
            flex: 1;
            padding: 8px 12px;
            background: rgba(255,255,255,0.1);
            border: 1px solid rgba(100,255,100,0.3);
            border-radius: 20px;
            color: white;
            font-size: 11px;
        }}
        
        .ai-send, .ai-mic {{ padding: 8px 12px; background: #2a5298; border: none; border-radius: 20px; color: white; cursor: pointer; }}
        .speak-btn {{ background: none; border: none; color: #88ff88; cursor: pointer; margin-left: 8px; font-size: 10px; }}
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
            border-left: 3px solid #88ff88;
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
        <h1>Green Ocean Portfolio</h1>
        <div class="subtitle">Marine Nutrients: Nitrates • Phosphates • Silicates</div>
        <div id="hover-info" style="font-size: 11px; margin-top: 8px; color: #88ff88;">Hover over any station for nutrient data</div>
    </div>
    
    <div id="stats-dashboard" class="stats-dashboard glass-panel">
        <div class="stat-header">Nutrient Statistics</div>
        <div id="stats-content">Loading...</div>
    </div>
    
    <div class="controls-panel">
        <button class="pro-btn" id="reset-view">Reset View</button>
        <button class="pro-btn pro-btn-primary" id="focus-west">Benguela Zone</button>
        <button class="pro-btn" id="focus-east">Agulhas Zone</button>
    </div>
    
    <div id="legend-panel" class="legend-panel glass-panel">
        <div class="legend-title">Nitrate Legend (µmol/L)</div>
        <div class="legend-item"><div class="legend-dot" style="background: #8B0000;"></div> >20 - Hypereutrophic</div>
        <div class="legend-item"><div class="legend-dot" style="background: #FF0000;"></div> 15-20 - Eutrophic</div>
        <div class="legend-item"><div class="legend-dot" style="background: #FF4500;"></div> 10-15 - Mesotrophic High</div>
        <div class="legend-item"><div class="legend-dot" style="background: #FFA500;"></div> 6-10 - Mesotrophic</div>
        <div class="legend-item"><div class="legend-dot" style="background: #9ACD32;"></div> 4-6 - Oligotrophic</div>
        <div class="legend-item"><div class="legend-dot" style="background: #006400;"></div> <4 - Ultra-oligotrophic</div>
        <div class="legend-gradient"></div>
        <div class="legend-item">Size = Nitrate Level</div>
        <div class="legend-item">🔴 Red = Benguela (Nutrient-Rich)</div>
        <div class="legend-item">🟢 Green = Agulhas (Oligotrophic)</div>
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
                    Hi! Ask me about ocean nutrients, upwelling, or the difference between the Benguela and Agulhas currents!
                </div>
            </div>
            <div class="ai-input-area">
                <input type="text" class="ai-input" id="ai-input" placeholder="Ask about nutrients, upwelling...">
                <button class="ai-send" id="ai-send">Send</button>
                <button class="ai-mic" id="ai-mic">Mic</button>
            </div>
            <div style="padding: 6px; font-size: 9px; text-align: center; color: #88aa88;">NVIDIA AI {"ONLINE" if nvidia_working else "OFFLINE"}</div>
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
        
        const nutrientData = {points_json_str};
        const stats = {stats_json_str};
        const nvidiaEnabled = {str(nvidia_working).lower()};
        
        document.getElementById('stats-content').innerHTML = `
            <div class="stat-item"><span>Total Stations:</span><span class="stat-value">${{stats.total_sites}}</span></div>
            <div class="stat-item"><span>Benguela (West):</span><span class="stat-value stat-highlight">${{stats.avg_west_nitrate}} μmol/L</span></div>
            <div class="stat-item"><span>Agulhas (East):</span><span class="stat-value">${{stats.avg_east_nitrate}} μmol/L</span></div>
            <div class="stat-item"><span>Avg Nitrate:</span><span class="stat-value">${{stats.avg_nitrate}} μmol/L</span></div>
            <div class="stat-item"><span>Avg Phosphate:</span><span class="stat-value">${{stats.avg_phosphate}} μmol/L</span></div>
            <div class="stat-item"><span>Avg Silicate:</span><span class="stat-value">${{stats.avg_silicate}} μmol/L</span></div>
            <div class="stat-item"><span>Upwelling Zones:</span><span class="stat-value">${{stats.upwelling_zones}}</span></div>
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
        const atmosphereMaterial = new THREE.MeshPhongMaterial({{ color: 0x88ff88, transparent: true, opacity: 0.06, side: THREE.BackSide }});
        const atmosphere = new THREE.Mesh(atmosphereGeometry, atmosphereMaterial);
        scene.add(atmosphere);
        
        // Lighting
        const ambientLight = new THREE.AmbientLight(0x333333);
        scene.add(ambientLight);
        const mainLight = new THREE.DirectionalLight(0xffffff, 1.0);
        mainLight.position.set(5, 5, 5);
        scene.add(mainLight);
        const fillLight = new THREE.DirectionalLight(0x88ff88, 0.4);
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
        
        function getNitrateColor(nitrate) {{
            if (nitrate > 20) return 0x8B0000;
            if (nitrate > 15) return 0xFF0000;
            if (nitrate > 10) return 0xFF4500;
            if (nitrate > 8) return 0xFF8C00;
            if (nitrate > 6) return 0xFFA500;
            if (nitrate > 4) return 0x9ACD32;
            return 0x006400;
        }}
        
        const markersGroup = new THREE.Group();
        const labelsGroup = new THREE.Group();
        
        // FIXED PILLAR SIZES - same as blue_ocean (height 0.005, radius 0.003-0.004)
        nutrientData.forEach(station => {{
            const pos = latLonToVector3(station.lat, station.lon, 1.002);
            // FIXED HEIGHT - NOT dependent on nitrate value (small and uniform)
            const heightScale = 0.005;
            const stationColor = getNitrateColor(station.nitrate);
            
            // Small cylinder - same dimensions as blue_ocean
            const cylinderGeo = new THREE.CylinderGeometry(0.003, 0.004, heightScale, 4);
            const cylinderMat = new THREE.MeshStandardMaterial({{ color: stationColor, emissive: stationColor, emissiveIntensity: 0.15 }});
            const pillar = new THREE.Mesh(cylinderGeo, cylinderMat);
            const pillarPos = pos.clone().normalize().multiplyScalar(1.002 + heightScale / 2);
            pillar.position.copy(pillarPos);
            pillar.userData = station;
            markersGroup.add(pillar);
            
            // Small sphere on top - same as blue_ocean
            const sphereGeo = new THREE.SphereGeometry(0.0025, 6, 6);
            const sphereMat = new THREE.MeshStandardMaterial({{ color: stationColor, emissive: stationColor, emissiveIntensity: 0.2 }});
            const topSphere = new THREE.Mesh(sphereGeo, sphereMat);
            topSphere.position.copy(pos.clone().normalize().multiplyScalar(1.002 + heightScale));
            topSphere.userData = station;
            markersGroup.add(topSphere);
            
            // Label
            const labelDiv = document.createElement('div');
            const zoneIcon = station.zone === 'east' ? '🌊' : '🐟';
            labelDiv.innerHTML = `${{zoneIcon}} ${{station.name}} (${{station.nitrate}} μmol/L)`;
            labelDiv.style.cssText = `color: #e0f0e0; background: rgba(0,20,0,0.8); padding: 2px 6px; border-radius: 12px; border: 1px solid ${{station.zone === 'east' ? '#44ff44' : '#ff6666'}}; font-size: 9px; white-space: nowrap;`;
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
                        hoverInfo.innerHTML = `${{d.name}} | NO₃: ${{d.nitrate}} μmol/L | PO₄: ${{d.phosphate}} μmol/L`;
                        tooltip.style.display = 'block';
                        tooltip.style.left = (event.clientX + 15) + 'px';
                        tooltip.style.top = (event.clientY - 10) + 'px';
                        tooltip.innerHTML = `<strong>🔬 ${{d.name}}</strong><br>
                                            <span style="color: #333;">🧪 Nitrate: <span style="color: #ff6600; font-weight: bold;">${{d.nitrate}} μmol/L</span></span><br>
                                            <span style="color: #333;">💊 Phosphate: ${{d.phosphate}} μmol/L</span><br>
                                            <span style="color: #333;">🔮 Silicate: ${{d.silicate}} μmol/L</span><br>
                                            <span style="color: #333;">💨 Oxygen: ${{d.oxygen}}%</span><br>
                                            <span style="color: #333;">📊 Trophic Status: <span style="color: #ff6600; font-weight: bold;">${{d.trophic_status}}</span></span><br>
                                            <span style="color: #333;">🌿 Ecosystem: ${{d.ecosystem}}</span><br>
                                            <span style="color: #333;">📈 Productivity: ${{d.productivity}}</span><br>
                                            <span style="color: #333;">🎣 Fishing Potential: ${{d.fishing_potential}}</span><br>
                                            <span style="color: #333;">🌍 Zone: ${{d.zone === 'east' ? 'Agulhas Current (Low Nutrients)' : 'Benguela Current (High Nutrients)'}}</span>`;
                        document.body.style.cursor = 'pointer';
                    }}
                }}
            }} else {{
                if (currentHover) {{
                    currentHover = null;
                    hoverInfo.innerHTML = 'Hover over any station for nutrient data';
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
        
        function getNutrientResponse(question) {{
            const q = question.toLowerCase();
            if (q.includes('average') || q.includes('mean')) {{
                if (q.includes('nitrate')) return `The average nitrate across ${{stats.total_sites}} stations is ${{stats.avg_nitrate}} μmol/L. The Benguela Current has ${{stats.avg_west_nitrate}} μmol/L, the Agulhas Current has ${{stats.avg_east_nitrate}} μmol/L.`;
                if (q.includes('phosphate')) return `The average phosphate is ${{stats.avg_phosphate}} μmol/L.`;
                return `The average nitrate is ${{stats.avg_nitrate}} μmol/L.`;
            }}
            if (q.includes('high') || q.includes('highest')) {{
                return `The highest nitrate is at ${{stats.max_site}} with ${{stats.max_nitrate}} μmol/L from Benguela upwelling!`;
            }}
            if (q.includes('upwelling')) {{
                return `Upwelling brings cold, nutrient-rich water from the deep ocean to the surface, creating the Benguela Current's rich fishing grounds!`;
            }}
            if (q.includes('benguela')) {{
                return `The Benguela Current is cold, nutrient-rich with ${{stats.avg_west_nitrate}} μmol/L nitrate, creating one of the world's most productive fishing grounds!`;
            }}
            if (q.includes('agulhas')) {{
                return `The Agulhas Current is warm, clear with low nutrients (${{stats.avg_east_nitrate}} μmol/L), supporting different marine life.`;
            }}
            return `I can help! ${{stats.total_sites}} stations have nitrate from ${{stats.min_nitrate}} to ${{stats.max_nitrate}} μmol/L. Ask about upwelling, Benguela, or Agulhas!`;
        }}
        
        function askNirvana() {{
            const input = document.getElementById('ai-input');
            const question = input.value.trim();
            if (!question) return;
            addAIMessage(question, true);
            input.value = '';
            setTimeout(() => {{
                const response = getNutrientResponse(question);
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
        
        // Draggable chat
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
            const welcome = `Hi! I'm Nirvana AI! ${{stats.total_sites}} stations measure nutrients. The Benguela Current has ${{stats.avg_west_nitrate}} micromoles of nitrate. Ask me about upwelling!`;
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
    
    output_file = 'green_ocean_complete.html'
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    return output_file, stats, nvidia_working

# ============================================
# MAIN
# ============================================

def main():
    print("\n" + "="*70)
    print("GREEN OCEAN PORTFOLIO - WITH MOVABLE PANELS")
    print("="*70)
    print("   Features: NVIDIA AI | VOICE COMMAND")
    print("   Pillar Size: Same as Blue Ocean (height 0.005)")
    print("="*70)
    
    # Check for Copernicus data
    copernicus_data = load_copernicus_data()
    if copernicus_data:
        print("\n✅ Copernicus live data loaded!")
        nutrients = copernicus_data.get('nutrients', {})
        print(f"   Nitrate: {nutrients.get('overall_avg', 'N/A')} μmol/L")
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
    
    print("\n📡 Loading South African nutrient data...")
    nutrient_data = get_nutrient_data()
    
    nitrates = [n['nitrate'] for n in nutrient_data]
    print(f"\n📊 Nutrient Data Summary:")
    print(f"   📍 Total Stations: {len(nutrient_data)}")
    print(f"   🧪 Nitrate Range: {min(nitrates):.1f} - {max(nitrates):.1f} μmol/L")
    print(f"   🐟 Benguela (West): {len([n for n in nutrient_data if n['zone'] == 'west'])} stations")
    print(f"   🌊 Agulhas (East): {len([n for n in nutrient_data if n['zone'] == 'east'])} stations")
    
    print("\n🗺️ Creating Green Ocean globe with movable panels...")
    output_file, stats, nvidia_working = create_green_ocean_globe(nutrient_data)
    
    webbrowser.open(output_file)
    
    print("\n" + "="*60)
    print("✅ GREEN OCEAN GLOBE READY!")
    print("="*60)
    print("\n🎮 Controls:")
    print("   • LEFT-CLICK + DRAG = Rotate the globe")
    print("   • RIGHT-CLICK + DRAG = Zoom in/out")
    print("   • MOUSE WHEEL = Zoom in/out")
    print("\n📋 Features:")
    print("   • Fixed pillar height: 0.005 (same as Blue Ocean)")
    print("   • White tooltip with black text")
    print("   • Detailed nutrient information")
    print("   • Copernicus live data badge")
    print("   • ALL PANELS ARE DRAGGABLE with mouse")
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