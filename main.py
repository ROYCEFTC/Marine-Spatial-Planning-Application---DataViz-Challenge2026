#!/usr/bin/env python3
"""
MSP Decision Support System - Professional Master Launcher
Complete Maritime Spatial Planning Decision Support System
Integrates: Green, Blue, White Ocean | MSP Dashboard | Stakeholder Portal | Conflict Tool
MSP Directive 2014/89/EU Compliant | Powered by NVIDIA NIM | Professional Interface
"""

import subprocess
import sys
import os
import webbrowser
from datetime import datetime
import threading
import time

# ============================================
# COLOR CODES FOR TERMINAL OUTPUT
# ============================================

class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'

# ============================================
# ASCII ART BANNER
# ============================================

def print_banner():
    banner = f"""
{Colors.CYAN}{'='*70}{Colors.END}
{Colors.BOLD}{Colors.WHITE}   MSP DECISION SUPPORT SYSTEM - DataViz Challenge{Colors.END}
{Colors.CYAN}{'='*70}{Colors.END}
{Colors.GREEN}   Green Ocean:  Marine Nutrients | EBSA | Ecosystem Services{Colors.END}
{Colors.BLUE}   Blue Ocean:   Physical Oceanography | Currents | Transboundary{Colors.END}
{Colors.WHITE}   White Ocean:  Sector Integration | Conflict Analysis | Economy{Colors.END}
{Colors.CYAN}{'='*70}{Colors.END}
{Colors.YELLOW}   AI Assistant: Nirvana AI (Little Girl Voice) | Copernicus Live Data{Colors.END}
{Colors.CYAN}{'='*70}{Colors.END}
    """
    print(banner)

def print_msp_info():
    info = f"""
{Colors.GREEN}MSP Directive 2014/89/EU Compliance:{Colors.END}
   Ecosystem-Based Approach    Sector Integration
   Stakeholder Participation   Transboundary Cooperation
   Best Available Data         Adaptive Management
   Climate Resilience          Conflict Resolution
   EBSA Framework              Cumulative Impact Assessment
    """
    print(info)

# ============================================
# CHECK REQUIRED FILES (Updated for current files)
# ============================================

def check_required_files():
    """Check if all required Python files exist"""
    required_files = [
        'green_ocean.py',
        'blue_ocean.py',
        'white_ocean.py',
        'welcome_screen.py'
    ]
    
    optional_files = [
        'msp_dashboard.py',
        'stakeholder_feedback.py',
        'conflict_analysis_tool.py'
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    missing_optional = []
    for file in optional_files:
        if not os.path.exists(file):
            missing_optional.append(file)
    
    if missing_files:
        print(f"{Colors.RED}Missing required files:{Colors.END}")
        for f in missing_files:
            print(f"  - {f}")
        return False
    
    if missing_optional:
        print(f"{Colors.YELLOW}Optional files not found (MSP tools will be disabled):{Colors.END}")
        for f in missing_optional:
            print(f"  - {f}")
    
    return True

def check_html_files():
    """Check if HTML files exist, generate if missing"""
    html_files = {
        'green_ocean_complete.html': 'green_ocean.py',
        'blue_ocean_complete.html': 'blue_ocean.py',
        'white_ocean_complete.html': 'white_ocean.py',
        'welcome_screen.html': 'welcome_screen.py'
    }
    
    optional_html = {
        'msp_dashboard.html': 'msp_dashboard.py',
        'stakeholder_portal.html': 'stakeholder_feedback.py',
        'conflict_analysis_tool.html': 'conflict_analysis_tool.py'
    }
    
    missing_html = []
    for html, script in html_files.items():
        if not os.path.exists(html):
            missing_html.append((html, script))
    
    if missing_html:
        print(f"{Colors.YELLOW}Generating missing HTML files...{Colors.END}")
        for html, script in missing_html:
            if os.path.exists(script):
                print(f"  Generating {html} from {script}...")
                try:
                    subprocess.run([sys.executable, script], capture_output=True, timeout=60)
                    print(f"    Done.")
                except Exception as e:
                    print(f"    Failed: {e}")
            else:
                print(f"    Skipping {html} - {script} not found")
        return True
    return True

# ============================================
# LAUNCH FUNCTIONS
# ============================================

def launch_welcome_screen():
    """Launch the Welcome Screen"""
    print(f"\n{Colors.GREEN}🌊 Launching Welcome Screen...{Colors.END}")
    if os.path.exists('welcome_screen.html'):
        webbrowser.open('welcome_screen.html')
        print(f"{Colors.GREEN}   ✅ Ready. Press 1, 2, or 3 to launch portfolios.{Colors.END}")
    else:
        print(f"{Colors.YELLOW}   Generating welcome_screen.html...{Colors.END}")
        if os.path.exists('welcome_screen.py'):
            subprocess.run([sys.executable, 'welcome_screen.py'])
            webbrowser.open('welcome_screen.html')
        else:
            print(f"{Colors.RED}   ❌ welcome_screen.py not found{Colors.END}")

def launch_green_ocean():
    """Launch Green Ocean Portfolio"""
    print(f"\n{Colors.GREEN}🌿 Launching Green Ocean Portfolio...{Colors.END}")
    if os.path.exists('green_ocean_complete.html'):
        webbrowser.open('green_ocean_complete.html')
        print(f"{Colors.GREEN}   ✅ Ready.{Colors.END}")
    else:
        print(f"{Colors.YELLOW}   Generating green_ocean_complete.html...{Colors.END}")
        if os.path.exists('green_ocean.py'):
            subprocess.run([sys.executable, 'green_ocean.py'])
            webbrowser.open('green_ocean_complete.html')
        else:
            print(f"{Colors.RED}   ❌ green_ocean.py not found{Colors.END}")

def launch_blue_ocean():
    """Launch Blue Ocean Portfolio"""
    print(f"\n{Colors.BLUE}💧 Launching Blue Ocean Portfolio...{Colors.END}")
    if os.path.exists('blue_ocean_complete.html'):
        webbrowser.open('blue_ocean_complete.html')
        print(f"{Colors.BLUE}   ✅ Ready.{Colors.END}")
    else:
        print(f"{Colors.YELLOW}   Generating blue_ocean_complete.html...{Colors.END}")
        if os.path.exists('blue_ocean.py'):
            subprocess.run([sys.executable, 'blue_ocean.py'])
            webbrowser.open('blue_ocean_complete.html')
        else:
            print(f"{Colors.RED}   ❌ blue_ocean.py not found{Colors.END}")

def launch_white_ocean():
    """Launch White Ocean Portfolio"""
    print(f"\n{Colors.WHITE}⚪ Launching White Ocean Portfolio...{Colors.END}")
    if os.path.exists('white_ocean_complete.html'):
        webbrowser.open('white_ocean_complete.html')
        print(f"{Colors.WHITE}   ✅ Ready.{Colors.END}")
    else:
        print(f"{Colors.YELLOW}   Generating white_ocean_complete.html...{Colors.END}")
        if os.path.exists('white_ocean.py'):
            subprocess.run([sys.executable, 'white_ocean.py'])
            webbrowser.open('white_ocean_complete.html')
        else:
            print(f"{Colors.RED}   ❌ white_ocean.py not found{Colors.END}")

def launch_msp_dashboard():
    """Launch MSP Dashboard (if available)"""
    print(f"\n{Colors.CYAN}📊 Launching MSP Dashboard...{Colors.END}")
    if os.path.exists('msp_dashboard.html'):
        webbrowser.open('msp_dashboard.html')
        print(f"{Colors.CYAN}   ✅ Ready.{Colors.END}")
    elif os.path.exists('msp_dashboard.py'):
        print(f"{Colors.YELLOW}   Generating msp_dashboard.html...{Colors.END}")
        subprocess.run([sys.executable, 'msp_dashboard.py'])
        webbrowser.open('msp_dashboard.html')
    else:
        print(f"{Colors.RED}   ❌ MSP Dashboard not available{Colors.END}")

def launch_stakeholder_portal():
    """Launch Stakeholder Portal (if available)"""
    print(f"\n{Colors.CYAN}👥 Launching Stakeholder Portal...{Colors.END}")
    if os.path.exists('stakeholder_portal.html'):
        webbrowser.open('stakeholder_portal.html')
        print(f"{Colors.CYAN}   ✅ Ready.{Colors.END}")
    elif os.path.exists('stakeholder_feedback.py'):
        print(f"{Colors.YELLOW}   Generating stakeholder_portal.html...{Colors.END}")
        subprocess.run([sys.executable, 'stakeholder_feedback.py'])
        webbrowser.open('stakeholder_portal.html')
    else:
        print(f"{Colors.RED}   ❌ Stakeholder Portal not available{Colors.END}")

def launch_conflict_tool():
    """Launch Conflict Analysis Tool (if available)"""
    print(f"\n{Colors.RED}⚡ Launching Conflict Analysis Tool...{Colors.END}")
    if os.path.exists('conflict_analysis_tool.html'):
        webbrowser.open('conflict_analysis_tool.html')
        print(f"{Colors.RED}   ✅ Ready.{Colors.END}")
    elif os.path.exists('conflict_analysis_tool.py'):
        print(f"{Colors.YELLOW}   Generating conflict_analysis_tool.html...{Colors.END}")
        subprocess.run([sys.executable, 'conflict_analysis_tool.py'])
        webbrowser.open('conflict_analysis_tool.html')
    else:
        print(f"{Colors.RED}   ❌ Conflict Tool not available{Colors.END}")

def fetch_live_data():
    """Fetch live Copernicus data"""
    print(f"\n{Colors.CYAN}🛰️ Fetching live Copernicus data...{Colors.END}")
    if os.path.exists('fetch_realtime_data.py'):
        try:
            subprocess.run([sys.executable, 'fetch_realtime_data.py'], timeout=60)
            print(f"{Colors.GREEN}   ✅ Data fetch complete{Colors.END}")
        except Exception as e:
            print(f"{Colors.RED}   ❌ Error: {e}{Colors.END}")
    else:
        print(f"{Colors.YELLOW}   ⚠️ fetch_realtime_data.py not found{Colors.END}")

def launch_all():
    """Launch all available components"""
    print(f"\n{Colors.CYAN}🚀 Launching all available components...{Colors.END}")
    launch_welcome_screen()
    time.sleep(1)
    launch_green_ocean()
    time.sleep(1)
    launch_blue_ocean()
    time.sleep(1)
    launch_white_ocean()
    time.sleep(1)
    
    # Optional components (if available)
    if os.path.exists('msp_dashboard.html') or os.path.exists('msp_dashboard.py'):
        launch_msp_dashboard()
        time.sleep(1)
    if os.path.exists('stakeholder_portal.html') or os.path.exists('stakeholder_feedback.py'):
        launch_stakeholder_portal()
        time.sleep(1)
    if os.path.exists('conflict_analysis_tool.html') or os.path.exists('conflict_analysis_tool.py'):
        launch_conflict_tool()
        time.sleep(1)
    
    print(f"\n{Colors.GREEN}✅ All components launched!{Colors.END}")

# ============================================
# REGENERATE ALL COMPONENTS
# ============================================

def regenerate_all():
    """Regenerate all HTML files"""
    print(f"\n{Colors.YELLOW}🔄 Regenerating all components...{Colors.END}")
    
    scripts = [
        ('green_ocean.py', '🌿 Green Ocean'),
        ('blue_ocean.py', '💧 Blue Ocean'),
        ('white_ocean.py', '⚪ White Ocean'),
        ('welcome_screen.py', '🏠 Welcome Screen')
    ]
    
    optional_scripts = [
        ('msp_dashboard.py', '📊 MSP Dashboard'),
        ('stakeholder_feedback.py', '👥 Stakeholder Portal'),
        ('conflict_analysis_tool.py', '⚡ Conflict Tool')
    ]
    
    for script, name in scripts:
        if os.path.exists(script):
            print(f"   Generating {name}...")
            try:
                subprocess.run([sys.executable, script], timeout=60)
                print(f"     ✅ Done")
            except Exception as e:
                print(f"     ❌ Failed: {e}")
        else:
            print(f"     ⚠️ {script} not found")
    
    for script, name in optional_scripts:
        if os.path.exists(script):
            print(f"   Generating {name}...")
            try:
                subprocess.run([sys.executable, script], timeout=60)
                print(f"     ✅ Done")
            except Exception as e:
                print(f"     ❌ Failed: {e}")
    
    print(f"{Colors.GREEN}✅ Regeneration complete!{Colors.END}")

# ============================================
# SHOW HELP
# ============================================

def show_help():
    """Display help information"""
    help_text = f"""
{Colors.BOLD}{Colors.CYAN}{'='*60}{Colors.END}
{Colors.BOLD}{Colors.CYAN}   MSP DECISION SUPPORT SYSTEM - USER GUIDE{Colors.END}
{Colors.BOLD}{Colors.CYAN}{'='*60}{Colors.END}

{Colors.BOLD}SYSTEM OVERVIEW{Colors.END}
   This system integrates marine data visualization with AI:

   {Colors.GREEN}1. Welcome Screen{Colors.END}      - Main entry point with keyboard shortcuts
   {Colors.GREEN}2. Green Ocean{Colors.END}         - Marine nutrients, trophic status, productivity
   {Colors.GREEN}3. Blue Ocean{Colors.END}          - Temperature, salinity, currents
   {Colors.GREEN}4. White Ocean{Colors.END}         - Ocean services, MSP conflict analysis
   {Colors.GREEN}5. MSP Dashboard{Colors.END}       - Integrated data analysis (optional)
   {Colors.GREEN}6. Stakeholder Portal{Colors.END}  - Public participation (optional)
   {Colors.GREEN}7. Conflict Tool{Colors.END}       - Conflict resolution (optional)

{Colors.BOLD}NAVIGATION{Colors.END}
   • Use number keys (1-8) to launch individual components
   • Press 'A' to launch all available components
   • Press 'F' to fetch live Copernicus data
   • Press 'R' to regenerate all HTML files
   • Press 'H' for help
   • Press 'Q' to quit

{Colors.BOLD}3D GLOBE CONTROLS{Colors.END}
   • LEFT-CLICK + DRAG = Rotate the globe
   • RIGHT-CLICK + DRAG = Zoom in/out
   • MOUSE WHEEL = Zoom in/out
   • HOVER = See detailed data
   • CLICK = Full information popup

{Colors.BOLD}AI FEATURES{Colors.END}
   • Nirvana AI voice assistant (little girl voice)
   • Voice input (click microphone button)
   • Text-to-speech responses
   • Movable chat interface

{Colors.BOLD}MSP COMPLIANCE{Colors.END}
   • EU Directive 2014/89/EU
   • Ecosystem-Based Approach
   • Stakeholder Participation
   • Transboundary Cooperation
   • Cumulative Impact Assessment
    """
    print(help_text)

# ============================================
# SHOW STATUS
# ============================================

def show_status():
    """Show current status of all files"""
    print(f"\n{Colors.CYAN}📊 Current Status:{Colors.END}")
    print(f"{Colors.CYAN}{'-'*40}{Colors.END}")
    
    files_status = [
        ('green_ocean_complete.html', '🌿 Green Ocean'),
        ('blue_ocean_complete.html', '💧 Blue Ocean'),
        ('white_ocean_complete.html', '⚪ White Ocean'),
        ('welcome_screen.html', '🏠 Welcome Screen'),
        ('sa_nutrients.nc', '📊 Copernicus Cache'),
        ('copernicus_data_summary.json', '📈 Live Data')
    ]
    
    for filename, name in files_status:
        if os.path.exists(filename):
            size = os.path.getsize(filename) / 1024
            print(f"   ✅ {name}: {size:.1f} KB")
        else:
            print(f"   ⚠️ {name}: Not generated yet")
    
    # Check optional tools
    optional_tools = [
        ('msp_dashboard.html', '📊 MSP Dashboard'),
        ('stakeholder_portal.html', '👥 Stakeholder Portal'),
        ('conflict_analysis_tool.html', '⚡ Conflict Tool')
    ]
    
    print(f"\n{Colors.YELLOW}Optional Tools:{Colors.END}")
    for filename, name in optional_tools:
        if os.path.exists(filename):
            print(f"   ✅ {name}: Available")
        else:
            print(f"   ⚠️ {name}: Not available")

# ============================================
# MAIN MENU
# ============================================

def main_menu():
    """Display main menu and handle user input"""
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print_banner()
        
        print(f"{Colors.BOLD}{Colors.CYAN}📋 MAIN MENU{Colors.END}")
        print(f"{Colors.CYAN}{'-'*40}{Colors.END}")
        print(f"  {Colors.GREEN}1.{Colors.END} 🏠 Welcome Screen - MSP Portal")
        print(f"  {Colors.GREEN}2.{Colors.END} 🌿 Green Ocean - Marine Nutrients")
        print(f"  {Colors.GREEN}3.{Colors.END} 💧 Blue Ocean - Physical Oceanography")
        print(f"  {Colors.GREEN}4.{Colors.END} ⚪ White Ocean - Services & MSP Conflicts")
        print(f"  {Colors.GREEN}5.{Colors.END} 📊 MSP Dashboard - Integrated Analysis (Optional)")
        print(f"  {Colors.GREEN}6.{Colors.END} 👥 Stakeholder Portal - Public Feedback (Optional)")
        print(f"  {Colors.GREEN}7.{Colors.END} ⚡ Conflict Tool - Resolution (Optional)")
        print(f"  {Colors.CYAN}8.{Colors.END} 🛰️ Fetch Live Copernicus Data")
        print(f"  {Colors.CYAN}A.{Colors.END} 🚀 Launch All Available Components")
        print(f"  {Colors.CYAN}R.{Colors.END} 🔄 Regenerate All Components")
        print(f"  {Colors.CYAN}S.{Colors.END} 📊 Show File Status")
        print(f"  {Colors.CYAN}H.{Colors.END} 📖 Help & Information")
        print(f"  {Colors.RED}Q.{Colors.END} ❌ Exit")
        print(f"{Colors.CYAN}{'-'*40}{Colors.END}")
        
        print_msp_info()
        
        choice = input(f"\n{Colors.YELLOW}👉 Enter your choice: {Colors.END}").strip().upper()
        
        if choice == '1':
            launch_welcome_screen()
            input(f"{Colors.CYAN}Press Enter to continue...{Colors.END}")
        elif choice == '2':
            launch_green_ocean()
            input(f"{Colors.CYAN}Press Enter to continue...{Colors.END}")
        elif choice == '3':
            launch_blue_ocean()
            input(f"{Colors.CYAN}Press Enter to continue...{Colors.END}")
        elif choice == '4':
            launch_white_ocean()
            input(f"{Colors.CYAN}Press Enter to continue...{Colors.END}")
        elif choice == '5':
            launch_msp_dashboard()
            input(f"{Colors.CYAN}Press Enter to continue...{Colors.END}")
        elif choice == '6':
            launch_stakeholder_portal()
            input(f"{Colors.CYAN}Press Enter to continue...{Colors.END}")
        elif choice == '7':
            launch_conflict_tool()
            input(f"{Colors.CYAN}Press Enter to continue...{Colors.END}")
        elif choice == '8':
            fetch_live_data()
            input(f"{Colors.CYAN}Press Enter to continue...{Colors.END}")
        elif choice == 'A':
            launch_all()
            input(f"{Colors.CYAN}Press Enter to continue...{Colors.END}")
        elif choice == 'R':
            regenerate_all()
            input(f"{Colors.CYAN}Press Enter to continue...{Colors.END}")
        elif choice == 'S':
            show_status()
            input(f"{Colors.CYAN}Press Enter to continue...{Colors.END}")
        elif choice == 'H':
            show_help()
            input(f"{Colors.CYAN}Press Enter to continue...{Colors.END}")
        elif choice == 'Q':
            print(f"\n{Colors.GREEN}👋 Thank you for using Ocean DataViz Challenge!{Colors.END}")
            print(f"{Colors.CYAN}   Session ended.{Colors.END}\n")
            sys.exit(0)
        else:
            print(f"{Colors.RED}❌ Invalid choice: {choice}{Colors.END}")
            print(f"   Please enter 1-8, A, R, S, H, or Q")
            input(f"{Colors.CYAN}Press Enter to continue...{Colors.END}")

# ============================================
# INITIAL SETUP
# ============================================

def initial_setup():
    """Perform initial setup checks"""
    print(f"\n{Colors.CYAN}🔧 Initializing system...{Colors.END}")
    
    if not os.path.exists('images'):
        os.makedirs('images', exist_ok=True)
        print(f"{Colors.YELLOW}   Created 'images' directory{Colors.END}")
    
    if not os.path.exists('cache'):
        os.makedirs('cache', exist_ok=True)
        print(f"{Colors.GREEN}   Created 'cache' directory{Colors.END}")
    
    if not check_required_files():
        print(f"{Colors.RED}   Missing required files. Please ensure all scripts are present.{Colors.END}")
        return False
    
    check_html_files()
    
    print(f"{Colors.GREEN}✅ System ready!{Colors.END}")
    return True

# ============================================
# ENTRY POINT
# ============================================

def main():
    """Main entry point"""
    try:
        if sys.version_info < (3, 9):
            print(f"{Colors.RED}❌ Python 3.9+ required. You have {sys.version}{Colors.END}")
            sys.exit(1)
        
        if not initial_setup():
            sys.exit(1)
        
        main_menu()
        
    except KeyboardInterrupt:
        print(f"\n{Colors.GREEN}👋 Session ended.{Colors.END}")
        sys.exit(0)
    except Exception as e:
        print(f"{Colors.RED}❌ Error: {e}{Colors.END}")
        sys.exit(1)

if __name__ == "__main__":
    main()