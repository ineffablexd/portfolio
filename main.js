// Theme Toggle Logic
const toggleTheme = (e) => {
    if (e) e.preventDefault();
    const currentTheme = document.documentElement.getAttribute('data-theme') || 'dark';
    const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
    document.documentElement.setAttribute('data-theme', newTheme);
    localStorage.setItem('theme', newTheme);
    
    // Update icons
    document.querySelectorAll('.theme-icon').forEach(icon => {
        icon.className = newTheme === 'light' ? 'fas fa-moon theme-icon' : 'fas fa-sun theme-icon';
    });
};

// Markdown and URL Link Parser
const parseLinks = (text) => {
    if (!text) return '';
    let html = text.replace(/</g, '&lt;').replace(/>/g, '&gt;');
    // Markdown links [label](url)
    html = html.replace(/\[([^\]]+)\]\((https?:\/\/[^)]+)\)/g, '<a href="$2" target="_blank" style="color: var(--accent-orange); text-decoration: underline; font-weight: bold;">$1</a>');
    // Raw URLs outside of tags
    html = html.replace(/(^|\s)(https?:\/\/[^\s]+)/g, '$1<a href="$2" target="_blank" style="color: var(--accent-orange); text-decoration: underline; font-weight: bold;">$2</a>');
    return html;
};

// Scroll Reveal Animation
const revealElements = () => {
    const reveals = document.querySelectorAll('.reveal');
    const windowHeight = window.innerHeight;
    const revealPoint = 150;

    reveals.forEach(element => {
        const revealTop = element.getBoundingClientRect().top;
        if (revealTop < windowHeight - revealPoint) {
            element.classList.add('visible');
        }
    });
};

// Parallax Effect for Background Text
const handleParallax = () => {
    const shadowText = document.querySelector('.title-shadow');
    if (shadowText) {
        const scrollPosition = window.pageYOffset;
        shadowText.style.transform = `translateY(${scrollPosition * 0.1}px)`;
    }
};

// Navigation Active State Tracking
const updateActiveNav = () => {
    const sections = document.querySelectorAll('section, main');
    const navLinks = document.querySelectorAll('.nav-links a');
    
    let current = '';
    
    sections.forEach(section => {
        const sectionTop = section.offsetTop;
        if (pageYOffset >= sectionTop - 100) {
            current = section.getAttribute('id');
        }
    });

    navLinks.forEach(link => {
        link.classList.remove('active');
        if (link.getAttribute('href').includes(current)) {
            link.classList.add('active');
        }
    });
};

// Dynamic Project Loading
let allProjects = [];
let projectsToShow = 10;
let currentBatch = 0;

const fetchAllProjects = async () => {
    const endpoints = {
        apps: 'apps.json',
        plugins: 'plugins.json',
        roms: 'rom_data.json'
    };

    try {
        const results = await Promise.all(['apps', 'plugins', 'roms'].map(type => 
            fetch(endpoints[type]).then(r => r.json())
            .then(data => data.map(item => ({ ...item, sourceType: type })))
        ));

        // Normalize and Mix
        const [apps, plugins, roms] = results;
        
        const normalized = [
            ...apps.map(a => ({
                id: a.id,
                title: a.name,
                subtitle: 'Mobile Application',
                type: 'App',
                color: '#33a1ff',
                description: a.description,
                links: a.links || []
            })),
            ...plugins.map(p => ({
                id: p.id,
                title: p.name,
                subtitle: 'QGIS Plugin Tools',
                type: 'Plugin',
                color: '#b5e61d',
                description: p.description,
                links: [{ label: 'Download from official repo', url: 'https://plugins.qgis.org/' }]
            })),
            ...roms.map(r => ({
                id: r.id,
                title: r.name,
                subtitle: `Android ${r.android_version} | ${r.build_date}`,
                type: 'ROM',
                color: '#a133ff',
                description: r.changelog || r.notes || 'No detailed changelog available.',
                links: r.links || []
            }))
        ];

        // Sort by numeric ID descending (Recent First)
        allProjects = normalized.sort((a, b) => {
            const idA = parseInt(a.id) || (a.id === 'hub_plus' ? 99999 : 0);
            const idB = parseInt(b.id) || (b.id === 'hub_plus' ? 99999 : 0);
            return idB - idA;
        });

        renderProjects();
        
        if (allProjects.length > projectsToShow) {
            document.getElementById('load-more-btn').style.display = 'inline-block';
        }

    } catch (err) {
        console.error('Project loading failed:', err);
    }
};

const renderProjects = () => {
    const list = document.getElementById('recent-projects-list');
    if (!list) return;

    const start = currentBatch * projectsToShow;
    const end = (currentBatch + 1) * projectsToShow;
    const batch = allProjects.slice(start, end);

    batch.forEach((project, index) => {
        const absoluteIndex = start + index;
        const item = document.createElement('article');
        item.className = 'project-item reveal visible';
        item.style.borderLeft = `4px solid ${project.color}`;
        item.style.marginBottom = '20px';
        
        // Use the description as summary (first line)
        const summary = project.description.split('\n')[0].replace(/[*_#~`]/g, '');

        item.innerHTML = `
            <div class="project-meta">
                <span style="font-size: 0.7rem; color: ${project.color}; text-transform: uppercase; font-weight: 800; letter-spacing: 2px;">${project.type}</span>
                <h3 style="margin-top: 10px; font-size: 1.8rem;">${project.title}</h3>
                <p style="margin-bottom: 5px; color: ${project.color}; font-weight: 600;">${project.subtitle}</p>
                <p style="font-size: 0.9rem; opacity: 0.7; max-width: 90%;">${summary}</p>
            </div>
            <div class="project-arrow"><i class="fas fa-arrow-right"></i></div>
        `;
        
        item.addEventListener('click', () => openProjectModal(absoluteIndex));
        list.appendChild(item);
    });

    if (end >= allProjects.length) {
        document.getElementById('load-more-btn').style.display = 'none';
    }
};

const openProjectModal = (index) => {
    const project = allProjects[index];
    const modal = document.getElementById('project-modal');
    
    document.getElementById('modal-tag').innerText = project.type;
    document.getElementById('modal-tag').style.color = project.color;
    document.getElementById('modal-title').innerText = project.title;
    document.getElementById('modal-body').innerHTML = parseLinks(project.description);
    
    const linksContainer = document.getElementById('modal-links');
    linksContainer.innerHTML = '';
    
    project.links.forEach(link => {
        const a = document.createElement('a');
        a.href = link.url;
        a.target = '_blank';
        a.className = 'modal-btn';
        a.innerHTML = `<i class="fas fa-link"></i> ${link.label}`;
        linksContainer.appendChild(a);
    });

    modal.classList.add('active');
    document.body.style.overflow = 'hidden';
};

const closeProjectModal = () => {
    document.getElementById('project-modal').classList.remove('active');
    document.body.style.overflow = 'auto';
};

document.getElementById('close-modal-btn')?.addEventListener('click', closeProjectModal);
document.getElementById('project-modal')?.addEventListener('click', (e) => {
    if (e.target.id === 'project-modal') closeProjectModal();
});

document.getElementById('load-more-btn')?.addEventListener('click', () => {
    currentBatch++;
    renderProjects();
});

// Initialize listeners
window.addEventListener('scroll', () => {
    revealElements();
    handleParallax();
    updateActiveNav();
});

// Run once on load
window.addEventListener('load', () => {
    revealElements();
    fetchAllProjects();
});

// Smooth scroll implementation
document.querySelectorAll('.nav-links a').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        const href = this.getAttribute('href');
        if (href.startsWith('#')) {
            e.preventDefault();
            const targetSection = document.querySelector(href);
            if (targetSection) {
                window.scrollTo({
                    top: targetSection.offsetTop - 50,
                    behavior: 'smooth'
                });
            }
        }
    });
});
