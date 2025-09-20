'use client';

import React, { useState, useEffect, useRef } from 'react';
import VoicePopup from '../components/VoicePopup';

interface Message {
  id: number;
  type: 'user' | 'agent';
  content: string;
  timestamp: Date;
}

export default function Home() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [messageCount, setMessageCount] = useState(0);
  const [isVoicePopupOpen, setIsVoicePopupOpen] = useState(false);
  
  const chatBoxRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    // Add welcome message
    const welcomeMessage: Message = {
      id: 1,
      type: 'agent',
      content: "Hello! I'm JARVIS v3.0, your next-generation AI assistant with multi-model brain intelligence. How can I help you today?",
      timestamp: new Date()
    };
    setMessages([welcomeMessage]);
    setMessageCount(1);

    // Add keyboard shortcut for Shift+J (when focused on page)
    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.shiftKey && e.key.toLowerCase() === 'j') {
        e.preventDefault();
        setIsVoicePopupOpen(true);
      }
    };

    document.addEventListener('keydown', handleKeyDown);

    // Poll for global hotkey activation
    const pollForGlobalHotkey = async () => {
      try {
        const response = await fetch('http://localhost:8000/api/voice-status');
        if (response.ok) {
          const data = await response.json();
          if (data.should_activate_voice) {
            setIsVoicePopupOpen(true);
            // Clear the activation flag
            await fetch('http://localhost:8000/api/activate-voice', {
              method: 'POST',
              headers: { 'Content-Type': 'application/json' },
              body: JSON.stringify({ source: 'frontend_consumed' })
            });
          }
        }
      } catch (error) {
        // Silently fail - backend might not be running
      }
    };

    // Poll every 500ms for global hotkey signals
    const pollInterval = setInterval(pollForGlobalHotkey, 500);

    return () => {
      document.removeEventListener('keydown', handleKeyDown);
      clearInterval(pollInterval);
    };
  }, []);

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const scrollToBottom = () => {
    if (chatBoxRef.current) {
      chatBoxRef.current.scrollTop = chatBoxRef.current.scrollHeight;
    }
  };

  const sendMessage = async (text: string, useVoice: boolean = false) => {
    if (!text.trim() || isLoading) return;

    setIsLoading(true);

    const tempMessage: Message = {
      id: messageCount + 1,
      type: 'user',
      content: text,
      timestamp: new Date()
    };

    setMessages(prev => [...prev, tempMessage]);

    try {
      const response = await fetch('http://localhost:8000/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ 
          message: text,
          use_voice: useVoice 
        })
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const data = await response.json();
      
      const agentMessage: Message = {
        id: messageCount + 2,
        type: 'agent',
        content: data.response || 'Sorry, I couldn\'t process that request.',
        timestamp: new Date()
      };

      setMessages(prev => [...prev, agentMessage]);
      setMessageCount(prev => prev + 2);

    } catch (error) {
      console.error('Error:', error);
      setMessages(prev => [...prev, {
        id: messageCount + 2,
        type: 'agent',
        content: 'Sorry, I encountered an error. Please make sure the JARVIS backend is running on localhost:8000.',
        timestamp: new Date()
      }]);
      setMessageCount(prev => prev + 2);
    } finally {
      setIsLoading(false);
    }
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    sendMessage(input, false);
    setInput('');
  };

  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      sendMessage(input, false);
      setInput('');
    }
  };

  const clearChat = async () => {
    try {
      // Clear conversation memory on backend
      await fetch('http://localhost:8000/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: "clear memory", use_voice: false })
      });
    } catch (error) {
      console.warn('Could not clear server memory:', error);
    }

    // Reset local state
    setMessages([]);
    setMessageCount(0);
    setInput('');

    // Add welcome message again
    const welcomeMessage: Message = {
      id: 1,
      type: 'agent',
      content: "Hello! I'm JARVIS v3.0, your enhanced AI assistant with vision, voice, and system control. How can I help you today?",
      timestamp: new Date()
    };
    setMessages([welcomeMessage]);
    setMessageCount(1);
  };

  return (
    <div className="flex h-screen bg-gradient-to-br from-slate-900 via-blue-900 to-slate-900">
      {/* Sidebar */}
      <div className="w-80 bg-slate-800/50 backdrop-blur-xl border-r border-slate-700/50">
        <div className="p-6 border-b border-slate-700/50">
          <div className="flex items-center gap-3 mb-6">
            <div className="w-8 h-8 bg-gradient-to-r from-blue-500 to-purple-600 rounded-lg flex items-center justify-center">
              <span className="text-white font-bold">J</span>
            </div>
            <span className="text-xl font-bold bg-gradient-to-r from-blue-400 to-purple-400 bg-clip-text text-transparent">
              JARVIS
            </span>
          </div>
          <button 
            onClick={clearChat}
            className="w-full bg-gradient-to-r from-slate-700 to-slate-600 hover:from-slate-600 hover:to-slate-500 text-white rounded-xl py-3 px-4 transition-all duration-200 flex items-center gap-2"
          >
            <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
            </svg>
            New Chat
          </button>
        </div>

        <div className="p-6 flex-1">
          <div className="space-y-2">
            <div className="p-3 bg-slate-700/30 rounded-lg border border-slate-600/30">
              <div className="flex items-center gap-2 text-slate-300">
                <span className="w-2 h-2 bg-green-400 rounded-full animate-pulse"></span>
                <span className="text-sm">Current Chat</span>
              </div>
            </div>
          </div>
        </div>

        <div className="p-6 border-t border-slate-700/50">
          <div className="flex items-center gap-3 text-slate-400">
            <div className="w-8 h-8 bg-slate-700 rounded-full flex items-center justify-center">
              <span className="text-sm">U</span>
            </div>
            <span className="text-sm">User</span>
          </div>
        </div>
      </div>

      {/* Main Content */}
      <div className="flex-1 flex flex-col">
        {/* Header */}
        <div className="p-6 bg-slate-800/30 backdrop-blur-xl border-b border-slate-700/50 text-center">
          <h1 className="text-3xl font-bold bg-gradient-to-r from-blue-400 to-purple-400 bg-clip-text text-transparent mb-2">
            JARVIS AI Assistant v3.0
          </h1>
          <p className="text-slate-400">
            Next-generation AI with multi-model brain, system intelligence, and advanced capabilities
          </p>
          <div className="flex items-center justify-center gap-2 mt-3">
            <span className="w-2 h-2 bg-green-400 rounded-full animate-pulse"></span>
            <span className="text-sm text-slate-400">Multi-Model AI Brain Online - Enhanced Intelligence Active</span>
          </div>
        </div>

        {/* Chat Container */}
        <div className="flex-1 overflow-hidden">
          <div 
            ref={chatBoxRef}
            className="h-full overflow-y-auto px-6 py-4 space-y-4"
            style={{
              scrollbarWidth: 'thin',
              scrollbarColor: 'rgba(59, 130, 246, 0.5) rgba(30, 41, 59, 0.3)'
            }}
          >
            {messages.map((message) => (
              <div 
                key={message.id}
                className={`flex ${message.type === 'user' ? 'justify-end' : 'justify-start'} animate-fadeIn`}
              >
                <div 
                  className={`max-w-[80%] p-4 rounded-2xl ${
                    message.type === 'user' 
                      ? 'bg-gradient-to-r from-blue-600 to-purple-600 text-white ml-auto rounded-br-sm' 
                      : 'bg-slate-800/60 backdrop-blur-xl border border-slate-700/50 text-slate-100 rounded-bl-sm'
                  }`}
                >
                  <div className="whitespace-pre-wrap">
                    {message.content}
                  </div>
                  <div className={`text-xs mt-2 opacity-70 ${message.type === 'user' ? 'text-blue-100' : 'text-slate-400'}`}>
                    {message.timestamp.toLocaleTimeString()}
                  </div>
                </div>
              </div>
            ))}
            
            {isLoading && (
              <div className="flex justify-start">
                <div className="bg-slate-800/60 backdrop-blur-xl border border-slate-700/50 p-4 rounded-2xl rounded-bl-sm">
                  <div className="flex gap-2 items-center">
                    <div className="w-2 h-2 bg-blue-400 rounded-full animate-bounce"></div>
                    <div className="w-2 h-2 bg-blue-400 rounded-full animate-bounce" style={{animationDelay: '0.1s'}}></div>
                    <div className="w-2 h-2 bg-blue-400 rounded-full animate-bounce" style={{animationDelay: '0.2s'}}></div>
                    <span className="text-slate-400 text-sm ml-2">JARVIS is thinking...</span>
                  </div>
                </div>
              </div>
            )}
          </div>
        </div>

        {/* Input Section */}
        <div className="p-6 bg-slate-800/30 backdrop-blur-xl border-t border-slate-700/50">
          <form onSubmit={handleSubmit} className="space-y-4">
            <div className="flex gap-3">
              <div className="flex-1 relative">
                <textarea
                  value={input}
                  onChange={(e) => setInput(e.target.value)}
                  onKeyDown={handleKeyDown}
                  placeholder="Ask JARVIS v3.0 anything - advanced analysis, system intelligence, multi-source research..."
                  className="w-full bg-slate-800/60 backdrop-blur-xl border border-slate-700/50 rounded-xl px-4 py-3 text-white placeholder-slate-400 focus:outline-none focus:border-blue-500 transition-all duration-200 resize-none"
                  rows={3}
                  disabled={isLoading}
                />
              </div>
              <button
                type="submit"
                disabled={!input.trim() || isLoading}
                className="w-12 h-12 bg-gradient-to-r from-blue-600 to-purple-600 rounded-xl flex items-center justify-center text-white transition-all duration-200 hover:scale-105 disabled:opacity-50 disabled:cursor-not-allowed disabled:hover:scale-100 self-end"
              >
                {isLoading ? (
                  <svg className="animate-spin w-5 h-5" fill="none" viewBox="0 0 24 24">
                    <circle cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" className="opacity-25" />
                    <path fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" className="opacity-75" />
                  </svg>
                ) : (
                  <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 19l9 2-9-18-9 18 9-2zm0 0v-8" />
                  </svg>
                )}
              </button>
            </div>
            <div className="text-center">
              <small className="text-slate-500 text-xs">
                JARVIS v3.0 - Multi-Model AI Brain with Advanced Intelligence & System Monitoring
              </small>
            </div>
          </form>
        </div>
      </div>

      {/* Floating Voice Button */}
      <button
        onClick={() => setIsVoicePopupOpen(true)}
        className="fixed bottom-8 right-8 w-16 h-16 bg-gradient-to-r from-green-500 to-green-600 rounded-full shadow-lg hover:shadow-green-500/30 hover:scale-110 transition-all duration-300 flex items-center justify-center text-white z-10"
        title="Open JARVIS Voice Assistant (Shift+J)"
      >
        <svg className="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 11a7 7 0 01-7 7m0 0a7 7 0 01-7-7m7 7v4m0 0H8m4 0h4m-4-8a3 3 0 01-3-3V5a3 3 0 116 0v6a3 3 0 01-3 3z" />
        </svg>
      </button>

      {/* Voice Popup */}
      <VoicePopup 
        isOpen={isVoicePopupOpen} 
        onClose={() => setIsVoicePopupOpen(false)} 
      />
    </div>
  );
}
