# JARVIS v3.0 - Enhanced AI Assistant

🤖 **Your next-generation AI assistant with vision, voice, and system control**

JARVIS v3.0 is a comprehensive AI assistant inspired by Tony Stark's AI companion, featuring:
- 🧠 **Enhanced AI Brain** with GPT-4o-mini multi-model architecture
- 👁️ **Advanced Vision System** with webcam and screen capture
- 🎤 **Voice Interface** with text-to-speech output
- 🛠️ **System Control** with comprehensive Windows operations  
- ⌨️ **Global Hotkeys** that work anywhere on your system

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 18+
- Windows 10/11 (for global hotkeys)

### Installation

1. **Clone and setup the project:**
```bash
cd "c:\Users\prana\OneDrive\Desktop\MinorProject"
pip install -r requirements.txt
```

2. **Setup environment variables:**
Create a `.env` file with your OpenAI API key:
```
OPENAI_API_KEY=your_api_key_here
```

3. **Install frontend dependencies:**
```bash
cd jarvis-ui
npm install
```

4. **Start JARVIS (Easy Way):**
Double-click `start_jarvis.bat` - this will start everything automatically!

**Or start manually:**

5a. **Start the backend:**
```bash
python agent.py
```

5b. **Start the frontend:**
```bash
cd jarvis-ui
npm run dev
```

5c. **Start global hotkeys:**
```bash
python global_hotkey.py
```

## 🎯 Features

### 🧠 Enhanced AI Brain
- **Multi-Model Architecture**: Three specialized GPT-4o-mini models for different tasks
- **Advanced Reasoning**: Sophisticated problem-solving and analysis
- **Memory Management**: Conversation context and learning
- **Cost Optimized**: Using GPT-4o-mini for efficient operations

### 👁️ Vision System
- **Webcam Analysis**: See through your camera with AI vision
- **Screen Capture**: Analyze what's on your screen
- **Image Understanding**: Process and analyze any visual content
- **OpenAI Vision API**: Powered by advanced computer vision

**Vision Commands:**
```
"analyze webcam"
"show me what's on my screen"
"webcam check if anyone is in the room"
"screen help me understand this error message"
```

### 🎤 Voice Interface
- **Speech Recognition**: Natural voice commands
- **Text-to-Speech**: JARVIS speaks back to you
- **Voice Popup**: Quick voice access with Shift+J
- **Natural Conversation**: Smooth voice interactions

### 🛠️ System Control
- **Application Management**: Open, close, and manage apps
- **System Information**: CPU, memory, processes monitoring
- **File Operations**: Create, move, delete files and folders
- **Process Control**: Manage running applications

**System Commands:**
```
"open notepad"
"show system info"
"kill chrome process"
"create a folder called projects"
```

### ⌨️ Global Hotkeys (System-wide)

| Hotkey | Action |
|--------|--------|
| `Shift+J` | Activate JARVIS voice anywhere |
| `Shift+Ctrl+J` | Quick command dialog |
| `Escape` | Stop voice (if active) |

These hotkeys work **anywhere** on your system, not just in the browser!

## 🖥️ Usage

### Web Interface
- Open http://localhost:3000
- Type or use voice commands
- Press `Shift+J` in browser for voice popup

### Global Voice Access
- Press `Shift+J` anywhere on your system
- Speak your command naturally
- JARVIS will respond with voice and action

### Example Commands

**General AI:**
- "What's the weather like?"
- "Explain quantum computing"
- "Help me write a Python function"

**Vision Analysis:**
- "What do you see on my webcam?"
- "Analyze my screen and tell me what apps are running"
- "Look at my screen and help me fix this error"

**System Control:**
- "Open Visual Studio Code"
- "Show me my CPU usage"
- "Close all Chrome windows"
- "Create a new folder on desktop"

**Voice Interaction:**
- Just press `Shift+J` and speak naturally
- JARVIS will understand and respond with voice

## 🏗️ Architecture

```
JARVIS v3.0/
├── agent.py              # Enhanced JARVIS brain with all capabilities
├── global_hotkey.py      # System-wide hotkey management  
├── requirements.txt      # Python dependencies
├── start_jarvis.bat     # Complete startup script
├── .env                 # Environment configuration
└── jarvis-ui/           # Next.js frontend
    ├── app/
    │   └── page.tsx     # Main interface
    └── components/
        └── VoicePopup.tsx # Voice interface component
```

## 🔧 Configuration

### AI Models
- **Primary LLM**: GPT-4o-mini (cost-optimized)
- **Fast LLM**: GPT-4o-mini (quick responses)
- **Creative LLM**: GPT-4o-mini (creative tasks)

### Voice Settings
- **TTS Engine**: pyttsx3 with natural voice
- **Speech Rate**: 180 WPM
- **Voice Auto-activation**: Enabled with Shift+J

### Vision Settings
- **Webcam Resolution**: Auto-detected, optimized for API
- **Screen Capture**: Full screen, compressed for efficiency
- **Vision Model**: GPT-4o-mini with vision capabilities

## 🚨 Troubleshooting

### Common Issues

**1. Global hotkeys not working:**
- Run as Administrator
- Check if other apps are using the same hotkeys
- Restart the global_hotkey.py script

**2. Voice not working:**
- Check microphone permissions
- Ensure pyttsx3 is installed
- Test in different browsers

**3. Vision not working:**
- Check webcam permissions
- Ensure OpenCV is properly installed
- Verify OpenAI API key has vision access

**4. Backend connection error:**
- Ensure backend is running on localhost:8000
- Check firewall settings
- Verify all dependencies are installed

### Logs and Debugging
- Backend logs: Check console where main.py is running
- Frontend logs: Check browser developer console
- Hotkey logs: Check console where global_hotkey.py is running

## 🔐 Security & Privacy

- **Local Processing**: Most operations run locally
- **API Security**: OpenAI API calls are encrypted
- **Camera Access**: Only when explicitly requested
- **No Data Storage**: Conversations are not permanently stored
- **Secure Hotkeys**: Global hotkeys are sandboxed

## 🆙 Updates & Roadmap

### Current Version: 3.0.0
- ✅ Enhanced AI Brain with GPT-4o-mini
- ✅ Advanced Vision System
- ✅ Voice Output (TTS)
- ✅ Global Hotkey System
- ✅ System Control Tools

### Planned Features:
- 🔄 Enhanced memory persistence
- 🌐 Web browsing capabilities
- 📧 Email integration
- 📅 Calendar management
- 🏠 Smart home control

## 💝 Support

For issues, feature requests, or questions:
1. Check the troubleshooting section
2. Review console logs for errors
3. Ensure all dependencies are installed
4. Verify API keys and permissions

## 📄 License

This project is for educational and personal use. Please respect OpenAI's usage policies and local regulations regarding AI assistants.

---

**Made with ❤️ for the future of AI assistance**

*"Sometimes you gotta run before you can walk."* - Tony Stark
