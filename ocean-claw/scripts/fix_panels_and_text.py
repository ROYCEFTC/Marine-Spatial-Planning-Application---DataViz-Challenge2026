"""Fix all 3 ocean portfolio generators:
  1. Add collapse/minimize buttons to main info panels
  2. Fix blue ocean chat drag (use header as handle like white)
  3. Fix blue ocean minimize button 'this' reference
"""
import re

def add_panel_controls(css_section, html_section, js_section):
    """Add collapse/minimize header to ui-panel, stats-dashboard, legend-panel"""
    
    # ====== CSS changes: add header-bar styles ======
    header_css = """
        .panel-header {{
            display: flex; justify-content: space-between; align-items: center;
            cursor: move; padding: 0 0 8px 0; margin-bottom: 8px;
            border-bottom: 1px solid rgba(255,255,255,0.1);
        }}
        .panel-header h1, .panel-header h4, .panel-header .stat-header {{
            margin: 0; padding: 0; border: none; 
        }}
        .panel-controls {{
            display: flex; gap: 6px; align-items: center;
        }}
        .panel-ctrl-btn {{
            background: rgba(255,255,255,0.1); border: none; 
            color: rgba(255,255,255,0.6); cursor: pointer;
            width: 22px; height: 22px; border-radius: 4px;
            font-size: 14px; line-height: 22px; text-align: center;
            transition: all 0.2s;
        }}
        .panel-ctrl-btn:hover {{ background: rgba(255,255,255,0.2); color: white; }}
        .panel-body {{ transition: all 0.3s ease; overflow: hidden; }}
    """
    
    # Insert after the last main style or in a logical spot
    # Find position to insert CSS (before .pro-tooltip or similar)
    
    # ====== HTML changes: wrap panel content ======
    
    # ====== JS changes: add toggle functions ======
    
    return css_section, html_section, js_section


def fix_file(filepath):
    c = open(filepath, encoding="utf-8").read()
    changes = []
    
    # === FIX 1: Add panel headers with collapse/minimize to ui-panel, stats-dashboard, legend-panel ===
    
    # Add CSS for panel controls
    panel_ctrl_css = '''
        .panel-header {{
            display: flex; justify-content: space-between; align-items: center;
            cursor: move; margin-bottom: 6px;
        }}
        .panel-header .panel-title {{ margin: 0; font-size: inherit; color: inherit; }}
        .panel-ctrl-btn {{
            background: rgba(255,255,255,0.08); border: none;
            color: rgba(255,255,255,0.5); cursor: pointer;
            width: 20px; height: 20px; border-radius: 3px;
            font-size: 12px; line-height: 20px; text-align: center;
            transition: all 0.2s; margin-left: 4px;
        }}
        .panel-ctrl-btn:hover {{ background: rgba(255,255,255,0.2); color: white; }}
'''
    # Insert before .pro-tooltip or end of CSS
    for marker in ['.pro-tooltip', '.speak-btn', '@keyframes blink']:
        idx = c.find(marker)
        if idx >= 0:
            c = c[:idx] + panel_ctrl_css + '\n        ' + c[idx:]
            changes.append(f"CSS panel controls before {marker}")
            break
    
    # Add panel header and body wrappers to ui-panel
    ui_panel_patterns = [
        # Green ocean ui-panel
        ('<div id="ui-panel" class="ui-panel glass-panel">\n        <h1>🌿 Green Ocean Portfolio</h1>\n        <div class="subtitle">',
         '<div id="ui-panel" class="ui-panel glass-panel">\n        <div class="panel-header">\n            <div class="panel-title">Green Ocean</div>\n            <div>\n                <button class="panel-ctrl-btn" onclick="this.parentElement.parentElement.parentElement.querySelector(\'.panel-body\').style.display=this.parentElement.parentElement.parentElement.querySelector(\'.panel-body\').style.display==\'none\'?\'block\':\'none\'">−</button>\n            </div>\n        </div>\n        <div class="panel-body">\n        <h1>🌿 Green Ocean Portfolio</h1>\n        <div class="subtitle">'),
        # Blue ocean ui-panel 
        ('<div id="ui-panel" class="ui-panel glass-panel">\n        <h1>💧 Blue Ocean Portfolio</h1>\n        <div class="subtitle">',
         '<div id="ui-panel" class="ui-panel glass-panel">\n        <div class="panel-header">\n            <div class="panel-title">Blue Ocean</div>\n            <div>\n                <button class="panel-ctrl-btn" onclick="var b=this.parentElement.parentElement.parentElement.querySelector(\'.panel-body\');b.style.display=b.style.display==\'none\'?\'block\':\'none\'">−</button>\n            </div>\n        </div>\n        <div class="panel-body">\n        <h1>💧 Blue Ocean Portfolio</h1>\n        <div class="subtitle">'),
        # White ocean ui-panel
        ('<div id="ui-panel" class="ui-panel glass-panel">\n        <h1>🤍 White Ocean Portfolio</h1>\n        <div class="subtitle">',
         '<div id="ui-panel" class="ui-panel glass-panel">\n        <div class="panel-header">\n            <div class="panel-title">White Ocean</div>\n            <div>\n                <button class="panel-ctrl-btn" onclick="var b=this.parentElement.parentElement.parentElement.querySelector(\'.panel-body\');b.style.display=b.style.display==\'none\'?\'block\':\'none\'">−</button>\n            </div>\n        </div>\n        <div class="panel-body">\n        <h1>🤍 White Ocean Portfolio</h1>\n        <div class="subtitle">'),
    ]
    
    for old, new in ui_panel_patterns:
        if old in c:
            c = c.replace(old, new)
            changes.append(f"ui-panel header added")
            break
    
    # Close panel-body before legend-panel or stats-dashboard starts
    # Find the closing of ui-panel: </div> before stats-dashboard or legend-panel
    for close_marker in ['<div id="stats-dashboard"', '<div id="legend-panel"']:
        idx = c.find(close_marker)
        if idx >= 0:
            # Find preceding </div> (closing ui-panel)
            prev_div = c.rfind('</div>', idx - 100, idx)
            if prev_div >= 0:
                # Add </div> before the close marker to close panel-body
                if 'panel-body' in c[prev_div-20:prev_div]:
                    continue  # already has it
                c = c[:idx] + '        </div>\n    ' + c[idx:]
                changes.append(f"panel-body closed before {close_marker.split('"')[1]}")
            break
    
    # Add panel header to stats-dashboard
    stat_patterns = [
        ('<div id="stats-dashboard" class="stats-dashboard glass-panel">\n        <div class="stat-header">📊 Ocean Statistics</div>',
         '<div id="stats-dashboard" class="stats-dashboard glass-panel">\n        <div class="panel-header">\n            <div class="panel-title" style="font-weight:bold;font-size:13px;">📊 Statistics</div>\n            <div>\n                <button class="panel-ctrl-btn" onclick="var b=this.parentElement.parentElement.parentElement.querySelector(\'.panel-body\');b.style.display=b.style.display==\'none\'?\'block\':\'none\'">−</button>\n            </div>\n        </div>\n        <div class="panel-body">\n        <div class="stat-header">📊 Ocean Statistics</div>'),
    ]
    for old, new in stat_patterns:
        if old in c:
            c = c.replace(old, new)
            changes.append(f"stats-dashboard header added")
            break
    
    # Close stats-dashboard panel-body before legend-panel
    for close_marker in ['<div id="legend-panel"', '<div id="chat-icon"']:
        idx = c.find(close_marker)
        if idx >= 0:
            # Find preceding </div> that closes stats-dashboard
            prev_div = c.rfind('</div>', idx - 100, idx)
            if prev_div >= 0:
                context = c[prev_div-30:prev_div+30]
                if 'panel-body' not in context:
                    c = c[:idx] + '        </div>\n    ' + c[idx:]
                    changes.append(f"stats body closed before {close_marker.split('"')[1]}")
            break
    
    # Add panel header to legend-panel
    legend_patterns = [
        ('<div id="legend-panel" class="legend-panel glass-panel">\n        <div class="legend-title">',
         '<div id="legend-panel" class="legend-panel glass-panel">\n        <div class="panel-header">\n            <div class="panel-title" style="font-weight:bold;font-size:12px;">Legend</div>\n            <div>\n                <button class="panel-ctrl-btn" onclick="var b=this.parentElement.parentElement.parentElement.querySelector(\'.panel-body\');b.style.display=b.style.display==\'none\'?\'block\':\'none\'">−</button>\n            </div>\n        </div>\n        <div class="panel-body">\n        <div class="legend-title">'),
    ]
    for old, new in legend_patterns:
        if old in c:
            c = c.replace(old, new)
            changes.append(f"legend-panel header added")
            break
    
    # Close legend panel-body before chat-icon
    idx = c.find('<div id="chat-icon"')
    if idx >= 0:
        prev_div = c.rfind('</div>', idx - 100, idx)
        if prev_div >= 0:
            context = c[prev_div-30:prev_div+30]
            if 'panel-body' not in context:
                c = c[:idx] + '        </div>\n    ' + c[idx:]
                changes.append("legend body closed before chat-icon")
    
    # === FIX 2: Blue ocean specific - fix chat drag to use header as handle ===
    if 'blue_ocean' in filepath:
        old_drag = "makeDraggable(chatPanel);"
        new_drag = "makeDraggable(chatPanel, document.getElementById('ai-header'));"
        if old_drag in c:
            c = c.replace(old_drag, new_drag)
            changes.append("blue: chat drag now uses header handle")
        
        # Fix minimize button 'this' reference in blue
        old_min = "document.getElementById('ai-minimize').onclick = () => {{ const area = document.getElementById('ai-c"
        # Get the full line
        idx = c.find(old_min)
        if idx >= 0:
            line_end = c.find('\n', idx)
            old_line = c[idx:line_end]
            new_line = old_line.replace("this.innerHTML", "document.getElementById('ai-minimize').innerHTML")
            c = c[:idx] + new_line + c[line_end:]
            changes.append("blue: fixed minimize 'this' reference")
        
        # Also fix blue makeDraggable to exclude input from dragging
        old_mousedown = "if (e.target.closest('.pro-btn') || e.target.closest('button') || e.target.closest('.ai-send') || e.target.closest('.ai-mic')) return;"
        new_mousedown = "if (e.target.closest('.pro-btn') || e.target.closest('button') || e.target.closest('.ai-send') || e.target.closest('.ai-mic') || e.target.closest('.ai-input') || e.target.closest('.panel-ctrl-btn')) return;"
        if old_mousedown in c:
            c = c.replace(old_mousedown, new_mousedown)
            changes.append("blue: input/ctrl-btn excluded from drag")
    
    # === FIX 3: All generators - add collapse/minimize to makeDraggable exclusion ===
    # Also update green and white's makeDraggable to exclude the panel-ctrl-btn
    for old_btn in ["if (e.target.closest('.pro-btn') || e.target.closest('button')) return;",
                    "if (e.target.closest('.pro-btn') || e.target.closest('button') || e.target.closest('.ai-send') || e.target.closest('.ai-mic')) return;"]:
        if old_btn in c and '.panel-ctrl-btn' not in old_btn:
            new_btn = old_btn.replace("return;", " || e.target.closest('.panel-ctrl-btn') || e.target.closest('.ai-input') || e.target.closest('input') || e.target.closest('select')) return;")
            c = c.replace(old_btn, new_btn)
            changes.append("excluded panel-ctrl-btn/input from drag")
    
    open(filepath, "w", encoding="utf-8").write(c)
    print(f"{filepath}: {len(changes)} changes - {', '.join(changes)}")


for fn in ['green_ocean.py', 'blue_ocean.py', 'white_ocean.py']:
    fix_file(fn)
