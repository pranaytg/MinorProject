# JARVIS Global Hotkey Setup & Testing Guide

## 🚀 Quick Setup

### 1. Start JARVIS Backend
```bash
python agent.py
```

### 2. Start JARVIS Frontend (New Terminal)
```bash
cd jarvis-ui
npm run dev
```

### 3. Start Global Hotkeys (New Terminal or Double-click)
```bash
.\start_global_hotkeys.bat
```

---

## 🎯 How Global Hotkeys Work

### **Shift+J** - Activate Voice Anywhere ✨ **NOW WITH SPEECH!**
- Press **Shift+J** from **anywhere** on your computer
- Opens a **dedicated voice popup window** that works independently 
- **JARVIS speaks responses back to you** with natural voice
- Works even when browser is closed or minimized
- **Automatically starts listening** when opened

### **Shift+Ctrl+J** - Quick Commands
- Opens a text dialog for quick commands
- Type your command and press OK
- Gets processed by JARVIS and shows notification

### **Escape** - Stop Voice (if active)
- Stops voice interface if it's currently listening

---

## 🔊 **NEW VOICE FEATURES**

### **Text-to-Speech Integration**
- JARVIS now **speaks all responses** using browser TTS
- Optimized for natural, JARVIS-like voice experience
- Configurable voice settings (rate, pitch, volume)

### **Independent Voice Windows**
- **No more tab dependency!** Voice popup opens in its own window
- Works across multiple desktops and workspaces
- Auto-closes after 3 minutes to prevent clutter

### **Multiple Opening Methods**
1. **HTML Popup** - Standalone file that works without Next.js
2. **Next.js Page** - Full React component with advanced features  
3. **Browser Fallback** - Regular tab if popup methods fail

---

## 🧪 Testing

### Test Backend Connection
```bash
python test_global_hotkey.py
```

### Test Global Hotkeys
1. **Make sure JARVIS backend is running** (`python agent.py`)
2. **Start global hotkeys** (`.\start_global_hotkeys.bat`)  
3. **Go to any application** (Notepad, Discord, Games, etc.)
4. **Press Shift+J from anywhere**
5. **Voice popup opens and starts listening automatically!**
6. **Speak your command and hear JARVIS respond! 🗣️**

---

## 🔧 Troubleshooting

### "ModuleNotFoundError: No module named 'keyboard'"
```bash
pip install keyboard pygetwindow requests
```

### Global hotkeys not working:
1. Make sure JARVIS backend is running (`python agent.py`)
2. Make sure global hotkey script is running (`.\start_global_hotkeys.bat`)
3. Try running as Administrator if needed

### Voice popup not opening:
1. Check if backend is running (`python agent.py`)
2. Make sure Edge/Chrome is installed
3. Check console in global hotkey terminal for errors

### No speech output:
1. Check browser microphone/speaker permissions
2. Try a different browser
3. Ensure system volume is up

---

## 📝 System Architecture

```
Global Hotkey (Shift+J) 
    ↓
Opens Dedicated Voice Window (jarvis-voice-popup.html)
    ↓
Voice Window connects to Backend (/api/chat)
    ↓
JARVIS processes request and responds
    ↓
Response is both displayed AND spoken via TTS
```

**Two approaches for maximum reliability:**
1. **Standalone HTML popup** - Works without Next.js running
2. **Next.js voice page** - Full React component with advanced features

---

## 🎯 Pro Tips

- **Works from anywhere:** Games, apps, desktop, other browsers
- **Auto-listening:** Voice popup starts listening immediately
- **Smart cleanup:** Windows auto-close after 3 minutes
- **Multiple methods:** Falls back gracefully if one method fails
- **True TTS:** Hear JARVIS speak responses naturally

---

## � **What's New:**

✅ **Voice popup now SPEAKS responses**  
✅ **Works across ALL tabs and applications**  
✅ **Independent popup windows**  
✅ **Multiple opening methods for reliability**  
✅ **Auto-listening on popup open**  
✅ **JARVIS-optimized voice settings**

**Your JARVIS now has true system-wide voice activation with speech output! 🚀🗣️**