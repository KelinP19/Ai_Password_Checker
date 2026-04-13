const passwordInput = document.getElementById('passwordInput');
const toggleVisibility = document.getElementById('toggleVisibility');
const resultsSection = document.getElementById('resultsSection');
const meterBar = document.getElementById('meterBar');
const strengthLabel = document.getElementById('strengthLabel');
const timeToCrackSpan = document.querySelector('#timeToCrack span');
const guessesLabelSpan = document.querySelector('#guessesLabel span');
const feedbackBox = document.getElementById('feedbackBox');
const warningBox = document.getElementById('warningBox');
const warningText = document.getElementById('warningText');
const suggestionsList = document.getElementById('suggestionsList');

const API_URL = 'http://127.0.0.1:8000/api/check';

// Colors for different strength levels
const STRENGTH_COLORS = [
    'var(--color-0)', // 0: Very Weak
    'var(--color-1)', // 1: Weak
    'var(--color-2)', // 2: Fair
    'var(--color-3)', // 3: Strong
    'var(--color-4)'  // 4: Very Strong
];

const STRENGTH_LABELS = [
    'Very Weak',
    'Weak',
    'Fair',
    'Strong',
    'Very Strong'
];

// Debounce function to limit API calls
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// Format number (e.g. 10000 -> 10,000)
function formatNumber(num) {
    if (num > 1e12) return (num / 1e12).toFixed(1) + ' Trillion';
    if (num > 1e9) return (num / 1e9).toFixed(1) + ' Billion';
    if (num > 1e6) return (num / 1e6).toFixed(1) + ' Million';
    return num.toLocaleString();
}

// Convert guesses to approximate time string (offline attack rate ~ 10B/sec)
function guessesToTimeString(guesses) {
    const ratePerSecond = 10000000000; // 10 Billion guesses per second (modern crack rig)
    const seconds = guesses / ratePerSecond;

    if (seconds < 1) return 'Instant';
    if (seconds < 60) return `${Math.round(seconds)} seconds`;
    if (seconds < 3600) return `${Math.round(seconds / 60)} minutes`;
    if (seconds < 86400) return `${Math.round(seconds / 3600)} hours`;
    if (seconds < 2592000) return `${Math.round(seconds / 86400)} days`;
    if (seconds < 31536000) return `${Math.round(seconds / 2592000)} months`;
    if (seconds < 3153600000) return `${Math.round(seconds / 31536000)} years`;
    return 'Centuries';
}

async function updateStrength(password) {
    if (!password) {
        resultsSection.classList.add('hidden');
        return;
    }

    resultsSection.classList.remove('hidden');
    meterBar.style.width = '10%'; // Loading state
    meterBar.style.backgroundColor = '#ccc';
    meterBar.style.boxShadow = 'none';

    try {
        const response = await fetch(API_URL, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ password: password })
        });

        if (!response.ok) throw new Error('Network response was not ok');

        const data = await response.json();
        
        // Update UI
        const score = data.score;
        const color = STRENGTH_COLORS[score];
        
        meterBar.style.width = `${(score + 1) * 20}%`;
        meterBar.style.backgroundColor = color;
        meterBar.style.boxShadow = `0 0 15px ${color}`;
        
        strengthLabel.textContent = STRENGTH_LABELS[score];
        strengthLabel.style.color = color;
        
        timeToCrackSpan.textContent = guessesToTimeString(data.guesses);
        guessesLabelSpan.textContent = formatNumber(data.guesses);

        // Feedback
        const feedback = data.feedback;
        suggestionsList.innerHTML = '';
        
        let hasFeedback = false;

        if (feedback.warning) {
            warningText.textContent = feedback.warning;
            warningBox.style.display = 'flex';
            hasFeedback = true;
        } else {
            warningBox.style.display = 'none';
        }

        if (feedback.suggestions && feedback.suggestions.length > 0) {
            feedback.suggestions.forEach(s => {
                const li = document.createElement('li');
                li.textContent = s;
                suggestionsList.appendChild(li);
            });
            suggestionsList.style.display = 'block';
            hasFeedback = true;
        } else {
            suggestionsList.style.display = 'none';
        }

        if (hasFeedback) {
            feedbackBox.classList.remove('hidden');
        } else {
            feedbackBox.classList.add('hidden');
        }

    } catch (error) {
        console.error('Error fetching strength:', error);
        strengthLabel.textContent = "Error Analysis";
        strengthLabel.style.color = "var(--text-muted)";
    }
}

const debouncedUpdateStrength = debounce((val) => updateStrength(val), 300);

passwordInput.addEventListener('input', (e) => {
    debouncedUpdateStrength(e.target.value);
});

// Toggle Password Visibility
toggleVisibility.addEventListener('click', () => {
    const type = passwordInput.getAttribute('type') === 'password' ? 'text' : 'password';
    passwordInput.setAttribute('type', type);
    
    const icon = toggleVisibility.querySelector('i');
    if (type === 'text') {
        icon.classList.remove('fa-eye');
        icon.classList.add('fa-eye-slash');
    } else {
        icon.classList.remove('fa-eye-slash');
        icon.classList.add('fa-eye');
    }
});
