// Three.js Background Setup
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(75, window.innerWidth / window.innerHeight, 0.1, 1000);
const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
const container = document.getElementById('canvas-container');

renderer.setSize(window.innerWidth, window.innerHeight);
renderer.setClearColor(0x000000, 0);
container.appendChild(renderer.domElement);

// Create particles
const particlesGeometry = new THREE.BufferGeometry();
const particlesCount = 2000;
const posArray = new Float32Array(particlesCount * 3);

for(let i = 0; i < particlesCount * 3; i++) {
    posArray[i] = (Math.random() - 0.5) * 5;
}

particlesGeometry.setAttribute('position', new THREE.BufferAttribute(posArray, 3));

const particlesMaterial = new THREE.PointsMaterial({
    size: 0.005,
    color: 0x4f46e5,
    transparent: true,
    opacity: 0.8
});

const particlesMesh = new THREE.Points(particlesGeometry, particlesMaterial);
scene.add(particlesMesh);

camera.position.z = 2;

// Animation
const animate = () => {
    requestAnimationFrame(animate);
    particlesMesh.rotation.y += 0.001;
    renderer.render(scene, camera);
};

animate();

// Handle window resize
window.addEventListener('resize', () => {
    camera.aspect = window.innerWidth / window.innerHeight;
    camera.updateProjectionMatrix();
    renderer.setSize(window.innerWidth, window.innerHeight);
});

// Charts Setup
// Skills Radar Chart
const radarCtx = document.getElementById('radarChart').getContext('2d');
const radarChart = new Chart(radarCtx, {
    type: 'radar',
    data: {
        labels: ['Speaking', 'Listening', 'Reading', 'Writing', 'Grammar', 'Vocabulary'],
        datasets: [{
            label: 'Current Level',
            data: [85, 78, 82, 75, 80, 88],
            backgroundColor: 'rgba(79, 70, 229, 0.2)',
            borderColor: '#4f46e5',
            pointBackgroundColor: '#4f46e5',
            pointBorderColor: '#fff',
            pointHoverBackgroundColor: '#fff',
            pointHoverBorderColor: '#4f46e5'
        }]
    },
    options: {
        scales: {
            r: {
                angleLines: {
                    color: 'rgba(0, 0, 0, 0.1)'
                },
                grid: {
                    color: 'rgba(0, 0, 0, 0.1)'
                },
                pointLabels: {
                    font: {
                        family: 'Poppins'
                    }
                },
                ticks: {
                    display: false
                }
            }
        },
        plugins: {
            legend: {
                display: false
            }
        }
    }
});

// Weekly Progress Line Chart
const lineCtx = document.getElementById('lineChart').getContext('2d');
const lineChart = new Chart(lineCtx, {
    type: 'line',
    data: {
        labels: ['Week 1', 'Week 2', 'Week 3', 'Week 4'],
        datasets: [{
            label: 'Overall Score',
            data: [65, 72, 78, 85],
            borderColor: '#4f46e5',
            backgroundColor: 'rgba(79, 70, 229, 0.1)',
            tension: 0.4,
            fill: true
        }]
    },
    options: {
        scales: {
            y: {
                beginAtZero: true,
                max: 100,
                grid: {
                    color: 'rgba(0, 0, 0, 0.1)'
                }
            },
            x: {
                grid: {
                    display: false
                }
            }
        },
        plugins: {
            legend: {
                display: false
            }
        }
    }
});

// Add smooth scrolling for navigation links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        document.querySelector(this.getAttribute('href')).scrollIntoView({
            behavior: 'smooth'
        });
    });
});

// Add scroll-based animations
const observerOptions = {
    threshold: 0.1
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add('animate');
        }
    });
}, observerOptions);

document.querySelectorAll('.feature-card, .module-card, .stat-card').forEach((el) => {
    observer.observe(el);
});

// Enhanced Animation and Interaction Effects for AI ACCENT Website

document.addEventListener('DOMContentLoaded', function() {
    // Initialize all interactive elements
    initChatBot();
    init3DAnimations();
    initTimeline();
    initContactForm();
    initScrollAnimations();
    initTeamCardEffects();
    initScrollToTopFunctionality();
});

// Chatbot Functionality
function initChatBot() {
    const chatButton = document.getElementById('chatButton');
    const chatBot = document.getElementById('chatBot');
    const chatClose = document.getElementById('chatClose');
    const chatInput = document.getElementById('chatInput');
    const chatSend = document.getElementById('chatSend');
    const chatMessages = document.getElementById('chatMessages');
    
    if (!chatButton || !chatBot) return;
    
    // Open chat bot
    chatButton.addEventListener('click', function() {
        chatBot.classList.add('active');
        chatButton.classList.add('active');
        chatInput.focus();
    });
    
    // Close chat bot
    chatClose.addEventListener('click', function() {
        chatBot.classList.remove('active');
        chatButton.classList.remove('active');
    });
    
    // Send message on button click
    chatSend.addEventListener('click', sendMessage);
    
    // Send message on Enter key
    chatInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            sendMessage();
        }
    });
    
    function sendMessage() {
        const message = chatInput.value.trim();
        if (message) {
            // Add user message
            addMessage(message, 'user');
            chatInput.value = '';
            
            // Show typing indicator
            const typingIndicator = document.createElement('div');
            typingIndicator.className = 'typing-indicator';
            typingIndicator.innerHTML = '<span></span><span></span><span></span>';
            chatMessages.appendChild(typingIndicator);
            chatMessages.scrollTop = chatMessages.scrollHeight;
            
            // Simulate bot response after delay
            setTimeout(() => {
                // Remove typing indicator
                chatMessages.removeChild(typingIndicator);
                
                // Get AI response
                getAIResponse(message).then(response => {
                    addMessage(response, 'bot');
                });
            }, 1500);
        }
    }
    
    function addMessage(text, sender) {
        const messageElement = document.createElement('div');
        messageElement.className = `chat-message ${sender}`;
        
        const now = new Date();
        const timeString = now.getHours() + ':' + (now.getMinutes() < 10 ? '0' : '') + now.getMinutes();
        
        messageElement.innerHTML = `
            <div class="message-bubble">${text}</div>
            <span class="message-time">${timeString}</span>
        `;
        
        chatMessages.appendChild(messageElement);
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }
    
    // Simulate AI responses based on keywords
    async function getAIResponse(userMessage) {
        // Convert message to lowercase for easier matching
        const message = userMessage.toLowerCase();
        
        // Define responses based on keywords
        if (message.includes('hello') || message.includes('hi') || message.includes('hey')) {
            return "Hello! How can I help you with your language learning today?";
        } else if (message.includes('price') || message.includes('cost') || message.includes('subscription')) {
            return "Our plans start at $9.99/month for the basic package. We offer a 7-day free trial for all new users!";
        } else if (message.includes('accent') || message.includes('pronunciation')) {
            return "Our AI-powered accent recognition technology can help identify your pronunciation patterns and provide personalized exercises to improve your accent.";
        } else if (message.includes('language') || message.includes('languages')) {
            return "Currently, we focus on English learning with support for speakers of 20+ native languages, with specialized accent training for each.";
        } else if (message.includes('how') && message.includes('work')) {
            return "AI ACCENT uses advanced speech recognition and machine learning to analyze your pronunciation, provide real-time feedback, and offer personalized practice activities.";
        } else if (message.includes('register') || message.includes('sign up') || message.includes('account')) {
            return "You can create an account by clicking the 'Get Started' button at the top of the page. It only takes about 2 minutes!";
        } else if (message.includes('contact') || message.includes('support')) {
            return "You can reach our support team at support@aiaccent.com or use the contact form in the Contact section.";
        } else if (message.includes('thank')) {
            return "You're welcome! If you have any other questions, feel free to ask.";
        } else if (message.includes('bye') || message.includes('goodbye')) {
            return "Thank you for chatting with AI ACCENT! Feel free to return anytime you have questions.";
        } else {
            return "That's an interesting question about language learning. Would you like to know more about how our AI can help you improve your pronunciation and fluency?";
        }
    }
}

// 3D Card and Element Animations
function init3DAnimations() {
    // Mission and Vision Cards 3D effect
    const cards = document.querySelectorAll('.mission-card, .vision-card, .about-stat, .team-member, .feature-card, .contact-item');
    
    cards.forEach(card => {
        card.addEventListener('mousemove', function(e) {
            // Only apply effect if not on mobile
            if (window.innerWidth < 768) return;
            
            const rect = this.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;
            
            const centerX = rect.width / 2;
            const centerY = rect.height / 2;
            
            // Calculate rotation based on mouse position
            const angleX = (y - centerY) / 20; // Vertical tilt
            const angleY = (centerX - x) / 20; // Horizontal tilt
            
            // Apply transform with 3D rotation
            this.style.transform = `perspective(1000px) rotateX(${angleX}deg) rotateY(${angleY}deg) translateZ(10px)`;
            
            // Add dynamic shadow based on tilt
            const shadowX = (angleY * -1) * 5;
            const shadowY = angleX * 5;
            this.style.boxShadow = `${shadowX}px ${shadowY}px 30px rgba(0, 0, 0, 0.15)`;
            
            // Apply lighting effect based on mouse position
            const brightness = 0.95 + ((x / rect.width) * 0.1);
            this.style.filter = `brightness(${brightness})`;
        });
        
        card.addEventListener('mouseleave', function() {
            // Reset all effects
            this.style.transform = '';
            this.style.boxShadow = '';
            this.style.filter = '';
        });
    });
    
    // About content 3D effect
    const aboutContent = document.querySelector('.about-content');
    if (aboutContent) {
        aboutContent.addEventListener('mousemove', function(e) {
            if (window.innerWidth < 768) return;
            
            const rect = this.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;
            
            const centerX = rect.width / 2;
            const centerY = rect.height / 2;
            
            // Apply a more subtle effect to the larger container
            const angleX = (y - centerY) / 50;
            const angleY = (centerX - x) / 50;
            
            this.style.transform = `perspective(2000px) rotateX(${angleX}deg) rotateY(${angleY}deg)`;
        });
        
        aboutContent.addEventListener('mouseleave', function() {
            this.style.transform = '';
        });
    }
}

// Timeline Animation
function initTimeline() {
    const timelineItems = document.querySelectorAll('.timeline-item');
    
    if (timelineItems.length === 0) return;
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('show');
            }
        });
    }, {
        threshold: 0.2,
        rootMargin: '0px 0px -100px 0px'
    });
    
    timelineItems.forEach(item => {
        observer.observe(item);
    });
}

// Contact Form Validation
function initContactForm() {
    const contactForm = document.getElementById('contactForm');
    
    if (!contactForm) return;
    
    contactForm.addEventListener('submit', function(event) {
        event.preventDefault();
        
        // Reset error messages
        document.querySelectorAll('.error-message').forEach(el => el.style.display = 'none');
        
        // Get form values
        const name = document.getElementById('name').value.trim();
        const email = document.getElementById('email').value.trim();
        const subject = document.getElementById('subject').value;
        const message = document.getElementById('message').value.trim();
        const consent = document.getElementById('consent').checked;
        
        let isValid = true;
        
        // Validate name
        if (name.length < 2) {
            showError('name-error', 'Please enter your full name');
            isValid = false;
        }
        
        // Validate email
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        if (!emailRegex.test(email)) {
            showError('email-error', 'Please enter a valid email address');
            isValid = false;
        }
        
        // Validate subject
        if (!subject) {
            showError('subject-error', 'Please select a subject');
            isValid = false;
        }
        
        // Validate message
        if (message.length < 10) {
            showError('message-error', 'Message must be at least 10 characters long');
            isValid = false;
        }
        
        // Validate consent
        if (!consent) {
            showError('consent-error', 'You must agree to the privacy policy');
            isValid = false;
        }
        
        if (isValid) {
            // Show success message with animation
            contactForm.reset();
            const formSuccess = document.getElementById('form-success');
            formSuccess.style.display = 'block';
            formSuccess.classList.add('animate__animated', 'animate__fadeIn');
            
            // Hide success message after 5 seconds
            setTimeout(() => {
                formSuccess.classList.add('animate__fadeOut');
                setTimeout(() => {
                    formSuccess.style.display = 'none';
                    formSuccess.classList.remove('animate__animated', 'animate__fadeIn', 'animate__fadeOut');
                }, 500);
            }, 5000);
        }
    });
    
    // Message character counter
    const messageTextarea = document.getElementById('message');
    if (messageTextarea) {
        messageTextarea.addEventListener('input', function() {
            const charCount = this.value.length;
            const charCountElement = document.getElementById('charCount');
            if (charCountElement) {
                charCountElement.textContent = charCount;
                
                // Change color when approaching limit
                if (charCount > 400) {
                    charCountElement.style.color = '#E53E3E';
                } else {
                    charCountElement.style.color = '#7F8C8D';
                }
            }
        });
    }
    
    function showError(id, message) {
        const errorElement = document.getElementById(id);
        if (!errorElement) return;
        
        errorElement.textContent = message;
        errorElement.style.display = 'block';
        
        // Add shake animation to the parent form group
        const formGroup = errorElement.closest('.form-group');
        if (formGroup) {
            formGroup.classList.add('shake');
            
            // Remove shake class after animation completes
            setTimeout(() => {
                formGroup.classList.remove('shake');
            }, 500);
        }
    }
}

// Scroll Animations for Page Elements
function initScrollAnimations() {
    // Elements to animate on scroll
    const elements = document.querySelectorAll('.feature-card, .research-card, .about-stat, .mission-card, .vision-card, .team-member, .contact-item');
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('animate-in');
                // Remove observer after animation
                observer.unobserve(entry.target);
            }
        });
    }, {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    });
    
    // Add initial styles
    elements.forEach((element, index) => {
        // Set initial state - slightly down and faded out
        element.style.opacity = '0';
        element.style.transform = 'translateY(30px)';
        element.style.transition = `all 0.5s ease ${index * 0.1}s`;
        
        // Create CSS for the animation
        const style = document.createElement('style');
        style.textContent = `
            .animate-in {
                opacity: 1 !important;
                transform: translateY(0) !important;
            }
        `;
        document.head.appendChild(style);
        
        // Observe element
        observer.observe(element);
    });
    
    // Section titles animation
    const sectionTitles = document.querySelectorAll('.section-title');
    const titleObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('title-animate');
                titleObserver.unobserve(entry.target);
            }
        });
    }, {
        threshold: 0.5
    });
    
    sectionTitles.forEach(title => {
        title.style.opacity = '0';
        title.style.transform = 'translateY(20px)';
        title.style.transition = 'all 0.6s ease';
        
        const style = document.createElement('style');
        style.textContent = `
            .title-animate {
                opacity: 1 !important;
                transform: translateY(0) !important;
            }
        `;
        document.head.appendChild(style);
        
        titleObserver.observe(title);
    });
}

// Enhanced Team Member Card Effects
function initTeamCardEffects() {
    const teamMembers = document.querySelectorAll('.team-member');
    
    teamMembers.forEach(member => {
        member.addEventListener('mouseenter', function() {
            const photo = this.querySelector('.team-photo');
            const info = this.querySelector('.team-info');
            
            if (photo && info) {
                // Create overlay effect
                photo.style.transform = 'scale(1.05)';
                info.style.transform = 'translateY(-80px)';
            }
        });
        
        member.addEventListener('mouseleave', function() {
            const photo = this.querySelector('.team-photo');
            const info = this.querySelector('.team-info');
            
            if (photo && info) {
                photo.style.transform = '';
                info.style.transform = '';
            }
        });
    });
}

// Add scroll-to-top functionality for chat button when at page bottom
function initScrollToTopFunctionality() {
    const chatButton = document.getElementById('chatButton');
    const chatIcon = chatButton?.querySelector('i');
    const chatBot = document.getElementById('chatBot');
    
    if (!chatButton || !chatIcon) return;
    
    let isScrollToTopMode = false;
    
    // Check scroll position
    window.addEventListener('scroll', function() {
        // Check if we're near the bottom of the page
        const scrollPosition = window.scrollY + window.innerHeight;
        const scrollThreshold = document.body.scrollHeight - 100; // 100px from bottom
        
        if (scrollPosition >= scrollThreshold) {
            // Switch to scroll-to-top mode if not already
            if (!isScrollToTopMode && !chatBot?.classList.contains('active')) {
                isScrollToTopMode = true;
                chatIcon.classList.remove('fa-comment-dots');
                chatIcon.classList.add('fa-arrow-up');
                chatButton.setAttribute('title', 'Scroll to top');
            }
        } else {
            // Switch back to chat mode if not already
            if (isScrollToTopMode) {
                isScrollToTopMode = false;
                chatIcon.classList.remove('fa-arrow-up');
                chatIcon.classList.add('fa-comment-dots');
                chatButton.setAttribute('title', 'Chat with us');
            }
        }
    });
    
    // Original click handler - modified to handle both states
    const originalClickHandler = chatButton.onclick;
    chatButton.onclick = function(e) {
        if (isScrollToTopMode) {
            // Scroll to top functionality
            window.scrollTo({
                top: 0,
                behavior: 'smooth'
            });
        } else {
            // Original chat functionality
            if (originalClickHandler) {
                originalClickHandler.call(this, e);
            } else {
                chatBot.classList.add('active');
                chatButton.classList.add('active');
                document.getElementById('chatInput')?.focus();
            }
        }
    };
} 