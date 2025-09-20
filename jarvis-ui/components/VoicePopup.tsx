'use client';

import React, { useState, useEffect, useRef } from 'react';

interface Message {
  id: number;
  type: 'user' | 'agent';
  content: string;
  timestamp: Date;
}

interface VoicePopupProps {
  isOpen: boolean;
  onClose: () => void;
}

export default function VoicePopup({ isOpen, onClose }: VoicePopupProps) {
  const [messages, setMessages] = useState<Message[]>([
    {
      id: 1,
      type: 'agent',
      content: 'Hello! I\'m JARVIS v3.0. Start speaking or type your command.',
      timestamp: new Date()
    }
  ]);
  const [isListening, setIsListening] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const [voiceStatus, setVoiceStatus] = useState('Press the microphone button or Spacebar to start speaking');
  const [textInput, setTextInput] = useState('');
  const [messageId, setMessageId] = useState(2);
  const [speechSynthesis, setSpeechSynthesis] = useState<SpeechSynthesis | null>(null);

  const recognitionRef = useRef<any>(null);
  const chatMessagesRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (isOpen) {
      initSpeechRecognition();
      initTextToSpeech();
      // Auto-start voice after a small delay
      setTimeout(() => {
        startListening();
      }, 1000);
    }

    // Cleanup on unmount
    return () => {
      if (recognitionRef.current) {
        recognitionRef.current.stop();
      }
      // Stop any ongoing speech
      if (speechSynthesis) {
        speechSynthesis.cancel();
      }
    };
  }, [isOpen]);

  useEffect(() => {
    if (chatMessagesRef.current) {
      chatMessagesRef.current.scrollTop = chatMessagesRef.current.scrollHeight;
    }
  }, [messages]);

  const initSpeechRecognition = () => {
    if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
      const SpeechRecognition = (window as any).SpeechRecognition || (window as any).webkitSpeechRecognition;
      recognitionRef.current = new SpeechRecognition();
      
      recognitionRef.current.continuous = false;
      recognitionRef.current.interimResults = false;
      recognitionRef.current.lang = 'en-US';
      recognitionRef.current.maxAlternatives = 1;
      
      recognitionRef.current.onstart = () => {
        setIsListening(true);
        setVoiceStatus('Listening... Speak now!');
      };
      
      recognitionRef.current.onresult = (event: any) => {
        const transcript = event.results[0][0].transcript;
        setVoiceStatus(`You said: "${transcript}"`);
        sendMessage(transcript);
      };
      
      recognitionRef.current.onerror = (event: any) => {
        console.error('Speech recognition error:', event.error);
        let errorMessage = 'Voice recognition error. ';
        
        switch(event.error) {
          case 'no-speech':
            errorMessage += 'No speech detected. Try again.';
            break;
          case 'audio-capture':
            errorMessage += 'Microphone not found.';
            break;
          case 'not-allowed':
            errorMessage += 'Microphone permission denied.';
            break;
          default:
            errorMessage += 'Try again.';
        }
        
        setVoiceStatus(errorMessage);
      };
      
      recognitionRef.current.onend = () => {
        setIsListening(false);
        setVoiceStatus('Click microphone or press Spacebar to speak');
      };
    } else {
      setVoiceStatus('Voice recognition not supported in this browser');
    }
  };

  const initTextToSpeech = () => {
    if ('speechSynthesis' in window) {
      setSpeechSynthesis(window.speechSynthesis);
    } else {
      console.warn('Text-to-Speech not supported in this browser');
    }
  };

  const speakText = (text: string) => {
    if (!speechSynthesis) return;
    
    // Cancel any ongoing speech
    speechSynthesis.cancel();
    
    const utterance = new SpeechSynthesisUtterance(text);
    
    // Configure voice settings for JARVIS-like experience
    utterance.rate = 0.9; // Slightly slower for clarity
    utterance.pitch = 0.8; // Slightly lower pitch
    utterance.volume = 0.8; // Comfortable volume
    
    // Try to use a male voice if available
    const voices = speechSynthesis.getVoices();
    const preferredVoice = voices.find(voice => 
      voice.name.toLowerCase().includes('male') || 
      voice.name.toLowerCase().includes('david') ||
      voice.name.toLowerCase().includes('alex')
    );
    
    if (preferredVoice) {
      utterance.voice = preferredVoice;
    }
    
    utterance.onstart = () => {
      console.log('🔊 JARVIS speaking...');
    };
    
    utterance.onend = () => {
      console.log('🔇 JARVIS finished speaking');
    };
    
    utterance.onerror = (event) => {
      console.error('Speech synthesis error:', event.error);
    };
    
    speechSynthesis.speak(utterance);
  };

  const startListening = () => {
    if (recognitionRef.current && !isListening && !isLoading) {
      try {
        recognitionRef.current.start();
      } catch (error) {
        console.error('Speech recognition error:', error);
        setVoiceStatus('Voice recognition error. Try again.');
      }
    }
  };

  const stopListening = () => {
    if (recognitionRef.current && isListening) {
      recognitionRef.current.stop();
    }
  };

  const toggleVoiceRecognition = () => {
    if (isListening) {
      stopListening();
    } else {
      startListening();
    }
  };

  const sendMessage = async (text: string) => {
    if (isLoading) return;

    setIsLoading(true);
    
    // Generate unique IDs using timestamp + counter for absolute uniqueness
    const now = Date.now();
    const userMessageId = now;
    const loadingMessageId = now + 1;
    const responseMessageId = now + 2;

    // Add user message
    const userMessage: Message = {
      id: userMessageId,
      type: 'user',
      content: text,
      timestamp: new Date()
    };
    setMessages(prev => [...prev, userMessage]);

    // Show loading
    const loadingMessage: Message = {
      id: loadingMessageId,
      type: 'agent',
      content: '...',
      timestamp: new Date()
    };
    setMessages(prev => [...prev, loadingMessage]);

    // Update message ID counter for next time
    setMessageId(now + 10);

    try {
      const response = await fetch('http://localhost:8000/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ 
          message: text,
          use_voice: true // Always use voice in voice popup
        })
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const data = await response.json();
      const responseText = data.response || 'Sorry, I couldn\'t process that request.';

      // Remove loading message and add response
      setMessages(prev => {
        const newMessages = prev.slice(0, -1); // Remove loading message
        return [...newMessages, {
          id: responseMessageId,
          type: 'agent',
          content: responseText,
          timestamp: new Date()
        }];
      });

      // Speak the response
      speakText(responseText);

    } catch (error) {
      console.error('Error:', error);
      const errorMessage = 'Sorry, I encountered an error. Please try again.';
      
      setMessages(prev => {
        const newMessages = prev.slice(0, -1); // Remove loading message
        return [...newMessages, {
          id: responseMessageId,
          type: 'agent',
          content: errorMessage,
          timestamp: new Date()
        }];
      });

      // Speak the error message
      speakText(errorMessage);
    } finally {
      setIsLoading(false);
    }
  };

  const sendTextMessage = () => {
    const text = textInput.trim();
    if (text && !isLoading) {
      sendMessage(text);
      setTextInput('');
    }
  };

  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter') {
      sendTextMessage();
    } else if (e.code === 'Space' && e.target !== document.querySelector('input')) {
      e.preventDefault();
      toggleVoiceRecognition();
    } else if (e.key === 'Escape') {
      onClose();
    }
  };

  const formatMessage = (content: string) => {
    return content
      .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
      .replace(/\*(.*?)\*/g, '<em>$1</em>')
      .replace(/`(.*?)`/g, '<code style="background: rgba(59, 130, 246, 0.2); padding: 2px 4px; border-radius: 4px;">$1</code>')
      .replace(/\n/g, '<br>');
  };

  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50" onClick={onClose}>
      <div 
        className="bg-gradient-to-br from-slate-900 via-blue-900 to-slate-900 rounded-lg shadow-2xl w-96 h-[600px] flex flex-col overflow-hidden"
        onClick={(e) => e.stopPropagation()}
        onKeyDown={handleKeyDown}
        tabIndex={0}
      >
        {/* Header */}
        <div className="bg-slate-800/50 backdrop-blur-xl border-b border-slate-700/50 p-4 flex items-center gap-3">
          <div className="w-8 h-8 bg-gradient-to-r from-blue-500 to-purple-600 rounded-lg flex items-center justify-center font-bold text-white">
            J
          </div>
          <div className="flex-1">
            <h3 className="text-lg font-semibold bg-gradient-to-r from-blue-400 to-purple-400 bg-clip-text text-transparent">
              JARVIS Voice Assistant
            </h3>
          </div>
          <div className="w-2 h-2 bg-green-400 rounded-full animate-pulse"></div>
          <button 
            onClick={onClose}
            className="text-slate-400 hover:text-white transition-colors"
          >
            <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
            </svg>
          </button>
        </div>

        {/* Chat Messages */}
        <div 
          ref={chatMessagesRef}
          className="flex-1 overflow-y-auto p-4 space-y-3"
          style={{
            scrollbarWidth: 'thin',
            scrollbarColor: 'rgba(59, 130, 246, 0.5) rgba(30, 41, 59, 0.3)'
          }}
        >
          {messages.map((message) => (
            <div
              key={`${message.id}-${message.timestamp.getTime()}`}
              className={`flex ${message.type === 'user' ? 'justify-end' : 'justify-start'}`}
            >
              <div
                className={`max-w-[85%] p-3 rounded-lg ${
                  message.type === 'user'
                    ? 'bg-gradient-to-r from-blue-600 to-purple-600 text-white rounded-br-sm'
                    : 'bg-slate-800/60 border border-slate-700/50 text-slate-100 rounded-bl-sm'
                }`}
                dangerouslySetInnerHTML={{ 
                  __html: message.content === '...' 
                    ? '<div class="flex gap-1"><div class="w-2 h-2 bg-blue-400 rounded-full animate-bounce"></div><div class="w-2 h-2 bg-blue-400 rounded-full animate-bounce" style="animation-delay: 0.1s"></div><div class="w-2 h-2 bg-blue-400 rounded-full animate-bounce" style="animation-delay: 0.2s"></div></div>'
                    : formatMessage(message.content)
                }}
              />
            </div>
          ))}
        </div>

        {/* Voice Controls */}
        <div className="p-4 border-t border-slate-700/50">
          <div className="flex items-center gap-3 mb-3">
            <button
              onClick={toggleVoiceRecognition}
              disabled={isLoading}
              className={`w-12 h-12 rounded-full flex items-center justify-center text-xl transition-all duration-300 ${
                isListening 
                  ? 'bg-gradient-to-r from-red-500 to-red-600 animate-pulse shadow-lg shadow-red-500/30' 
                  : 'bg-gradient-to-r from-green-500 to-green-600 hover:shadow-lg hover:shadow-green-500/30'
              } ${isLoading ? 'opacity-50 cursor-not-allowed' : 'hover:scale-105'}`}
              title="Click to speak"
            >
              <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                {isListening ? (
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
                ) : (
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 11a7 7 0 01-7 7m0 0a7 7 0 01-7-7m7 7v4m0 0H8m4 0h4m-4-8a3 3 0 01-3-3V5a3 3 0 116 0v6a3 3 0 01-3 3z" />
                )}
              </svg>
            </button>
            <div className="flex-1 text-sm text-slate-400">
              {voiceStatus}
            </div>
          </div>

          {/* Text Input */}
          <div className="flex gap-2">
            <input
              type="text"
              value={textInput}
              onChange={(e) => setTextInput(e.target.value)}
              onKeyPress={(e) => e.key === 'Enter' && sendTextMessage()}
              placeholder="Or type your message here..."
              disabled={isLoading}
              className="flex-1 bg-slate-800/60 border border-slate-700/50 rounded-lg px-3 py-2 text-sm text-white placeholder-slate-400 focus:outline-none focus:border-blue-500 transition-colors"
            />
            <button
              onClick={sendTextMessage}
              disabled={!textInput.trim() || isLoading}
              className="w-10 h-10 bg-gradient-to-r from-blue-600 to-purple-600 rounded-lg flex items-center justify-center text-white transition-all duration-200 hover:scale-105 disabled:opacity-50 disabled:cursor-not-allowed disabled:hover:scale-100"
            >
              <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 19l9 2-9-18-9 18 9-2zm0 0v-8" />
              </svg>
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
