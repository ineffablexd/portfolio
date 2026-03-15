def generate_apps_page():
    full_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>APPS Portfolio | Ineffable</title>
    <!-- Icons -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <!-- Google Fonts -->
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&family=Inter:wght@400;500;600;700;900&display=swap" rel="stylesheet">
    <!-- Styles -->
    <link rel="stylesheet" href="index.css">
    <style>
        :root {{
            --accent-orange: #FF5733;
            --bg-dark: #0a0a0a;
            --card-bg: rgba(255, 255, 255, 0.03);
            --card-border: rgba(255, 255, 255, 0.08);
            --font-heading: 'Plus Jakarta Sans', sans-serif;
            --font-body: 'Inter', sans-serif;
        }}

        body {{
            background-color: var(--bg-dark);
            font-family: var(--font-body);
            color: #fff;
            overflow-x: hidden;
        }}

        .apps-container {{
            max-width: 1300px;
            margin: 0 auto;
            padding: 140px 20px 100px;
        }}

        .bento-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(380px, 1fr));
            grid-auto-rows: min-content;
            gap: 24px;
        }}

        .app-card {{
            background: var(--card-bg);
            border: 1px solid var(--card-border);
            border-radius: 32px;
            padding: 40px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            transition: all 0.5s cubic-bezier(0.23, 1, 0.32, 1);
            position: relative;
            overflow: hidden;
            min-height: 400px;
            backdrop-filter: blur(10px);
        }}

        .app-card:hover {{
            background: rgba(255, 255, 255, 0.05);
            border-color: rgba(255, 255, 255, 0.2);
            transform: translateY(-10px);
            box-shadow: 0 30px 60px rgba(0,0,0,0.5);
        }}

        /* Bento variations */
        .app-card.wide {{
            grid-column: span 2;
        }}

        .app-card.tall {{
            grid-row: span 2;
        }}

        .app-icon-wrapper {{
            width: 70px;
            height: 70px;
            background: var(--accent-orange);
            border-radius: 20px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.8rem;
            color: #fff;
            margin-bottom: 30px;
            box-shadow: 0 10px 20px rgba(255, 87, 51, 0.2);
        }}

        .app-card h3 {{
            font-family: var(--font-heading);
            font-size: 2.2rem;
            font-weight: 900;
            line-height: 1.1;
            margin-bottom: 20px;
            text-transform: uppercase;
            letter-spacing: -1px;
        }}

        .app-desc {{
            color: #999;
            font-size: 1.05rem;
            line-height: 1.6;
            margin-bottom: 40px;
            display: -webkit-box;
            -webkit-line-clamp: 4;
            -webkit-box-orient: vertical;
            overflow: hidden;
        }}

        .app-footer {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-top: auto;
        }}

        .app-links-group {{
            display: flex;
            gap: 12px;
        }}

        .action-btn {{
            padding: 14px 28px;
            border-radius: 100px;
            background: #fff;
            color: #000;
            font-weight: 800;
            font-size: 0.9rem;
            text-transform: uppercase;
            text-decoration: none;
            transition: all 0.3s ease;
            display: inline-flex;
            align-items: center;
            gap: 8px;
        }}

        .action-btn.secondary {{
            background: rgba(255, 255, 255, 0.05);
            color: #fff;
            border: 1px solid rgba(255, 255, 255, 0.1);
        }}

        .action-btn:hover {{
            transform: scale(1.05);
            background: var(--accent-orange);
            color: #fff;
        }}

        /* Header section */
        .page-header {{
            margin-bottom: 80px;
            max-width: 800px;
        }}

        .page-header h1 {{
            font-family: var(--font-heading);
            font-size: 6rem;
            font-weight: 900;
            text-transform: uppercase;
            line-height: 0.9;
            margin-bottom: 30px;
            letter-spacing: -4px;
        }}

        .page-header p {{
            font-size: 1.25rem;
            color: #999;
            line-height: 1.6;
        }}

        /* Custom scrollbar for description in details */
        .modal-body::-webkit-scrollbar {{
            width: 6px;
        }}
        .modal-body::-webkit-scrollbar-thumb {{
            background: rgba(255,255,255,0.1);
            border-radius: 10px;
        }}

        /* Modal Redesign */
        .modal {{
            position: fixed;
            inset: 0;
            background: rgba(0,0,0,0.9);
            backdrop-filter: blur(20px);
            z-index: 2000;
            display: none;
            align-items: center;
            justify-content: center;
            padding: 24px;
        }}

        .modal.active {{ display: flex; }}

        .modal-content {{
            background: #111;
            border: 1px solid rgba(255,255,255,0.1);
            max-width: 1000px;
            width: 100%;
            border-radius: 40px;
            position: relative;
            padding: 60px;
            max-height: 90vh;
            overflow-y: auto;
            animation: modalSlide 0.6s cubic-bezier(0.23, 1, 0.32, 1);
        }}

        @keyframes modalSlide {{
            from {{ transform: translateY(40px); opacity: 0; }}
            to {{ transform: translateY(0); opacity: 1; }}
        }}

        .close-btn {{
            position: absolute;
            top: 40px;
            right: 40px;
            width: 50px;
            height: 50px;
            border-radius: 50%;
            background: rgba(255,255,255,0.05);
            border: 1px solid rgba(255,255,255,0.1);
            color: #fff;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            font-size: 1.2rem;
            transition: all 0.3s;
        }}

        .close-btn:hover {{
            background: var(--accent-orange);
            border-color: var(--accent-orange);
        }}

        .desc-text {{
            font-size: 1.1rem;
            line-height: 1.8;
            color: #ccc;
            white-space: pre-wrap;
        }}

        @media (max-width: 768px) {{
            .page-header h1 {{ font-size: 3.5rem; letter-spacing: -2px; }}
            .bento-grid {{ grid-template-columns: 1fr; }}
            .app-card.wide {{ grid-column: span 1; }}
            .modal-content {{ padding: 30px; border-radius: 24px; }}
        }}
    </style>
</head>
<body>

    <!-- Floating Navigation -->
    <nav class="nav-container">
        <ul class="nav-links">
            <li><a href="index.html"><i class="fas fa-home"></i></a></li>
            <li><a href="index.html#projects"><i class="fas fa-folder-open"></i></a></li>
            <li><a href="devinfo.html"><i class="fas fa-user"></i></a></li>
            <li><a href="roms.html"><i class="fas fa-microchip"></i></a></li>
            <li><a href="apps.html" class="active"><i class="fas fa-mobile-alt"></i></a></li>
        </ul>
    </nav>

    <div class="apps-container">
        <header class="page-header reveal">
            <h1>Apps <span style="color: var(--accent-orange);">Hub</span></h1>
            <p>A curated collection of my most refined and polished applications. Each project represents a commitment to performance, design, and user experience.</p>
        </header>

        <div id="loading" style="padding: 40px 0; color: #666; font-weight: 600;">LOADING ARCHIVE...</div>
        <div id="app-grid" class="bento-grid"></div>

        <footer style="margin-top: 100px; padding-top: 40px; border-top: 1px solid rgba(255,255,255,0.05); color: #444; font-size: 0.9rem; text-transform: uppercase; font-weight: 700; letter-spacing: 2px;">
            End of Archive / 2026 Ineffable
        </footer>
    </div>

    <div id="modal-container"></div>

    <script>
        const APPS_SOURCE = 'apps.json';

        async function initApps() {{
            const grid = document.getElementById('app-grid');
            const loading = document.getElementById('loading');
            const modalContainer = document.getElementById('modal-container');

            try {{
                const res = await fetch(APPS_SOURCE);
                if (!res.ok) throw new Error();
                const apps = await res.json();
                
                loading.style.display = 'none';

                apps.forEach((app, index) => {{
                    // Determine grid style
                    let gridClass = '';
                    if (index % 5 === 0) gridClass = 'wide';
                    else if (index % 7 === 0) gridClass = 'tall';

                    // Determine icon
                    let icon = 'fa-rocket';
                    const name = app.name.toLowerCase();
                    if (name.includes('hub')) icon = 'fa-compass';
                    if (name.includes('vault')) icon = 'fa-clock';
                    if (name.includes('flexify')) icon = 'fa-bolt';
                    if (name.includes('kintsugi')) icon = 'fa-icons';

                    // Card HTML
                    const card = document.createElement('div');
                    card.className = `app-card reveal ${{gridClass}}`;
                    card.style.transitionDelay = `${{(index % 10) * 0.1}}s`;
                    
                    card.innerHTML = `
                        <div class="card-content">
                            <div class="app-icon-wrapper">
                                <i class="fas ${{icon}}"></i>
                            </div>
                            <h3>${{app.name}}</h3>
                            <p class="app-desc">${{app.description.split('\\n')[0].replace(/[*_#~`]/g, '')}}</p>
                        </div>
                        <div class="app-footer">
                            <div class="app-links-group">
                                <a href="${{getDownloadLink(app)}}" target="_blank" class="action-btn">
                                    <i class="fas fa-download"></i> Get App
                                </a>
                                <button class="action-btn secondary" onclick="showDetails('${{app.id}}')">
                                    Details
                                </button>
                            </div>
                        </div>
                    `;
                    grid.appendChild(card);

                    // Modal HTML
                    const modal = document.createElement('div');
                    modal.id = `modal-${{app.id}}`;
                    modal.className = 'modal';
                    modal.innerHTML = `
                        <div class="modal-content">
                            <button class="close-btn" onclick="hideDetails('${{app.id}}')">
                                <i class="fas fa-times"></i>
                            </button>
                            <div class="app-icon-wrapper" style="margin-bottom: 30px;">
                                <i class="fas ${{icon}}"></i>
                            </div>
                            <h2 style="font-family: var(--font-heading); font-size: 3rem; font-weight: 900; margin-bottom: 20px;">${{app.name}}</h2>
                            <div class="desc-text">${{app.description}}</div>
                            
                            <div style="margin-top: 50px; display: flex; gap: 15px; flex-wrap: wrap;">
                                ${{app.links.map(l => `
                                    <a href="${{l.url}}" target="_blank" class="action-btn">
                                        <i class="fas fa-link"></i> ${{l.label}}
                                    </a>
                                `).join('')}}
                            </div>
                        </div>
                    `;
                    modalContainer.appendChild(modal);
                }});

                // Trigger reveals
                setTimeout(() => {{
                    document.querySelectorAll('.reveal').forEach(el => el.classList.add('visible'));
                }}, 100);

            }} catch (e) {{
                loading.innerText = 'FAILED TO LOAD ARCHIVE';
            }}
        }}

        function getDownloadLink(app) {{
             const keys = ['download', 'github', 'play', 'release'];
             for (const l of app.links) {{
                 if (keys.some(k => l.label.toLowerCase().includes(k))) return l.url;
             }}
             return app.links[0]?.url || '#';
        }}

        function showDetails(id) {{
            document.getElementById(`modal-${{id}}`).classList.add('active');
            document.body.style.overflow = 'hidden';
        }}

        function hideDetails(id) {{
            document.getElementById(`modal-${{id}}`).classList.remove('active');
            document.body.style.overflow = 'auto';
        }}

        initApps();
    </script>
</body>
</html>'''

    with open('/home/ineffable/ineffable/Portfolio-werbsite/apps.html', 'w') as f:
        f.write(full_html)
    print("Successfully generated Bento Hub UI for apps.html")

if __name__ == "__main__":
    generate_apps_page()
