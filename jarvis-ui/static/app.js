const form = document.getElementById('chat-form');
const input = document.getElementById('user-input');
const chatBox = document.getElementById('chat-box');
const sendBtn = document.getElementById('send-btn');
const sendText = document.getElementById('send-text');
const loading = document.getElementById('loading');

// Add initial welcome message
appendMessage('agent', 'Hello! I\'m JARVIS v2.0, your enhanced AI assistant. I now have advanced capabilities including web search, system control, weather data, stock information, calculations, Wikipedia research, and conversation memory. How can I assist you today?');

form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const userText = input.value.trim();
    if (!userText) return;
    
    // Disable input and show loading
    setLoading(true);
    
    // Add user message
    appendMessage('user', userText);
    input.value = '';
    
    // Add temporary agent message with loading
    const tempMessage = appendMessage('agent', '');
    showTypingIndicator(tempMessage);
    
    try {
        const response = await fetch('/ask_agent', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ input: userText })
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        
        // Replace loading message with actual response
        hideTypingIndicator(tempMessage);
        tempMessage.querySelector('.message-content').textContent = data.output;
        
    } catch (error) {
        console.error('Error:', error);
        hideTypingIndicator(tempMessage);
        tempMessage.querySelector('.message-content').textContent = 'Sorry, I encountered an error. Please try again.';
        tempMessage.querySelector('.message-content').style.color = '#ef4444';
    } finally {
        setLoading(false);
    }
});

function appendMessage(sender, text) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}-message`;
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    contentDiv.textContent = text;
    
    messageDiv.appendChild(contentDiv);
    chatBox.appendChild(messageDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
    
    return messageDiv;
}

function showTypingIndicator(messageElement) {
    const content = messageElement.querySelector('.message-content');
    content.innerHTML = '<span class="loading-dots">Thinking...</span>';
}

function hideTypingIndicator(messageElement) {
    // This will be replaced with actual content by the caller
}

function setLoading(isLoading) {
    sendBtn.disabled = isLoading;
    input.disabled = isLoading;
    
    if (isLoading) {
        sendText.style.display = 'none';
        loading.style.display = 'inline';
    } else {
        sendText.style.display = 'inline';
        loading.style.display = 'none';
    }
}

// Allow Enter key to submit
input.addEventListener('keypress', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        form.dispatchEvent(new Event('submit'));
    }
});

// Auto-focus input
input.focus();

// Clear chat function
function clearChat() {
    chatBox.innerHTML = '';
    
    // Clear server-side memory
    fetch('/clear_memory', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' }
    }).then(() => {
        appendMessage('agent', 'Hello! I\'m JARVIS v2.0, your enhanced AI assistant. I can help with web searches, system control, weather, stocks, calculations, Wikipedia research, and much more. How can I assist you today?');
    }).catch(() => {
        appendMessage('agent', 'Hello! I\'m JARVIS v2.0, your enhanced AI assistant. How can I help you today?');
    });
    
    input.focus();
}
