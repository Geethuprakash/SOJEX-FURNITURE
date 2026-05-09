// ============================================================
//  SOJEX FURNITURE - MAIN JAVASCRIPT
// ============================================================

document.addEventListener('DOMContentLoaded', function () {

    // ─── Navbar scroll effect ───────────────────────────────
    const navbar = document.getElementById('mainNavbar');
    if (navbar) {
        const onScroll = () => {
            navbar.classList.toggle('scrolled', window.scrollY > 50);
        };
        window.addEventListener('scroll', onScroll, { passive: true });
    }

    // ─── Auto-dismiss alerts ───────────────────────────────
    const alerts = document.querySelectorAll('.sojex-alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            const bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
            if (bsAlert) bsAlert.close();
        }, 5000);
    });

    // ─── Smooth scroll for anchor links ────────────────────
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                e.preventDefault();
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });

    // ─── Animate elements on scroll ─────────────────────────
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -40px 0px'
    };

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);

    // Apply to product cards and section elements
    document.querySelectorAll('.product-card, .category-card, .stat-card, .team-card').forEach(el => {
        el.style.opacity = '0';
        el.style.transform = 'translateY(24px)';
        el.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
        observer.observe(el);
    });

    // ─── Product image zoom ─────────────────────────────────
    const mainImg = document.getElementById('mainProductImg');
    if (mainImg) {
        mainImg.addEventListener('mousemove', function (e) {
            const rect = this.getBoundingClientRect();
            const x = ((e.clientX - rect.left) / rect.width) * 100;
            const y = ((e.clientY - rect.top) / rect.height) * 100;
            this.style.transformOrigin = `${x}% ${y}%`;
            this.style.transform = 'scale(1.08)';
        });
        mainImg.addEventListener('mouseleave', function () {
            this.style.transform = 'scale(1)';
        });
    }

    // ─── Form submission button loading state ───────────────
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function () {
            const submitBtn = this.querySelector('button[type="submit"]');
            if (submitBtn) {
                submitBtn.disabled = true;
                submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Sending...';
            }
        });
    });

    // ─── Counter animation for stat numbers ─────────────────
    function animateCounter(el, target, duration = 1500) {
        let start = 0;
        const step = target / (duration / 16);
        const update = () => {
            start = Math.min(start + step, target);
            el.textContent = Math.floor(start).toLocaleString();
            if (start < target) requestAnimationFrame(update);
        };
        requestAnimationFrame(update);
    }

    const statNumbers = document.querySelectorAll('.stat-number');
    const statsObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const el = entry.target;
                const raw = el.textContent.replace(/[^\d]/g, '');
                const num = parseInt(raw);
                if (!isNaN(num) && num > 0) {
                    animateCounter(el, num);
                }
                statsObserver.unobserve(el);
            }
        });
    }, { threshold: 0.5 });

    statNumbers.forEach(el => statsObserver.observe(el));

    // ─── Navbar active state from URL ───────────────────────
    const currentPath = window.location.pathname;
    document.querySelectorAll('.sojex-navbar .nav-link').forEach(link => {
        if (link.getAttribute('href') === currentPath) {
            link.classList.add('active');
        }
    });

    console.log('✅ SOJEX Furniture JS loaded successfully.');
});
