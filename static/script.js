const chatMessages = document.getElementById('chatMessages');
const userInput = document.getElementById('userInput');
const sendBtn = document.getElementById('sendBtn');
const resetBtn = document.getElementById('resetBtn');
const quickActions = document.getElementById('quickActions');

// Send message
async function sendMessage(message) {
    if (!message.trim()) return;
    
    // Display user message
    addMessage(message, 'user');
    userInput.value = '';
    sendBtn.disabled = true;
    
    try {
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ message })
        });
        
        const data = await response.json();
        
        // Display bot response
        addMessage(data.response, 'bot', data.confidence, data.suggestions);
        
    } catch (error) {
        addMessage('Sorry, something went wrong. Please try again.', 'bot');
    } finally {
        sendBtn.disabled = false;
        userInput.focus();
    }
}

// Add message to chat
function addMessage(text, sender, confidence = null, suggestions = []) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}-message`;
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    contentDiv.textContent = text;
    
    // Add confidence badge for bot messages
    if (sender === 'bot' && confidence !== null) {
        const badge = document.createElement('div');
        badge.className = 'confidence-badge';
        badge.textContent = `Confidence: ${(confidence * 100).toFixed(0)}%`;
        contentDiv.appendChild(badge);
    }
    
    // Add suggestions if available
    if (suggestions && suggestions.length > 0) {
        const suggestionsDiv = document.createElement('div');
        suggestionsDiv.className = 'suggestions';
        
        suggestions.forEach(suggestion => {
            const btn = document.createElement('button');
            btn.className = 'suggestion-btn';
            btn.textContent = suggestion.text;
            btn.onclick = () => sendMessage(suggestion.text);
            suggestionsDiv.appendChild(btn);
        });
        
        contentDiv.appendChild(suggestionsDiv);
    }
    
    messageDiv.appendChild(contentDiv);
    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Reset conversation
async function resetConversation() {
    try {
        await fetch('/api/reset', { method: 'POST' });
        chatMessages.innerHTML = `
            <div class="message bot-message">
                <div class="message-content">
                    Hello! I'm your virtual assistant. How can I help you today?
                </div>
            </div>
        `;
    } catch (error) {
        console.error('Reset failed:', error);
    }
}

// Event listeners
sendBtn.addEventListener('click', () => sendMessage(userInput.value));

userInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        sendMessage(userInput.value);
    }
});

resetBtn.addEventListener('click', resetConversation);

// Quick action buttons
quickActions.addEventListener('click', (e) => {
    if (e.target.classList.contains('quick-btn')) {
        const query = e.target.getAttribute('data-query');
        sendMessage(query);
    }
});

// Focus input on load
userInput.focus();
