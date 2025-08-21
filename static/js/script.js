// KnowYourRocks JavaScript functionality

document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Add fade-in animation to cards
    const cards = document.querySelectorAll('.card');
    cards.forEach((card, index) => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(20px)';
        
        setTimeout(() => {
            card.style.transition = 'all 0.5s ease';
            card.style.opacity = '1';
            card.style.transform = 'translateY(0)';
        }, index * 100);
    });

    // Search functionality enhancements
    const searchForm = document.querySelector('form[action*="search"]');
    if (searchForm) {
        const inputs = searchForm.querySelectorAll('input, select');
        inputs.forEach(input => {
            input.addEventListener('change', function() {
                // Auto-submit form when filters change
                if (this.value) {
                    searchForm.submit();
                }
            });
        });
    }

    // Mineral comparison functionality
    const compareSelects = document.querySelectorAll('#mineral1, #mineral2');
    compareSelects.forEach(select => {
        select.addEventListener('change', function() {
            const mineral1 = document.getElementById('mineral1').value;
            const mineral2 = document.getElementById('mineral2').value;
            
            if (mineral1 && mineral2) {
                // Auto-submit comparison form
                const form = this.closest('form');
                if (form) {
                    form.submit();
                }
            }
        });
    });

    // Quiz functionality
    const quizForm = document.querySelector('form[action*="check_quiz"]');
    if (quizForm) {
        const submitBtn = quizForm.querySelector('button[type="submit"]');
        const radioButtons = quizForm.querySelectorAll('input[type="radio"]');
        
        // Track answered questions
        let answeredQuestions = new Set();
        
        radioButtons.forEach(radio => {
            radio.addEventListener('change', function() {
                const questionName = this.name;
                answeredQuestions.add(questionName);
                
                // Update submit button state
                const totalQuestions = 5; // Hardcoded for now
                if (answeredQuestions.size === totalQuestions) {
                    submitBtn.classList.remove('btn-warning');
                    submitBtn.classList.add('btn-success');
                    submitBtn.innerHTML = '<i class="fas fa-check me-2"></i>All Questions Answered!';
                }
            });
        });
    }

    // Smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    // Add loading states to buttons
    document.querySelectorAll('.btn').forEach(button => {
        button.addEventListener('click', function() {
            if (!this.classList.contains('disabled')) {
                const originalText = this.innerHTML;
                this.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Loading...';
                this.classList.add('disabled');
                
                // Reset after a delay (for demo purposes)
                setTimeout(() => {
                    this.innerHTML = originalText;
                    this.classList.remove('disabled');
                }, 2000);
            }
        });
    });

    // Enhanced form validation
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const requiredFields = form.querySelectorAll('[required]');
            let isValid = true;
            
            requiredFields.forEach(field => {
                if (!field.value.trim()) {
                    isValid = false;
                    field.classList.add('is-invalid');
                } else {
                    field.classList.remove('is-invalid');
                }
            });
            
            if (!isValid) {
                e.preventDefault();
                showNotification('Please fill in all required fields.', 'error');
            }
        });
    });

    // Notification system
    function showNotification(message, type = 'info') {
        const notification = document.createElement('div');
        notification.className = `alert alert-${type} alert-dismissible fade show position-fixed`;
        notification.style.cssText = 'top: 20px; right: 20px; z-index: 9999; min-width: 300px;';
        notification.innerHTML = `
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        `;
        
        document.body.appendChild(notification);
        
        // Auto-remove after 5 seconds
        setTimeout(() => {
            if (notification.parentNode) {
                notification.remove();
            }
        }, 5000);
    }

    // Search suggestions (if implemented)
    const searchInput = document.querySelector('input[name="query"]');
    if (searchInput) {
        const suggestions = [
            'Quartz', 'Feldspar', 'Mica', 'Calcite', 'Pyrite',
            'Amethyst', 'Granite', 'Marble', 'Sandstone', 'Slate'
        ];
        
        searchInput.addEventListener('input', function() {
            const value = this.value.toLowerCase();
            const filteredSuggestions = suggestions.filter(suggestion => 
                suggestion.toLowerCase().includes(value)
            );
            
            // You could implement a dropdown with suggestions here
            if (value.length > 2 && filteredSuggestions.length > 0) {
                // Show suggestions
            }
        });
    }

    // Progress bar animation
    const progressBars = document.querySelectorAll('.progress-bar');
    progressBars.forEach(bar => {
        const width = bar.style.width;
        bar.style.width = '0%';
        
        setTimeout(() => {
            bar.style.transition = 'width 1s ease-in-out';
            bar.style.width = width;
        }, 500);
    });

    // Card hover effects
    const cards = document.querySelectorAll('.card');
    cards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-5px)';
        });
        
        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0)';
        });
    });

    // Mobile menu enhancement
    const navbarToggler = document.querySelector('.navbar-toggler');
    const navbarCollapse = document.querySelector('.navbar-collapse');
    
    if (navbarToggler && navbarCollapse) {
        navbarToggler.addEventListener('click', function() {
            navbarCollapse.classList.toggle('show');
        });
        
        // Close mobile menu when clicking on a link
        const navLinks = navbarCollapse.querySelectorAll('.nav-link');
        navLinks.forEach(link => {
            link.addEventListener('click', function() {
                navbarCollapse.classList.remove('show');
            });
        });
    }

    // Keyboard shortcuts
    document.addEventListener('keydown', function(e) {
        // Ctrl/Cmd + K for search
        if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
            e.preventDefault();
            const searchInput = document.querySelector('input[name="query"]');
            if (searchInput) {
                searchInput.focus();
            }
        }
        
        // Escape to close modals/alerts
        if (e.key === 'Escape') {
            const alerts = document.querySelectorAll('.alert');
            alerts.forEach(alert => {
                const closeBtn = alert.querySelector('.btn-close');
                if (closeBtn) {
                    closeBtn.click();
                }
            });
        }
    });

    // Lazy loading for images (if implemented)
    const images = document.querySelectorAll('img[data-src]');
    const imageObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const img = entry.target;
                img.src = img.dataset.src;
                img.classList.remove('lazy');
                observer.unobserve(img);
            }
        });
    });
    
    images.forEach(img => imageObserver.observe(img));

    // Console welcome message
    console.log(`
    🪨 Welcome to KnowYourRocks! 🪨
    
    This is a comprehensive mineral database web application.
    Built with Flask, SQLite, and Bootstrap.
    
    Features:
    - Search minerals by various criteria
    - Compare minerals side by side
    - Image-based mineral classification
    - Interactive learning quiz
    
    Enjoy exploring the fascinating world of minerals and rocks!
    `);
}); 