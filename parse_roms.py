import re
import json

def parse_telegram_posts(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    posts = content.split('-------------------------')
    rom_data = []

    for post in posts:
        if not post.strip():
            continue
        
        # Extract ID
        id_match = re.search(r'ID:\s*(\d+)', post)
        post_id = id_match.group(1) if id_match else "N/A"

        rom_keywords = ['MistOS', 'LineageOS', 'crDroid', 'CrdroidOs', 'Voltage OS', 'ArrowOs', 'Arrow OS', 'Miku UI', 'Spark OS', 'VoltageOS', 'SuperiorOS', 'StyxOS', 'Matrixx', 'Project Blaze', 'RiceDroid']
        rom_name = None
        
        # Try finding specific title line first for better naming
        # e.g. 📱 LineageOS 22.1 for ...
        title_line = re.search(r'(?:📱|#)\s*([a-zA-Z0-9\s.]+?)\s*(?:Version|for|Android)', post)
        if title_line:
            rom_name = title_line.group(1).strip()
        else:
            # Fallback to keyword search
            for kw in rom_keywords:
                if kw.lower() in post.lower():
                    rom_name = kw
                    break
        
        if rom_name:
            if "trans" in rom_name.lower() or "ineffable-hub" in rom_name.lower():
                continue # Skip tool/hub posts
                
            # Clean up rom name
            rom_name = re.sub(r'#.*', '', rom_name).strip()
            if 'Crdroid' in rom_name or 'crDroid' in rom_name: rom_name = 'crDroid'
            if 'Lineage' in rom_name: rom_name = 'LineageOS'
            if 'Voltage' in rom_name: rom_name = 'VoltageOS'
            if 'Arrow' in rom_name: rom_name = 'ArrowOS'

            # Try to get specific version info from post
            full_name_match = re.search(r'([a-zA-Z0-9\s.]+?)\s*(?:for|Version|build)', post, re.I)
            if full_name_match:
                candidate = full_name_match.group(1).strip()
                if any(kw.lower() in candidate.lower() for kw in rom_keywords):
                    rom_name = candidate

            # Basic info extraction
            android_version = re.search(r'Android version:\s*([\d.]+)', post, re.I)
            if not android_version:
                android_version = re.search(r'Android\s*([\d.]+)', post, re.I)
            
            android_v_val = android_version.group(1) if android_version else "N/A"
                
            build_date = re.search(r'Build date:\s*([^\n]+)', post, re.I)
            if not build_date:
                build_date = re.search(r'🗓\s*Build date:\s*([^\n]+)', post)
            
            build_date_val = build_date.group(1).strip() if build_date else "N/A"
                
            maintainer = re.search(r'Maintainer:\s*([^\n]+)', post, re.I)
            if not maintainer:
                maintainer = re.search(r'👤\s*Maintainer:\s*([^\n]+)', post)
            
            maint_val = maintainer.group(1).strip() if maintainer else "N/A"
            
            # Download links - MUST HAVE AT LEAST ONE DOWNLOAD LINK TO BE A ROM
            found_links = []
            dl_links = re.findall(r'\[(.*?)\]\((https?://.*?)\)', post)
            for l in dl_links:
                label = l[0].lower()
                if any(k in label for k in ['download', 'vanilla', 'gapps', 'rom', 'here', 'link']):
                    found_links.append({"label": l[0], "url": l[1]})
            
            if not found_links:
                continue # Skip posts without links

            # Screenshots
            screenshots = re.search(r'\[Screenshots\]\((https?://.*?)\)', post)
            if not screenshots:
                screenshots = re.search(r'📸\s*\[Screenshots\]\((https?://.*?)\)', post)
            
            # Changelogs/Notes
            changelog_section = ""
            if "Changelogs:" in post:
                changelog_section = post.split("Changelogs:")[1].split("Notes:")[0].split("Credits:")[0].split("-------------------------")[0].strip()
            elif "Changelogs :" in post:
                changelog_section = post.split("Changelogs :")[1].split("Notes:")[0].split("Credits:")[0].split("-------------------------")[0].strip()
            
            notes_section = ""
            if "Notes:" in post:
                notes_section = post.split("Notes:")[1].split("Credits:")[0].split("Overview:")[0].strip()

            rom_data.append({
                "id": post_id,
                "name": rom_name,
                "android_version": android_v_val,
                "build_date": build_date_val,
                "maintainer": maint_val,
                "links": found_links,
                "screenshots": screenshots.group(1) if screenshots else None,
                "changelog": changelog_section,
                "notes": notes_section
            })

    return rom_data

if __name__ == "__main__":
    data = parse_telegram_posts('/home/ineffable/ineffable/Portfolio-werbsite/telegram_posts.txt')
    # Sort by ID descending (newer first)
    data.sort(key=lambda x: int(x['id']) if x['id'].isdigit() else 0, reverse=True)
            
    with open('/home/ineffable/ineffable/Portfolio-werbsite/rom_data.json', 'w') as f:
        json.dump(data, f, indent=4)
    print(f"Extracted {len(data)} valid ROM posts.")
