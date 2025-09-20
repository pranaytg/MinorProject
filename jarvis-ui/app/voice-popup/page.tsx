'use client';

import React, { useState, useEffect } from 'react';
import VoicePopup from '../components/VoicePopup';

export default function VoicePopupPage() {
  const [isOpen, setIsOpen] = useState(true);

  // Auto-close window when popup is closed
  const handleClose = () => {
    setIsOpen(false);
    // Close the window after a brief delay
    setTimeout(() => {
      window.close();
    }, 500);
  };

  // Set page title
  useEffect(() => {
    document.title = "JARVIS Voice Interface";
    
    // Auto-close after 2 minutes of inactivity
    const timeout = setTimeout(() => {
      window.close();
    }, 120000); // 2 minutes

    return () => clearTimeout(timeout);
  }, []);

  return (
    <div className="min-h-screen bg-black flex items-center justify-center">
      <div className="w-full h-screen">
        <VoicePopup isOpen={isOpen} onClose={handleClose} />
      </div>
    </div>
  );
}