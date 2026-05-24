#!/usr/bin/env python3
"""
Ocean DataViz Challenge - Master Launcher
Run all three portfolios from one place
"""

import subprocess
import sys
import os
import webbrowser
from datetime import datetime

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    print("""
    ╔══════════════════════════════════════════════════════════════════════╗
    ║         🌊 OCEAN DATAVIZ CHALLENGE - MASTER CONTROL PANEL           ║
    ║                                                                      ║
    ║         Three Portfolios: Green | Blue | White Ocean                 ║
    ║         AI Assistant: Nirvana AI (Little Girl Voice)                ║
    ║         Data Source: Copernicus Marine Service                       ║
    ╚══════════════════════════════════════════════════════════════════════╝
    """)

def check_files():
    """Check if all required files exist"""
    required = ['green_ocean_complete.html', 'blue_ocean_complete.html', 'white_ocean_complete.html']
    missing = [f for f in required if not os.path.exists(f)]
    
    if missing:
        print("\n⚠️ Warning: Some HTML files are missing:")
        for f in missing:
            print(f"   • {f}")
        print("\n💡 Run the corresponding Python script to generate them:")
        for f in missing:
            print(f"   python {f.replace('_complete.html', '.py')}")
        return False
    return True

def launch_green():
    print("\n🌿 Launching Green Ocean Portfolio...")
    if os.path.exists('green_ocean_complete.html'):
        webbrowser.open('green_ocean_complete.html')
        print("   ✅ Green Ocean opened in browser")
    else:
        print("   ❌ File not found. Run: python green_ocean.py first")

def launch_blue():
    print("\n💧 Launching Blue Ocean Portfolio...")
    if os.path.exists('blue_ocean_complete.html'):
        webbrowser.open('blue_ocean_complete.html')
        print("   ✅ Blue Ocean opened in browser")
    else:
        print("   ❌ File not found. Run: python blue_ocean.py first")

def launch_white():
    print("\n⚪ Launching White Ocean Portfolio...")
    if os.path.exists('white_ocean_complete.html'):
        webbrowser.open('white_ocean_complete.html')
        print("   ✅ White Ocean opened in browser")
    else:
        print("   ❌ File not found. Run: python white_ocean.py first")

def launch_welcome():
    print("\n🏠 Launching Welcome Screen...")
    if os.path.exists('welcome_screen.html'):
        webbrowser.open('welcome_screen.html')
        print("   ✅ Welcome screen opened in browser")
    else:
        print("   ❌ File not found. Run: python welcome_screen.py first")

def fetch_live_data():
    print("\n🛰️ Fetching live Copernicus data...")
    try:
        subprocess.run([sys.executable, 'fetch_realtime_data.py'], check=True)
        print("   ✅ Data fetch complete")
    except subprocess.CalledProcessError:
        print("   ⚠️ Error fetching data. Check your connection and credentials")
    except FileNotFoundError:
        print("   ❌ fetch_realtime_data.py not found")

def regenerate_html():
    """Regenerate all HTML files from source"""
    print("\n🔄 Regenerating all portfolio HTML files...")
    
    files = [
        ('green_ocean.py', '🌿 Green Ocean'),
        ('blue_ocean.py', '💧 Blue Ocean'),
        ('white_ocean.py', '⚪ White Ocean'),
        ('welcome_screen.py', '🏠 Welcome Screen')
    ]
    
    for filename, name in files:
        if os.path.exists(filename):
            print(f"   Generating {name}...")
            try:
                subprocess.run([sys.executable, filename], timeout=30)
                print(f"   ✅ {name} complete")
            except subprocess.TimeoutExpired:
                print(f"   ⚠️ {name} timed out")
            except Exception as e:
                print(f"   ❌ {name} error: {e}")
        else:
            print(f"   ⚠️ {filename} not found")

def show_status():
    """Show current status of all files"""
    print("\n📊 Current Status:")
    print("-" * 40)
    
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
            print(f"   ❌ {name}: Missing")

def show_help():
    print("""
    📖 HELP - Available Commands
    
    PORTFOLIO LAUNCHING:
       1 - Launch Green Ocean (Nutrients)
       2 - Launch Blue Ocean (Temperature/Salinity)
       3 - Launch White Ocean (Services)
       4 - Launch Welcome Screen (Menu)
    
    MAINTENANCE:
       f - Fetch live Copernicus data
       r - Regenerate all HTML files
       s - Show file status
       h - Show this help
       q - Quit
    
    KEYBOARD SHORTCUTS (in welcome screen):
       1, 2, 3 - Launch portfolios directly
    """)

def main():
    while True:
        clear_screen()
        print_banner()
        
        # Check initial status
        check_files()
        
        print("\n" + "="*60)
        print("📋 MAIN MENU")
        print("="*60)
        print("   🌿 1. Launch Green Ocean Portfolio")
        print("   💧 2. Launch Blue Ocean Portfolio")
        print("   ⚪ 3. Launch White Ocean Portfolio")
        print("   🏠 4. Launch Welcome Screen")
        print("-" * 40)
        print("   🛰️ f. Fetch Live Copernicus Data")
        print("   🔄 r. Regenerate All HTML Files")
        print("   📊 s. Show File Status")
        print("   📖 h. Help")
        print("   ❌ q. Exit")
        print("="*60)
        
        choice = input("\n👉 Enter your choice: ").strip().lower()
        
        if choice == '1' or choice == 'green':
            launch_green()
        elif choice == '2' or choice == 'blue':
            launch_blue()
        elif choice == '3' or choice == 'white':
            launch_white()
        elif choice == '4' or choice == 'welcome':
            launch_welcome()
        elif choice == 'f':
            fetch_live_data()
        elif choice == 'r':
            regenerate_html()
        elif choice == 's':
            show_status()
            input("\nPress Enter to continue...")
        elif choice == 'h':
            show_help()
            input("\nPress Enter to continue...")
        elif choice == 'q' or choice == 'exit':
            print("\n👋 Thank you for using Ocean DataViz Challenge!")
            print("   Goodbye!\n")
            break
        else:
            print(f"\n❌ Invalid choice: '{choice}'")
            print("   Please enter 1, 2, 3, 4, f, r, s, h, or q")
            input("\nPress Enter to continue...")
        
        if choice in ['1', '2', '3', '4']:
            input("\nPress Enter to return to menu...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        input("\nPress Enter to exit...")