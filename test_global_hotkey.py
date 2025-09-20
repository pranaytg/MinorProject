#!/usr/bin/env python3
"""
Quick test script for global hotkey functionality
"""

import time
import requests
import threading

def test_voice_activation():
    """Test the voice activation endpoint"""
    try:
        response = requests.post(
            "http://localhost:8000/api/activate-voice",
            json={"source": "test_script"},
            timeout=5
        )
        print(f"✅ Voice activation test: {response.status_code} - {response.json()}")
    except Exception as e:
        print(f"❌ Voice activation test failed: {e}")

def test_voice_status():
    """Test the voice status endpoint"""
    try:
        response = requests.get("http://localhost:8000/api/voice-status", timeout=5)
        print(f"✅ Voice status test: {response.status_code} - {response.json()}")
    except Exception as e:
        print(f"❌ Voice status test failed: {e}")

def test_health():
    """Test if JARVIS backend is running"""
    try:
        response = requests.get("http://localhost:8000/health", timeout=5)
        print(f"✅ Health check: {response.status_code}")
    except Exception as e:
        print(f"❌ Backend not running: {e}")

if __name__ == "__main__":
    print("🧪 Testing JARVIS Global Hotkey System...")
    print("-" * 50)
    
    # Test backend health
    test_health()
    time.sleep(1)
    
    # Test voice activation
    test_voice_activation()
    time.sleep(1)
    
    # Test voice status
    test_voice_status()
    
    print("-" * 50)
    print("✅ Test complete! Check results above.")