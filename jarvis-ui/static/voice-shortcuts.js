// === JARVIS VOICE POPUP FUNCTIONALITY ===

// Global keyboard shortcut for voice popup (Shift + J)
document.addEventListener('keydown', function(e) {
    if (e.shiftKey && e.key.toLowerCase() === 'j') {
        e.preventDefault();
        openJarvisVoicePopup();
    }
});

function openJarvisVoicePopup() {
    // Calculate center position
    const width = 400;
    const height = 600;
    const left = (screen.width / 2) - (width / 2);
    const top = (screen.height / 2) - (height / 2);
    
    // Open popup with voice parameter
    const popup = window.open(
        '/popup?voice=1',
        'JARVIS_Voice_Assistant',
        `width=${width},height=${height},top=${top},left=${left},` +
        'resizable=yes,scrollbars=no,status=no,menubar=no,toolbar=no,location=no'
    );
    
    // Focus the popup
    if (popup) {
        popup.focus();
    }
}

// Add a floating voice button for easy access
function addFloatingVoiceButton() {
    const floatingBtn = document.createElement('div');
    floatingBtn.innerHTML = `
        <div style="
            position: fixed;
            bottom: 30px;
            right: 30px;
            width: 60px;
            height: 60px;
            background: linear-gradient(135deg, #10b981, #059669);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            box-shadow: 0 4px 20px rgba(16, 185, 129, 0.4);
            z-index: 1000;
            transition: all 0.3s ease;
            color: white;
            font-size: 24px;
        " 
        title="Open JARVIS Voice Assistant (Shift+J)"
        onmouseover="this.style.transform='scale(1.1)'; this.style.boxShadow='0 6px 25px rgba(16, 185, 129, 0.6)'"
        onmouseout="this.style.transform='scale(1)'; this.style.boxShadow='0 4px 20px rgba(16, 185, 129, 0.4)'"
        onclick="openJarvisVoicePopup()">
            <i class="fas fa-microphone"></i>
        </div>
    `;
    
    document.body.appendChild(floatingBtn);
}

// Add the floating button when page loads
document.addEventListener('DOMContentLoaded', () => {
    addFloatingVoiceButton();
});
