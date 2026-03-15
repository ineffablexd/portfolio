import re
import json
import os

def parse_apps():
    input_file = '/home/ineffable/ineffable/Portfolio-werbsite/apps posts.txt'
    output_file = '/home/ineffable/ineffable/Portfolio-werbsite/apps.json'
    
    if not os.path.exists(input_file):
        print(f"Error: {input_file} not found.")
        return

    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()

    posts = content.split('-------------------------')
    
    # We want a consolidated list where we only keep the latest version of specific apps
    # Whitelist: ineffable hub paid, ineffable hub public, time vault, project 10k, kintsugi iconpacks, and flexify
    
    app_registry = {
        "INEFFABLE HUB PLUS": None,  # Paid
        "INEFFABLE HUB": None,       # Public
        "TIME VAULT": None,
        "PROJECT 10K": None,
        "KINTSUGI": None,
        "FLEXIFY": None
    }

    for post in posts:
        post = post.strip()
        if not post:
            continue
            
        id_match = re.search(r'ID: (\d+)', post)
        if not id_match: continue
        post_id = id_match.group(1)
        
        lower_post = post.lower()
        
        # Determine which app this is
        target_key = None
        
        if 'ineffable hub plus' in lower_post or 'hub plus' in lower_post:
            target_key = "INEFFABLE HUB PLUS"
        elif 'ineffable hub' in lower_post and 'plus' not in lower_post:
            target_key = "INEFFABLE HUB"
        elif 'time vault' in lower_post:
            target_key = "TIME VAULT"
        elif 'project 10k' in lower_post:
            target_key = "PROJECT 10K"
        elif 'kintsugi' in lower_post:
            target_key = "KINTSUGI"
        elif 'flexify' in lower_post:
            target_key = "FLEXIFY"
            
        if not target_key:
            continue

        # Filter out "what you need to do", giveaways, winners, etc.
        junk_keywords = ['winner', 'giveaway', 'what you need to do', 'launching soon']
        if any(kw in lower_post for kw in junk_keywords):
            continue

        # Check for download link to ensure it's a real release post
        has_link = ('t.me/' in post or 'github.com' in post or 'play.google.com' in post)
        if not has_link: continue

        # Extract Title (prettify if needed)
        # For Kintsugi, try to find the specific pack name
        current_title = target_key
        if target_key == "KINTSUGI":
            pack_match = re.search(r'KINTSUGI\s+([A-Z]+)', post, re.IGNORECASE)
            if pack_match:
                current_title = f"KINTSUGI {pack_match.group(1).upper()}"
            else:
                current_title = "KINTSUGI ICON PACK"

        # Extract Links
        links = []
        md_links = re.findall(r'\[([^\]]+)\]\((https?://[^\s\)]+)\)', post)
        for label, url in md_links:
            if 'darkdevil' in url.lower() or 'bhanu7773' in url.lower(): continue
            links.append({"label": label, "url": url})
        
        raw_urls = re.findall(r'(https?://(?:t\.me|github\.com|play\.google\.com)/[^\s\)]+)', post)
        for url in raw_urls:
            if 'darkdevil' in url.lower() or 'bhanu7773' in url.lower(): continue
            if not any(url == l['url'] for l in links):
                links.append({"label": "Download", "url": url})

        if not links: continue

        # Cleanup description
        desc_lines = []
        for line in post.split('\n'):
            if re.match(r'^(ID:|DATE:)', line): continue
            desc_lines.append(line)
        description = "\n".join(desc_lines).strip()

        # Update registry if this is a newer ID for the app
        current_app = {
            "id": post_id,
            "name": current_title,
            "category": target_key,
            "description": description,
            "links": links
        }

        if target_key == "KINTSUGI":
            # For icon packs, we might want multiple different packs, not just one "latest"
            # But user said "kintsugi iconpacks" (plural). I will group them or list them.
            # Let's keep them as a list for now and handle "latest" for others.
            if app_registry["KINTSUGI"] is None: app_registry["KINTSUGI"] = []
            # Only add UNIQUE pack names or latest version of a pack
            if not any(x['name'] == current_title for x in app_registry["KINTSUGI"]):
                app_registry["KINTSUGI"].append(current_app)
            else:
                # Update if newer ID
                for i, pack in enumerate(app_registry["KINTSUGI"]):
                    if pack['name'] == current_title and int(post_id) > int(pack['id']):
                        app_registry["KINTSUGI"][i] = current_app
        else:
            if app_registry[target_key] is None or int(post_id) > int(app_registry[target_key]['id']):
                app_registry[target_key] = current_app

    # Flatten the registry
    final_list = []
    for key in ["FLEXIFY", "INEFFABLE HUB PLUS", "INEFFABLE HUB", "TIME VAULT", "PROJECT 10K"]:
        if app_registry[key]:
            final_list.append(app_registry[key])
    
    if app_registry["KINTSUGI"]:
        final_list.extend(app_registry["KINTSUGI"])

    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(final_list, f, indent=4)
    
    print(f"Refined registry to {len(final_list)} core apps.")

if __name__ == "__main__":
    parse_apps()
