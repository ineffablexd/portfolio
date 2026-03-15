import json

def generate_rom_page():
    with open('/home/ineffable/ineffable/Portfolio-werbsite/rom_data.json', 'r') as f:
        roms = json.load(f)

    # Categories
    categories = {
        "BEAST ROMS ⚡": [],
        "ANDROID 15": [],
        "ANDROID 14": [],
        "ANDROID 13": [],
        "LEGACY / OTHERS": []
    }

    for rom in roms:
        name = rom['name']
        version = rom['android_version']
        
        # Determine category
        is_beast = False
        if "arrow" in name.lower() and "eol" in name.lower() and "2.1" in name.lower(): is_beast = True
        if "lineage" in name.lower() and "exp" in name.lower(): is_beast = True
        if "crdroid" in name.lower() and "eol" in name.lower() and "2.0" in name.lower(): is_beast = True
        
        if is_beast:
            categories["BEAST ROMS ⚡"].append(rom)
        elif "15" in version:
            categories["ANDROID 15"].append(rom)
        elif "14" in version:
            categories["ANDROID 14"].append(rom)
        elif "13" in version:
            categories["ANDROID 13"].append(rom)
        else:
            categories["LEGACY / OTHERS"].append(rom)

    html_sections = ""
    modals = ""

    for cat_name, cat_roms in categories.items():
        if not cat_roms: continue
        
        html_sections += f'''
            <section class="reveal" style="margin-top: 80px;">
                <h2 style="font-size: 2.2rem; font-weight: 800; color: var(--accent-orange); margin-bottom: 30px; border-left: 5px solid var(--accent-orange); padding-left: 20px; font-family: monospace; letter-spacing: -1px;">
                    {cat_name}
                </h2>
                <div class="terminal-grid">
        '''
        
        for rom in cat_roms:
            rid = rom['id']
            name = rom['name']
            version = rom['android_version']
            date = rom['build_date']
            maint = rom['maintainer']
            
            dl_link = "#"
            ss_link = rom.get('screenshots', '#')
            for l in rom['links']:
                if any(k in l['label'].lower() for k in ['download', 'vanilla', 'gapps', 'rom']):
                    dl_link = l['url']
                    break

            modal_id = f"modal-{rid}"
            
            html_sections += f'''
                    <!-- Post ID: {rid} -->
                    <div class="terminal-card">
                        <div class="terminal-header">
                            <div class="dot red"></div>
                            <div class="dot yellow"></div>
                            <div class="dot green"></div>
                            <span style="margin-left: auto; font-size: 0.75rem; color: #777; font-family: monospace; font-weight: bold;">PID:{rid}</span>
                        </div>
                        <div class="terminal-body">
                            <span class="cmd">ineffable@rm6785:~$ info --id {rid}</span>
                            <div class="sep">--- [ {name.upper()} ] ---</div>
                            <div class="info-row"><span class="label">OS_V:</span> Android {version}</div>
                            <div class="info-row"><span class="label">DATE:</span> {date}</div>
                            <div class="info-row"><span class="label">MAINT:</span> {maint}</div>
                            <div style="margin-top: 20px; display: flex; gap: 12px; flex-wrap: wrap;">
                                <a href="{dl_link}" class="terminal-btn"><i class="fas fa-download"></i> DOWNLOAD</a>
                                <a href="{ss_link}" class="terminal-btn"><i class="fas fa-image"></i> PREVIEW</a>
                                <button class="terminal-btn" onclick="openModal(\'{modal_id}\')"><i class="fas fa-list-ul"></i> CHANGELOG</button>
                            </div>
                        </div>
                    </div>
            '''

            content = (rom['changelog'] + "\n\n" + rom['notes']).strip()
            if not content: content = "No detailed changelog provided for this build."
            
            modals += f'''
    <div id="{modal_id}" class="modal">
        <div class="modal-content">
            <div class="terminal-header" style="margin: -40px -40px 30px -40px; border-radius: 12px 12px 0 0;">
                <div class="dot red"></div><div class="dot yellow"></div><div class="dot green"></div>
                <span style="margin-left: 20px; font-family: monospace; font-size: 0.9rem; color: #aaa;">changelog_viewer.sh --target "{name}"</span>
                <button class="close-modal" onclick="closeModal(\'{modal_id}\')" style="margin-left: auto; position: static; background: transparent; font-size: 1.5rem; height: auto; width: auto; color: #555;">&times;</button>
            </div>
            <h2 style="margin-bottom: 25px; font-family: monospace; color: var(--accent-orange); font-size: 1.8rem; letter-spacing: -1px;">{name.upper()} LOGS</h2>
            <div class="modal-body">
                <pre>{content}</pre>
            </div>
        </div>
    </div>
            '''
            
        html_sections += "</div></section>"

    # Final HTML template
    full_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ROMS Archive | Ineffable</title>
    <!-- Icons -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <!-- Styles -->
    <link rel="stylesheet" href="index.css">
    <style>
        :root {{
            --accent-orange: #ff7b00;
            --accent-lime: #b5e61d;
            --bg-darker: #0a0a0a;
            --border-color: rgba(255, 255, 255, 0.08);
            --text-dim: #999;
        }}

        body {{
            background-color: var(--bg-darker);
        }}

        .terminal-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(340px, 1fr));
            gap: 25px;
        }}

        .terminal-card {{
            background: #111;
            border-radius: 12px;
            overflow: hidden;
            border: 1px solid var(--border-color);
            font-family: 'Courier New', Courier, monospace;
            transition: all 0.4s cubic-bezier(0.165, 0.84, 0.44, 1);
            position: relative;
        }}

        .terminal-card:hover {{
            border-color: var(--accent-orange);
            transform: translateY(-8px);
            box-shadow: 0 15px 35px rgba(0,0,0,0.5), 0 0 20px rgba(255, 123, 0, 0.1);
        }}

        .terminal-header {{
            background: #1a1a1a;
            padding: 12px 15px;
            display: flex;
            align-items: center;
            gap: 8px;
            border-bottom: 1px solid var(--border-color);
        }}

        .dot {{ width: 10px; height: 10px; border-radius: 50%; opacity: 0.8; }}
        .red {{ background: #ff5f56; }}
        .yellow {{ background: #ffbd2e; }}
        .green {{ background: #27c93f; }}

        .terminal-body {{
            padding: 24px;
            color: #ececec;
            font-size: 0.9rem;
            line-height: 1.6;
        }}

        .terminal-body .cmd {{ color: var(--accent-orange); font-weight: 700; display: block; margin-bottom: 5px; opacity: 0.9; }}
        .terminal-body .sep {{ color: #333; margin: 12px 0; border-bottom: 1px dashed #222; padding-bottom: 8px; font-weight: bold; letter-spacing: 2px; }}
        .terminal-body .label {{ color: var(--accent-lime); font-weight: bold; margin-right: 8px; }}
        .info-row {{ margin-bottom: 4px; border-left: 2px solid transparent; transition: 0.3s; }}
        .info-row:hover {{ border-left-color: var(--accent-lime); padding-left: 8px; color: #fff; }}

        .terminal-btn {{
            background: rgba(255, 255, 255, 0.04);
            border: 1px solid var(--border-color);
            color: #ddd;
            padding: 8px 16px;
            font-size: 0.75rem;
            border-radius: 6px;
            cursor: pointer;
            text-decoration: none;
            text-transform: uppercase;
            font-weight: 800;
            transition: all 0.3s;
            display: inline-flex;
            align-items: center;
            gap: 8px;
        }}

        .terminal-btn:hover {{
            background: var(--accent-orange);
            color: #000;
            border-color: var(--accent-orange);
            transform: scale(1.05);
        }}

        /* Modal Styles */
        .modal {{
            position: fixed;
            inset: 0;
            background: rgba(0,0,0,0.95);
            z-index: 1000;
            display: none;
            align-items: center;
            justify-content: center;
            backdrop-filter: blur(15px);
            padding: 20px;
        }}

        .modal.active {{ display: flex; }}

        .modal-content {{
            background: #0f0f0f;
            border: 1px solid rgba(255,255,255,0.1);
            border-radius: 16px;
            max-width: 850px;
            width: 100%;
            max-height: 90vh;
            overflow: hidden;
            display: flex;
            flex-direction: column;
            position: relative;
            padding: 40px;
            box-shadow: 0 30px 60px rgba(0,0,0,0.8);
        }}

        .modal-body {{
            overflow-y: auto;
            flex-grow: 1;
            padding-right: 10px;
        }}

        .modal-body pre {{
            white-space: pre-wrap;
            color: #ccc;
            line-height: 1.8;
            font-size: 0.95rem;
            background: rgba(0,0,0,0.4);
            padding: 25px;
            border-radius: 12px;
            border: 1px solid rgba(255,255,255,0.05);
            font-family: 'Fira Code', 'Courier New', monospace;
        }}

        /* Custom Header Styles */
        .header-spec-card {{
            background: rgba(255,255,255,0.03);
            border: 1px solid var(--border-color);
            border-radius: 16px;
            padding: 30px;
            margin-top: 40px;
            max-width: 800px;
            font-family: monospace;
        }}

        .spec-line {{ margin-bottom: 10px; display: flex; align-items: flex-start; gap: 10px; }}
        .spec-line i {{ color: var(--accent-orange); margin-top: 4px; }}
        .spec-tag {{ background: #222; color: var(--accent-lime); padding: 2px 8px; border-radius: 4px; font-size: 0.8rem; font-weight: bold; border: 1px solid #333; }}

        /* Scrollbar */
        ::-webkit-scrollbar {{ width: 8px; }}
        ::-webkit-scrollbar-track {{ background: transparent; }}
        ::-webkit-scrollbar-thumb {{ background: #333; border-radius: 10px; transition: 0.3s; }}
        ::-webkit-scrollbar-thumb:hover {{ background: var(--accent-orange); }}
    </style>
</head>
<body>

    <!-- Floating Navigation -->
    <nav class="nav-container">
        <ul class="nav-links">
            <li><a href="index.html"><i class="fas fa-home"></i></a></li>
            <li><a href="index.html#projects"><i class="fas fa-folder-open"></i></a></li>
            <li><a href="devinfo.html"><i class="fas fa-user"></i></a></li>
            <li><a href="roms.html" class="active"><i class="fas fa-microchip"></i></a></li>
            <li><a href="apps.html"><i class="fas fa-mobile-alt"></i></a></li>
        </ul>
    </nav>

    <main>
        <div class="content-area" style="width: 100%; max-width: 1300px; margin: 0 auto; padding: 120px 20px;">
            <section class="reveal">
                <h1 style="font-size: clamp(3rem, 10vw, 6rem); font-weight: 900; line-height: 0.8; margin-bottom: 30px; letter-spacing: -3px; text-transform: uppercase;">
                    ROM <span style="color: var(--accent-orange);">DATABASE</span>
                </h1>
                
                <div class="header-spec-card">
                    <div class="spec-line" style="font-size: 1.2rem; color: #fff; font-weight: bold; margin-bottom: 15px;">
                        <i class="fas fa-code-branch"></i> Custom ROMs for RM6785
                    </div>
                    <div class="spec-line">
                        <i class="fas fa-microchip"></i> <span>Dedicated to <strong>4GB RAM</strong> users. Minimal & optimized for peak performance.</span>
                    </div>
                    <div class="spec-line">
                        <i class="fas fa-mobile-alt"></i> 
                        <div style="display: flex; flex-wrap: wrap; gap: 8px;">
                            <span class="spec-tag">Realme 6 / 6i / 6s</span>
                            <span class="spec-tag">Realme 7</span>
                            <span class="spec-tag">Narzo 20 Pro</span>
                            <span class="spec-tag">Narzo 30 4G</span>
                        </div>
                    </div>
                    <div class="spec-line" style="margin-top: 20px; color: var(--text-dim); font-size: 0.85rem;">
                        > Found {len(roms)} release(s) in local registry... Ready for deployment.
                    </div>
                </div>
            </section>

            {html_sections}

            <footer style="text-align: center; padding: 120px 0; color: var(--text-dim); font-size: 0.9rem; font-family: monospace;">
                <div style="margin-bottom: 10px; color: #444;">----------------------------------</div>
                [ END OF LOGS ] &bull; &copy; 2026 Ineffable &bull; RM6785 Builds
            </footer>
        </div>
    </main>

    <!-- Modals -->
    {modals}

    <script>
        function openModal(id) {{
            const m = document.getElementById(id);
            m.classList.add('active');
            document.body.style.overflow = 'hidden';
            // Animation for modal content
            m.querySelector('.modal-content').style.animation = 'modalAppear 0.4s cubic-bezier(0.165, 0.84, 0.44, 1)';
        }}

        function closeModal(id) {{
            document.getElementById(id).classList.remove('active');
            document.body.style.overflow = 'auto';
        }}

        window.onclick = function(event) {{
            if (event.target.classList.contains('modal')) {{
                event.target.classList.remove('active');
                document.body.style.overflow = 'auto';
            }}
        }}
    </script>
    <style>
        @keyframes modalAppear {{
            from {{ transform: scale(0.9) translateY(40px); opacity: 0; }}
            to {{ transform: scale(1) translateY(0); opacity: 1; }}
        }}
    </style>
    <script src="main.js"></script>
</body>
</html>'''

    with open('/home/ineffable/ineffable/Portfolio-werbsite/roms.html', 'w') as f:
        f.write(full_html)
    print(f"Successfully generated roms.html with enhanced UI and spec info.")

if __name__ == "__main__":
    generate_rom_page()
