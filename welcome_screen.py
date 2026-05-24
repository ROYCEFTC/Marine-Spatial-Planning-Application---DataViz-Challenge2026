#!/usr/bin/env python3
"""
Ocean DataViz Challenge - Professional Welcome Screen
Maritime Spatial Planning Decision Support System
Three Portfolios: Green Ocean | Blue Ocean | White Ocean
MSP Directive 2014/89/EU Compliant | Professional Interface
"""

import webbrowser
import os
import sys
from datetime import datetime

# ============================================
# WELCOME SCREEN HTML WITH PROFESSIONAL STYLING
# ============================================

def create_welcome_screen():
    """Create a professional welcome screen with MSP framework context"""
    
    current_year = datetime.now().year
    
    html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=yes">
    <title>MSP Decision Support System - Ocean DataViz Challenge</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Inter', 'Segoe UI', system-ui, -apple-system, sans-serif;
            background: #0a0a10;
            min-height: 100vh;
            overflow-x: hidden;
            color: #e2e8f0;
        }
        
        /* Subtle Background Pattern */
        .bg-pattern {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background-image: 
                linear-gradient(rgba(72, 184, 120, 0.02) 1px, transparent 1px),
                linear-gradient(90deg, rgba(72, 184, 120, 0.02) 1px, transparent 1px);
            background-size: 40px 40px;
            z-index: 0;
            pointer-events: none;
        }
        
        /* Main Container */
        .container {
            position: relative;
            z-index: 10;
            max-width: 1400px;
            margin: 0 auto;
            padding: 40px 20px;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
        }
        
        /* Header Section with Side Images */
        .header-section {
            text-align: center;
            margin-bottom: 40px;
            padding: 20px;
        }
        
        /* Three Column Layout for Images and Title */
        .logo-row {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 30px;
            gap: 20px;
        }
        
        /* Left Image Container */
        .logo-left {
            flex: 1;
            text-align: center;
            padding: 15px;
        }
        
        /* Right Image Container */
        .logo-right {
            flex: 1;
            text-align: center;
            padding: 15px;
        }
        
        /* Center Title Container */
        .title-center {
            flex: 2;
            text-align: center;
        }
        
        /* Logo Images */
        .logo-img {
            max-width: 100%;
            height: auto;
            max-height: 80px;
            width: auto;
        }
        
        /* Main Title */
        .main-title {
            font-size: 2rem;
            font-weight: 500;
            letter-spacing: -0.5px;
            margin-bottom: 12px;
            color: #ffffff;
            background: linear-gradient(135deg, #ffffff, #48b878);
            -webkit-background-clip: text;
            background-clip: text;
            color: transparent;
        }
        
        .subtitle {
            font-size: 0.85rem;
            color: #8ba1b8;
            margin-bottom: 16px;
        }
        
        /* MSP Compliance Bar */
        .msp-bar {
            display: flex;
            justify-content: center;
            gap: 20px;
            flex-wrap: wrap;
            margin-top: 20px;
            padding: 12px 24px;
            background: rgba(72, 184, 120, 0.08);
            border-radius: 40px;
            border: 1px solid rgba(72, 184, 120, 0.15);
        }
        
        .msp-item {
            font-size: 0.7rem;
            color: #48b878;
            letter-spacing: 0.3px;
        }
        
        /* Cards Container */
        .cards-container {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 24px;
            margin: 40px 0;
        }
        
        /* Portfolio Cards */
        .portfolio-card {
            background: rgba(15, 25, 35, 0.6);
            backdrop-filter: blur(12px);
            border-radius: 16px;
            padding: 28px;
            cursor: pointer;
            transition: all 0.3s ease;
            border: 1px solid rgba(72, 184, 120, 0.15);
            position: relative;
            overflow: hidden;
        }
        
        /* Card Theme Colors */
        .green-card { border-top: 3px solid #44ff88; }
        .green-card .card-title { color: #44ff88; }
        .green-card .stat-number { color: #44ff88; }
        .green-card .launch-btn:hover { background: #44ff88; color: #0a0a10; }
        
        .blue-card { border-top: 3px solid #44aaff; }
        .blue-card .card-title { color: #44aaff; }
        .blue-card .stat-number { color: #44aaff; }
        .blue-card .launch-btn:hover { background: #44aaff; color: #0a0a10; }
        
        .white-card { border-top: 3px solid #ccccff; }
        .white-card .card-title { color: #ccccff; }
        .white-card .stat-number { color: #ccccff; }
        .white-card .launch-btn:hover { background: #ccccff; color: #0a0a10; }
        
        .portfolio-card::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: radial-gradient(circle at 50% 0%, rgba(255,255,255,0.03), transparent);
            pointer-events: none;
        }
        
        .portfolio-card:hover {
            transform: translateY(-4px);
            border-color: rgba(72, 184, 120, 0.3);
            background: rgba(20, 30, 40, 0.7);
        }
        
        .card-icon { font-size: 2.5rem; margin-bottom: 16px; opacity: 0.9; }
        .card-title { font-size: 1.3rem; font-weight: 500; margin-bottom: 8px; }
        .card-description { color: #8ba1b8; line-height: 1.5; margin-bottom: 20px; font-size: 0.8rem; }
        
        .card-stats {
            display: flex;
            justify-content: space-between;
            margin-bottom: 24px;
            padding: 12px 0;
            border-top: 1px solid rgba(72, 184, 120, 0.1);
            border-bottom: 1px solid rgba(72, 184, 120, 0.1);
        }
        
        .stat-item { text-align: center; }
        .stat-number { font-size: 1rem; font-weight: 500; font-family: monospace; }
        .stat-label { font-size: 0.6rem; color: #5a6e7a; margin-top: 4px; }
        
        .launch-btn {
            background: rgba(72, 184, 120, 0.1);
            border: 1px solid rgba(72, 184, 120, 0.3);
            border-radius: 30px;
            padding: 10px 20px;
            font-size: 0.75rem;
            font-weight: 500;
            cursor: pointer;
            transition: all 0.2s;
            width: 100%;
            color: #e2e8f0;
            letter-spacing: 0.3px;
        }
        
        /* Footer */
        .footer {
            text-align: center;
            margin-top: 40px;
            padding: 20px;
            border-top: 1px solid rgba(72, 184, 120, 0.1);
        }
        
        .footer p { color: #5a6e7a; font-size: 0.7rem; margin: 4px 0; }
        
        .tech-badges {
            display: flex;
            justify-content: center;
            gap: 12px;
            flex-wrap: wrap;
            margin-top: 12px;
        }
        
        .tech-badge { font-size: 0.65rem; color: #5a6e7a; letter-spacing: 0.3px; }
        
        /* Loading Overlay */
        .loading-overlay {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(10, 10, 16, 0.95);
            z-index: 1000;
            display: flex;
            justify-content: center;
            align-items: center;
            flex-direction: column;
            opacity: 0;
            visibility: hidden;
            transition: all 0.3s;
        }
        
        .loading-overlay.active { opacity: 1; visibility: visible; }
        .spinner { width: 40px; height: 40px; border: 2px solid rgba(72, 184, 120, 0.2); border-top-color: #48b878; border-radius: 50%; animation: spin 1s linear infinite; }
        @keyframes spin { to { transform: rotate(360deg); } }
        .loading-text { margin-top: 16px; color: #8ba1b8; font-size: 0.8rem; }
        
        /* Keyboard Hint */
        .keyboard-hint {
            display: flex;
            justify-content: center;
            gap: 16px;
            margin-top: 20px;
        }
        
        .key-hint {
            background: rgba(255,255,255,0.05);
            padding: 4px 10px;
            border-radius: 20px;
            font-size: 0.7rem;
            color: #5a6e7a;
        }
        
        .key-hint kbd {
            background: rgba(72, 184, 120, 0.2);
            padding: 2px 6px;
            border-radius: 4px;
            margin-right: 6px;
            color: #48b878;
        }
        
        @media (max-width: 768px) {
            .cards-container { grid-template-columns: 1fr; gap: 16px; }
            .main-title { font-size: 1.3rem; }
            .logo-row { flex-direction: column; gap: 15px; }
            .logo-left, .logo-right, .title-center { flex: none; width: 100%; }
            .logo-img { max-height: 50px; }
        }
    </style>
</head>
<body>
    <div class="bg-pattern"></div>
    
    <div class="container">
        <!-- Header Section with Three Column Layout -->
        <div class="header-section">
            
            <!-- Three Column Row for Images and Title -->
            <div class="logo-row">
                <!-- Left Logo - Nirvana AI Image -->
                <div class="logo-left">
                    <img src="images/nirvana.png" alt="Nirvana AI" class="logo-img" onerror="this.style.display='none'">
                </div>
                
                <!-- Center Title -->
                <div class="title-center">
                    <h1 class="main-title">Maritime Spatial Planning<br>Decision Support System</h1>
                    <p class="subtitle">Integrated Ocean Data Visualization | MSP Directive 2014/89/EU Compliant</p>
                </div>
                
                <!-- Right Logo - Accessible Adventurous Image -->
                <div class="logo-right">
                    <img src="images/Accessible1.png" alt="Accessible Adventurous Program" class="logo-img" onerror="this.style.display='none'">
                </div>
            </div>
            
            <!-- MSP Compliance Bar -->
            <div class="msp-bar">
                <span class="msp-item">🌊 Ecosystem-Based Approach</span>
                <span class="msp-item">🔄 Sector Integration</span>
                <span class="msp-item">🤝 Stakeholder Participation</span>
                <span class="msp-item">🌐 Transboundary Cooperation</span>
                <span class="msp-item">🏛️ EBSA Framework</span>
            </div>
        </div>
        
        <!-- Cards Container -->
        <div class="cards-container">
            <!-- Green Ocean Card -->
            <div class="portfolio-card green-card" data-portfolio="green">
                <div class="card-icon">🌿</div>
                <h2 class="card-title">Green Ocean</h2>
                <p class="card-description">
                    Marine nutrient analysis with EBSA identification and ecosystem service mapping.
                    Benguela Current upwelling zones and priority conservation areas.
                </p>
                <div class="card-stats">
                    <div class="stat-item">
                        <div class="stat-number">16+</div>
                        <div class="stat-label">Monitoring Stations</div>
                    </div>
                    <div class="stat-item">
                        <div class="stat-number">6.7-24.5</div>
                        <div class="stat-label">Nitrate Range</div>
                    </div>
                    <div class="stat-item">
                        <div class="stat-number">✓ EBSA</div>
                        <div class="stat-label">Identified Zones</div>
                    </div>
                </div>
                <button class="launch-btn" onclick="launchPortfolio('green')">🔬 Launch Green Ocean</button>
            </div>
            
            <!-- Blue Ocean Card -->
            <div class="portfolio-card blue-card" data-portfolio="blue">
                <div class="card-icon">💧</div>
                <h2 class="card-title">Blue Ocean</h2>
                <p class="card-description">
                    Physical oceanography metrics including climate resilience, transboundary cooperation,
                    and climate refugia identification for adaptation planning.
                </p>
                <div class="card-stats">
                    <div class="stat-item">
                        <div class="stat-number">13+</div>
                        <div class="stat-label">Monitoring Stations</div>
                    </div>
                    <div class="stat-item">
                        <div class="stat-number">14-25°C</div>
                        <div class="stat-label">Temperature Range</div>
                    </div>
                    <div class="stat-item">
                        <div class="stat-number">✓ Refugia</div>
                        <div class="stat-label">Climate Resilience</div>
                    </div>
                </div>
                <button class="launch-btn" onclick="launchPortfolio('blue')">🌊 Launch Blue Ocean</button>
            </div>
            
            <!-- White Ocean Card -->
            <div class="portfolio-card white-card" data-portfolio="white">
                <div class="card-icon">⚪</div>
                <h2 class="card-title">White Ocean</h2>
                <p class="card-description">
                    Sector integration analysis including shipping, wind energy, fisheries, aquaculture,
                    and tourism with conflict resolution strategies.
                </p>
                <div class="card-stats">
                    <div class="stat-item">
                        <div class="stat-number">18+</div>
                        <div class="stat-label">Service Sites</div>
                    </div>
                    <div class="stat-item">
                        <div class="stat-number">5</div>
                        <div class="stat-label">Sector Categories</div>
                    </div>
                    <div class="stat-item">
                        <div class="stat-number">✓ MSP</div>
                        <div class="stat-label">Compliant</div>
                    </div>
                </div>
                <button class="launch-btn" onclick="launchPortfolio('white')">🏗️ Launch White Ocean</button>
            </div>
        </div>
        
        <!-- Keyboard Shortcuts Hint -->
        <div class="keyboard-hint">
            <div class="key-hint"><kbd>1</kbd> Green Ocean</div>
            <div class="key-hint"><kbd>2</kbd> Blue Ocean</div>
            <div class="key-hint"><kbd>3</kbd> White Ocean</div>
        </div>
        
        <!-- Footer -->
        <div class="footer">
            <p>Maritime Spatial Planning Decision Support System</p>
            <p>Data Source: Copernicus Marine Service | AI Engine: NVIDIA NIM</p>
            <p>MSP Directive 2014/89/EU Compliant | Ecosystem-Based Approach</p>
            <div class="tech-badges">
                <span class="tech-badge">🐍 Python + Three.js</span>
                <span class="tech-badge">🌊 Copernicus Marine Data</span>
                <span class="tech-badge">🤖 NVIDIA NIM API</span>
                <span class="tech-badge">🏛️ EBSA Framework</span>
                <span class="tech-badge">🗺️ 3D Globe Visualization</span>
            </div>
            <p style="margin-top: 12px;">© """ + str(current_year) + """ Accessible Adventurous Program | Nirvana Assistant</p>
        </div>
    </div>
    
    <!-- Loading Overlay -->
    <div id="loading-overlay" class="loading-overlay">
        <div class="spinner"></div>
        <div class="loading-text">Initializing MSP Decision Support System...</div>
    </div>

    <script>
        function launchPortfolio(portfolio) {
            const overlay = document.getElementById('loading-overlay');
            const loadingText = overlay.querySelector('.loading-text');
            
            if (portfolio === 'green') {
                loadingText.innerHTML = '🌿 Loading Green Ocean Portfolio...<br>EBSA and ecosystem service data';
            } else if (portfolio === 'blue') {
                loadingText.innerHTML = '💧 Loading Blue Ocean Portfolio...<br>Climate resilience and transboundary data';
            } else {
                loadingText.innerHTML = '⚪ Loading White Ocean Portfolio...<br>Sector integration and conflict analysis';
            }
            
            overlay.classList.add('active');
            
            setTimeout(() => {
                if (portfolio === 'green') {
                    window.location.href = 'green_ocean_complete.html';
                } else if (portfolio === 'blue') {
                    window.location.href = 'blue_ocean_complete.html';
                } else if (portfolio === 'white') {
                    window.location.href = 'white_ocean_complete.html';
                }
            }, 500);
        }
        
        // Keyboard navigation
        document.addEventListener('keydown', (e) => {
            if (e.key === '1') launchPortfolio('green');
            if (e.key === '2') launchPortfolio('blue');
            if (e.key === '3') launchPortfolio('white');
        });
        
        // Card hover effect
        const cards = document.querySelectorAll('.portfolio-card');
        cards.forEach(card => {
            card.addEventListener('mouseenter', () => {
                card.style.transform = 'translateY(-4px)';
            });
            card.addEventListener('mouseleave', () => {
                card.style.transform = 'translateY(0)';
            });
        });
        
        // Handle missing images gracefully
        document.querySelectorAll('.logo-img').forEach(img => {
            img.onerror = function() {
                // If image fails to load, show text fallback
                const parent = this.parentElement;
                if (parent.classList.contains('logo-left')) {
                    parent.innerHTML = '<div style="font-weight: bold; color: #48b878;">NIRVANA AI</div><div style="font-size: 0.7rem; color: #5a6e7a;">Intelligent Ocean Assistant</div>';
                } else if (parent.classList.contains('logo-right')) {
                    parent.innerHTML = '<div style="font-weight: bold; color: #48b878;">MSP DSS</div><div style="font-size: 0.7rem; color: #5a6e7a;">Decision Support System</div>';
                }
            };
        });
    </script>
</body>
</html>"""
    
    welcome_file = 'welcome_screen.html'
    with open(welcome_file, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    return welcome_file

# ============================================
# MAIN
# ============================================

def main():
    print("\n" + "="*60)
    print("🌊 MSP DECISION SUPPORT SYSTEM - WELCOME SCREEN")
    print("="*60)
    print("  Maritime Spatial Planning | Three Portfolios | Professional Interface")
    print("="*60)
    
    # Create images folder if needed
    if not os.path.exists('images'):
        os.makedirs('images', exist_ok=True)
        print("\n📁 Created 'images' folder")
        print("   Please place 'nirvana.png' and 'Accessible1.png' in the 'images' folder")
    
    # Check for portfolio files
    required_files = ['green_ocean_complete.html', 'blue_ocean_complete.html', 'white_ocean_complete.html']
    missing = [f for f in required_files if not os.path.exists(f)]
    
    if missing:
        print("\n⚠️ Warning: Some portfolio files are missing:")
        for f in missing:
            print(f"  - {f}")
        print("\n  Please run the portfolio scripts first:")
        print("  python green_ocean.py")
        print("  python blue_ocean.py")
        print("  python white_ocean.py")
    
    print("\n🎨 Generating welcome screen...")
    welcome_file = create_welcome_screen()
    
    webbrowser.open(welcome_file)
    
    print(f"\n✅ Welcome screen ready: {welcome_file}")
    print("\n🎮 Controls:")
    print("   • Click buttons to launch portfolios")
    print("   • Press 1, 2, or 3 on your keyboard")
    print("\n📋 Three Portfolios:")
    print("   • 🌿 Green Ocean - Marine Nutrients & EBSA")
    print("   • 💧 Blue Ocean - Temperature & Climate Resilience")
    print("   • ⚪ White Ocean - Ocean Services & MSP")
    print("\nPress Ctrl+C to exit...")
    
    try:
        while True:
            import time
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n👋 Session ended.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nExiting...")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        input("\nPress Enter to exit...")