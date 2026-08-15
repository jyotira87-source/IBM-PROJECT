/**
 * EduRecommend AI - Frontend JavaScript
 * Handles form interactions, animations, and UX enhancements
 */

document.addEventListener('DOMContentLoaded', function() {
    
    // --- Form Loading State ---
    const recommendForm = document.getElementById('recommendForm');
    const submitBtn = document.getElementById('submitBtn');
    
    if (recommendForm && submitBtn) {
        recommendForm.addEventListener('submit', function(e) {
            // Show loading state
            submitBtn.classList.add('btn-loading');
            submitBtn.innerHTML = '<span class="btn-icon">⏳</span> Analyzing your preferences...';
            submitBtn.disabled = true;
        });
    }

    // --- Auto-submit on filter change for course explorer ---
    const filterSelects = document.querySelectorAll('.filter-select[onchange]');
    filterSelects.forEach(select => {
        // Remove inline onchange and handle via JS for better UX
        select.removeAttribute('onchange');
        select.addEventListener('change', function() {
            const form = this.closest('form');
            if (form) {
                form.submit();
            }
        });
    });

    // --- Animate stats numbers on homepage ---
    const statNumbers = document.querySelectorAll('.stat-number');
    if (statNumbers.length > 0) {
        statNumbers.forEach(el => {
            // Simple fade-in animation for stats
            el.style.opacity = '0';
            el.style.transform = 'translateY(10px)';
            
            setTimeout(() => {
                el.style.transition = 'all 0.6s ease';
                el.style.opacity = '1';
                el.style.transform = 'translateY(0)';
            }, 200);
        });
    }

    // --- Animate course cards on recommendations page ---
    const courseCards = document.querySelectorAll('.recommendation-card');
    courseCards.forEach((card, index) => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(20px)';
        
        setTimeout(() => {
            card.style.transition = 'all 0.5s ease';
            card.style.opacity = '1';
            card.style.transform = 'translateY(0)';
        }, 150 * (index + 1));
    });

    // --- Animate explorer cards ---
    const explorerCards = document.querySelectorAll('.explorer-card');
    explorerCards.forEach((card, index) => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(15px)';
        
        setTimeout(() => {
            card.style.transition = 'all 0.4s ease';
            card.style.opacity = '1';
            card.style.transform = 'translateY(0)';
        }, 100 * (index + 1));
    });

    // --- Search form: add debounce for better UX ---
    const searchInput = document.querySelector('.search-input');
    if (searchInput) {
        let debounceTimer;
        searchInput.addEventListener('input', function() {
            clearTimeout(debounceTimer);
            debounceTimer = setTimeout(() => {
                const form = this.closest('form');
                if (form) {
                    form.submit();
                }
            }, 800); // 800ms debounce
        });
    }

    // --- Fetch and update live stats via API ---
    const statsSection = document.querySelector('.stats-grid');
    if (statsSection) {
        fetch('/api/stats')
            .then(response => response.json())
            .then(data => {
                // Update stats if needed (already server-rendered, 
                // but we can update the AI algorithm stat)
                const algorithmStat = document.querySelector('.stat-card:last-child .stat-number');
                if (algorithmStat && data.algorithm) {
                    // Keep it simple - the server already renders this
                }
            })
            .catch(err => console.log('Stats API unavailable:', err));
    }

    console.log('EduRecommend AI frontend initialized.');

    // --- Tooltip initialization for skill tags ---
    const skillTags = document.querySelectorAll('.skill-tag');
    skillTags.forEach(tag => {
        tag.addEventListener('mouseenter', function() {
            this.style.transform = 'scale(1.05)';
        });
        tag.addEventListener('mouseleave', function() {
            this.style.transform = 'scale(1)';
        });
    });
});