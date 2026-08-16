/**
 * Password Visibility Toggle - Universal Eye Button Functionality
 * This script adds eye button functionality to all password fields across the application
 */

document.addEventListener('DOMContentLoaded', function() {
    // Function to add password toggle to any password field
    function addPasswordToggle(passwordInput, toggleButtonId, eyeIconId) {
        const toggleButton = document.getElementById(toggleButtonId);
        const eyeIcon = document.getElementById(eyeIconId);
        
        if (toggleButton && passwordInput) {
            toggleButton.addEventListener('click', function() {
                const type = passwordInput.getAttribute('type') === 'password' ? 'text' : 'password';
                passwordInput.setAttribute('type', type);
                
                // Toggle eye icon
                if (type === 'text') {
                    eyeIcon.classList.remove('fa-eye');
                    eyeIcon.classList.add('fa-eye-slash');
                } else {
                    eyeIcon.classList.remove('fa-eye-slash');
                    eyeIcon.classList.add('fa-eye');
                }
            });
        }
    }
    
    // Login forms
    // Patient Login
    addPasswordToggle(
        document.querySelector('input[name="password"]'),
        'togglePassword',
        'eyeIcon'
    );
    
    // Admin Login
    addPasswordToggle(
        document.querySelector('input[name="password"]'),
        'togglePassword',
        'eyeIcon'
    );
    
    // Registration forms
    // Patient Registration
    addPasswordToggle(
        document.getElementById('password'),
        'togglePassword',
        'eyeIcon'
    );
    
    addPasswordToggle(
        document.getElementById('confirmPassword'),
        'toggleConfirmPassword',
        'eyeIconConfirm'
    );
    
    // Admin Profile - Change Password Modal
    addPasswordToggle(
        document.getElementById('currentPassword'),
        'toggleCurrentPassword',
        'eyeIconCurrent'
    );
    
    addPasswordToggle(
        document.getElementById('newPassword'),
        'toggleNewPassword',
        'eyeIconNew'
    );
    
    addPasswordToggle(
        document.getElementById('confirmNewPassword'),
        'toggleConfirmNewPassword',
        'eyeIconConfirmNew'
    );
    
    // Patient Profile - Change Password Form
    addPasswordToggle(
        document.getElementById('current-password'),
        'toggleCurrentPassword',
        'eyeIconCurrent'
    );
    
    addPasswordToggle(
        document.getElementById('new-password'),
        'toggleNewPassword',
        'eyeIconNew'
    );
    
    addPasswordToggle(
        document.getElementById('confirm-password'),
        'toggleConfirmPassword',
        'eyeIconConfirm'
    );
    
    // Generic function to handle any password field with eye button
    function initializePasswordToggles() {
        const passwordInputs = document.querySelectorAll('input[type="password"]');
        passwordInputs.forEach((input, index) => {
            const parent = input.parentElement;
            if (parent && parent.classList.contains('input-group')) {
                const toggleButton = parent.querySelector('button[id*="toggle"], button[id*="Toggle"]');
                const eyeIcon = parent.querySelector('i[id*="eye"], i[id*="Eye"]');
                
                if (toggleButton && eyeIcon) {
                    toggleButton.addEventListener('click', function() {
                        const type = input.getAttribute('type') === 'password' ? 'text' : 'password';
                        input.setAttribute('type', type);
                        
                        if (type === 'text') {
                            eyeIcon.classList.remove('fa-eye');
                            eyeIcon.classList.add('fa-eye-slash');
                        } else {
                            eyeIcon.classList.remove('fa-eye-slash');
                            eyeIcon.classList.add('fa-eye');
                        }
                    });
                }
            }
        });
    }
    
    // Initialize all password toggles
    initializePasswordToggles();
    
    // Re-initialize when modals are shown (for dynamically loaded content)
    const modals = document.querySelectorAll('.modal');
    modals.forEach(modal => {
        modal.addEventListener('shown.bs.modal', function() {
            initializePasswordToggles();
        });
    });
});

console.log('Password toggle functionality loaded successfully!');
