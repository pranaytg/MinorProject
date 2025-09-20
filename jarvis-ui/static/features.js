// Enhanced features for JARVIS UI
// This file adds additional functionality like conversation management, themes, etc.

class ConversationManager {
    constructor() {
        this.conversations = [];
        this.currentId = null;
        this.storageKey = 'jarvis_conversations';
        this.loadConversations();
    }
    
    loadConversations() {
        try {
            const saved = localStorage.getItem(this.storageKey);
            if (saved) {
                this.conversations = JSON.parse(saved);
            }
        } catch (error) {
            console.warn('Failed to load conversations:', error);
            this.conversations = [];
        }
    }
    
    saveConversations() {
        try {
            localStorage.setItem(this.storageKey, JSON.stringify(this.conversations));
        } catch (error) {
            console.warn('Failed to save conversations:', error);
        }
    }
    
    createNew() {
        const conversation = {
            id: Date.now(),
            title: 'New Chat',
            messages: [],
            timestamp: new Date().toISOString()
        };
        
        this.conversations.unshift(conversation);
        this.currentId = conversation.id;
        this.saveConversations();
        return conversation;
    }
    
    updateTitle(id, title) {
        const conv = this.conversations.find(c => c.id === id);
        if (conv) {
            conv.title = title.substring(0, 50) + (title.length > 50 ? '...' : '');
            this.saveConversations();
        }
    }
    
    addMessage(message) {
        const conv = this.conversations.find(c => c.id === this.currentId);
        if (conv) {
            conv.messages.push(message);
            // Auto-generate title from first user message
            if (conv.title === 'New Chat' && message.type === 'user') {
                this.updateTitle(this.currentId, message.content);
            }
            this.saveConversations();
        }
    }
    
    getCurrent() {
        return this.conversations.find(c => c.id === this.currentId);
    }
    
    delete(id) {
        this.conversations = this.conversations.filter(c => c.id !== id);
        if (this.currentId === id) {
            this.currentId = this.conversations[0]?.id || null;
        }
        this.saveConversations();
    }
}

class ThemeManager {
    constructor() {
        this.currentTheme = localStorage.getItem('jarvis_theme') || 'dark';
        this.applyTheme();
    }
    
    applyTheme() {
        document.documentElement.setAttribute('data-theme', this.currentTheme);
        localStorage.setItem('jarvis_theme', this.currentTheme);
    }
    
    toggle() {
        this.currentTheme = this.currentTheme === 'dark' ? 'light' : 'dark';
        this.applyTheme();
    }
}

class ToolsPanel {
    constructor() {
        this.isVisible = false;
        this.tools = [
            { name: 'Web Search', icon: 'fas fa-search', description: 'Search the web for current information' },
            { name: 'Weather', icon: 'fas fa-cloud-sun', description: 'Get weather information for any location' },
            { name: 'Stocks', icon: 'fas fa-chart-line', description: 'Get real-time stock prices and market data' },
            { name: 'Wikipedia', icon: 'fab fa-wikipedia-w', description: 'Search Wikipedia for detailed information' },
            { name: 'Calculator', icon: 'fas fa-calculator', description: 'Perform mathematical calculations' },
            { name: 'System Control', icon: 'fas fa-microchip', description: 'Monitor and control system functions' },
            { name: 'Time/Date', icon: 'fas fa-clock', description: 'Get current time and date information' }
        ];
    }
    
    createPanel() {
        const panel = document.createElement('div');
        panel.className = 'tools-panel hidden';
        panel.innerHTML = `
            <div class="tools-header">
                <h3><i class="fas fa-tools"></i> Available Tools</h3>
                <button class="close-btn" onclick="toolsPanel.hide()">
                    <i class="fas fa-times"></i>
                </button>
            </div>
            <div class="tools-grid">
                ${this.tools.map(tool => `
                    <div class="tool-card" onclick="toolsPanel.insertExample('${tool.name}')">
                        <i class="${tool.icon}"></i>
                        <h4>${tool.name}</h4>
                        <p>${tool.description}</p>
                    </div>
                `).join('')}
            </div>
        `;
        
        document.body.appendChild(panel);
        return panel;
    }
    
    show() {
        if (!this.panel) {
            this.panel = this.createPanel();
        }
        this.panel.classList.remove('hidden');
        this.isVisible = true;
    }
    
    hide() {
        if (this.panel) {
            this.panel.classList.add('hidden');
        }
        this.isVisible = false;
    }
    
    toggle() {
        this.isVisible ? this.hide() : this.show();
    }
    
    insertExample(toolName) {
        const examples = {
            'Web Search': 'Search for the latest news about artificial intelligence',
            'Weather': 'What\'s the weather like in New York?',
            'Stocks': 'Get the current stock price of Apple (AAPL)',
            'Wikipedia': 'Tell me about quantum computing',
            'Calculator': 'Calculate 15% of 1250',
            'System Control': 'Show me my system information',
            'Time/Date': 'What time is it now?'
        };
        
        const input = document.getElementById('user-input');
        if (input && examples[toolName]) {
            input.value = examples[toolName];
            input.focus();
            this.hide();
        }
    }
}

// Global instances
let conversationManager, themeManager, toolsPanel;

// Initialize enhanced features
document.addEventListener('DOMContentLoaded', () => {
    conversationManager = new ConversationManager();
    themeManager = new ThemeManager();
    toolsPanel = new ToolsPanel();
    
    // Add tools button to sidebar
    addToolsButton();
    // Add theme toggle button
    addThemeToggle();
});

function addToolsButton() {
    const sidebar = document.querySelector('.sidebar-header');
    if (sidebar) {
        const toolsBtn = document.createElement('button');
        toolsBtn.className = 'tools-btn';
        toolsBtn.innerHTML = '<i class="fas fa-tools"></i> Tools';
        toolsBtn.onclick = () => toolsPanel.toggle();
        
        const style = document.createElement('style');
        style.textContent = `
            .tools-btn {
                width: 100%;
                padding: 8px 12px;
                background: var(--glass-bg);
                border: 1px solid var(--glass-border);
                border-radius: 8px;
                color: var(--secondary-text);
                font-size: 0.9rem;
                cursor: pointer;
                transition: all 0.3s ease;
                margin-top: 10px;
            }
            .tools-btn:hover {
                background: var(--hover-bg);
                color: var(--primary-text);
            }
            .tools-panel {
                position: fixed;
                top: 50%;
                left: 50%;
                transform: translate(-50%, -50%);
                background: var(--secondary-bg);
                border: 1px solid var(--border-color);
                border-radius: 16px;
                padding: 24px;
                max-width: 600px;
                width: 90%;
                max-height: 80vh;
                overflow-y: auto;
                z-index: 1000;
                box-shadow: 0 20px 40px rgba(0, 0, 0, 0.3);
            }
            .tools-header {
                display: flex;
                justify-content: space-between;
                align-items: center;
                margin-bottom: 20px;
                padding-bottom: 16px;
                border-bottom: 1px solid var(--border-color);
            }
            .tools-header h3 {
                color: var(--primary-text);
                margin: 0;
            }
            .close-btn {
                background: none;
                border: none;
                color: var(--secondary-text);
                font-size: 1.2rem;
                cursor: pointer;
                padding: 4px;
                border-radius: 4px;
                transition: all 0.3s ease;
            }
            .close-btn:hover {
                background: var(--hover-bg);
                color: var(--primary-text);
            }
            .tools-grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
                gap: 16px;
            }
            .tool-card {
                background: var(--primary-bg);
                border: 1px solid var(--border-color);
                border-radius: 12px;
                padding: 16px;
                cursor: pointer;
                transition: all 0.3s ease;
            }
            .tool-card:hover {
                border-color: var(--accent-color);
                transform: translateY(-2px);
                box-shadow: 0 8px 25px rgba(102, 126, 234, 0.2);
            }
            .tool-card i {
                font-size: 2rem;
                color: var(--accent-color);
                margin-bottom: 12px;
            }
            .tool-card h4 {
                color: var(--primary-text);
                margin: 0 0 8px 0;
                font-size: 1.1rem;
            }
            .tool-card p {
                color: var(--secondary-text);
                margin: 0;
                font-size: 0.9rem;
                line-height: 1.4;
            }
        `;
        document.head.appendChild(style);
        sidebar.appendChild(toolsBtn);
    }
}

function addThemeToggle() {
    const userInfo = document.querySelector('.user-info');
    if (userInfo) {
        const themeBtn = document.createElement('button');
        themeBtn.className = 'theme-toggle';
        themeBtn.innerHTML = '<i class="fas fa-moon"></i>';
        themeBtn.onclick = () => {
            themeManager.toggle();
            themeBtn.innerHTML = themeManager.currentTheme === 'dark' ? 
                '<i class="fas fa-moon"></i>' : '<i class="fas fa-sun"></i>';
        };
        
        const style = document.createElement('style');
        style.textContent = `
            .theme-toggle {
                background: none;
                border: none;
                color: var(--secondary-text);
                font-size: 1.2rem;
                cursor: pointer;
                padding: 8px;
                border-radius: 8px;
                transition: all 0.3s ease;
                margin-left: auto;
            }
            .theme-toggle:hover {
                background: var(--hover-bg);
                color: var(--accent-color);
            }
        `;
        document.head.appendChild(style);
        
        userInfo.style.justifyContent = 'space-between';
        userInfo.appendChild(themeBtn);
    }
}
