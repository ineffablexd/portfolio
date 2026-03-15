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

// Initialize listeners
window.addEventListener('scroll', () => {
    revealElements();
    handleParallax();
    updateActiveNav();
});

// Run once on load
window.addEventListener('load', () => {
    revealElements();
});

// Smooth scroll implementation
document.querySelectorAll('.nav-links a').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        e.preventDefault();
        const targetId = this.getAttribute('href');
        const targetSection = document.querySelector(targetId);
        
        if (targetSection) {
            window.scrollTo({
                top: targetSection.offsetTop - 50,
                behavior: 'smooth'
            });
        }
    });
});
