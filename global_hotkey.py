"""
Global Hotkey System for JARVIS
Provides system-wide Shift+J functionality that works everywhere on Windows
"""

import keyboard
import requests
import json
import threading
import time
import tkinter as tk
from tkinter import messagebox, simpledialog
import subprocess
import os
import sys
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class GlobalHotkeyManager:
    """Manages global hotkeys for JARVIS system"""
    
    def __init__(self, jarvis_url="http://localhost:8000"):
        self.jarvis_url = jarvis_url
        self.hotkey_active = True
        self.is_voice_active = False
        
    def start_hotkey_listener(self):
        """Start listening for global hotkeys"""
        try:
            # Register Shift+J hotkey
            keyboard.add_hotkey('shift+j', self.trigger_jarvis_voice)
            
            # Register Shift+Ctrl+J for quick commands
            keyboard.add_hotkey('shift+ctrl+j', self.show_quick_commands)
            
            # Register Escape to stop voice if active
            keyboard.add_hotkey('escape', self.stop_voice_if_active)
            
            logger.info("🎯 Global hotkeys registered:")
            logger.info("   Shift+J: Activate JARVIS voice")
            logger.info("   Shift+Ctrl+J: Quick commands")
            logger.info("   Escape: Stop voice (if active)")
            
            # Keep the program running
            keyboard.wait()
            
        except Exception as e:
            logger.error(f"Hotkey registration failed: {e}")
            self.show_error_dialog(f"Failed to register hotkeys: {e}")
    
    def trigger_jarvis_voice(self):
        """Trigger JARVIS voice interface"""
        try:
            if self.is_voice_active:
                return  # Prevent multiple activations
                
            self.is_voice_active = True
            logger.info("🎤 JARVIS voice activated via global hotkey")
            
            # Check if JARVIS server is running
            if not self.check_jarvis_server():
                self.start_jarvis_if_needed()
                # Wait for server to start
                time.sleep(2)
            
            # Try to open dedicated voice popup window
            if not self.open_voice_popup_window():
                # Fallback: try to focus existing window and send activation signal
                logger.info("🔄 Falling back to existing window activation")
                if self.focus_jarvis_window():
                    self.send_voice_activation_signal()
                else:
                    logger.warning("❌ Could not activate JARVIS voice interface")
            
            # Reset flag after a moment
            threading.Timer(3.0, lambda: setattr(self, 'is_voice_active', False)).start()
            
        except Exception as e:
            logger.error(f"Error triggering JARVIS: {e}")
            self.is_voice_active = False

    def check_jarvis_server(self):
        """Check if JARVIS server is running"""
        try:
            response = requests.get(f"{self.jarvis_url}/health", timeout=2)
            return response.status_code == 200
        except:
            return False

    def open_voice_popup_window(self):
        """Open a dedicated voice popup window"""
        try:
            # Get the project directory
            project_dir = os.path.dirname(os.path.abspath(__file__))
            html_file = os.path.join(project_dir, "jarvis-voice-popup.html")
            
            # Method 1: Try to open the HTML file directly
            if os.path.exists(html_file):
                try:
                    # Use PowerShell to open with specific window size
                    subprocess.run([
                        "powershell", "-Command",
                        f'''
                        $file = "file:///{html_file.replace(chr(92), '/')}"
                        Start-Process -FilePath "msedge" -ArgumentList "--new-window", "--window-size=500,700", "--app=$file" -WindowStyle Normal
                        '''
                    ], shell=True, capture_output=True, timeout=5)
                    
                    logger.info("🪟 Voice popup opened via HTML file (Edge)")
                    return True
                    
                except Exception as e:
                    logger.warning(f"HTML file method failed: {e}")
            
            # Method 2: Try Next.js page
            voice_url = f"{self.jarvis_url.replace('8000', '3000')}/voice-popup"
            
            try:
                subprocess.run([
                    "powershell", "-Command",
                    f"""
                    Start-Process -FilePath "msedge" -ArgumentList "--new-window", "--window-size=500,700", "--app={voice_url}" -WindowStyle Normal
                    """
                ], shell=True, capture_output=True, timeout=5)
                
                logger.info("🪟 Voice popup opened via Next.js page (Edge)")
                return True
                
            except Exception as e:
                logger.warning(f"Next.js page method failed: {e}")
            
            # Method 3: Fallback to webbrowser
            try:
                import webbrowser
                if os.path.exists(html_file):
                    webbrowser.open(f"file:///{html_file}")
                else:
                    webbrowser.open_new(voice_url)
                logger.info("🪟 Voice popup opened via webbrowser")
                return True
                
            except Exception as e:
                logger.warning(f"Webbrowser method failed: {e}")
            
            return False
            
        except Exception as e:
            logger.error(f"Failed to open voice popup: {e}")
            return False
    
    def focus_jarvis_window(self):
        """Focus on JARVIS browser window if it exists"""
        try:
            # Try to find and focus browser window with JARVIS
            try:
                import pygetwindow as gw
                
                # Look for browser windows
                windows = gw.getWindowsWithTitle("JARVIS")
                if not windows:
                    # Try broader search for browser windows
                    browser_titles = ["Chrome", "Firefox", "Edge", "Brave", "Opera"]
                    for title in browser_titles:
                        browser_windows = gw.getWindowsWithTitle(title)
                        if browser_windows:
                            browser_windows[0].activate()
                            return True
                else:
                    windows[0].activate()
                    return True
                    
            except ImportError:
                logger.warning("pygetwindow not available, using alternative method")
                # Alternative method without pygetwindow
                import subprocess
                subprocess.run([
                    "powershell", "-Command",
                    """
                    Add-Type -AssemblyName Microsoft.VisualBasic
                    [Microsoft.VisualBasic.Interaction]::AppActivate('Chrome')
                    """
                ], shell=True, capture_output=True)
                return True
                
            return False
            
        except Exception as e:
            logger.error(f"Error focusing window: {e}")
            return False
    
    def send_voice_activation_signal(self):
        """Send signal to JARVIS to activate voice popup"""
        try:
            # Send request to activate voice interface
            response = requests.post(
                f"{self.jarvis_url}/api/activate-voice",
                json={"source": "global_hotkey"},
                timeout=2
            )
            
            if response.status_code == 200:
                logger.info("✅ Voice activation signal sent")
            else:
                logger.warning(f"Voice activation failed: {response.status_code}")
                
        except requests.exceptions.RequestException as e:
            logger.warning(f"Could not reach JARVIS server: {e}")
            # If server isn't running, try to start it
            self.start_jarvis_if_needed()
    
    def start_jarvis_if_needed(self):
        """Start JARVIS if it's not running"""
        try:
            # Check if JARVIS server is running
            try:
                requests.get(f"{self.jarvis_url}/health", timeout=1)
                logger.info("JARVIS server is already running")
                return
            except:
                pass
            
            # Start JARVIS server
            logger.info("🚀 Starting JARVIS server...")
            
            # Get the project directory
            project_dir = os.path.dirname(os.path.abspath(__file__))
            
            # Start the FastAPI server
            subprocess.Popen([
                sys.executable, "agent.py"
            ], cwd=project_dir, creationflags=subprocess.CREATE_NEW_CONSOLE)
            
            # Wait a moment for server to start
            time.sleep(3)
            
            # Open browser to JARVIS interface
            import webbrowser
            webbrowser.open("http://localhost:3000")
            
            logger.info("✅ JARVIS started successfully")
            
        except Exception as e:
            logger.error(f"Failed to start JARVIS: {e}")
            self.show_error_dialog(f"Failed to start JARVIS: {e}")
    
    def show_quick_commands(self):
        """Show quick command dialog"""
        try:
            # Create a simple input dialog
            root = tk.Tk()
            root.withdraw()  # Hide main window
            root.attributes('-topmost', True)  # Always on top
            
            command = simpledialog.askstring(
                "JARVIS Quick Command",
                "Enter your command for JARVIS:",
                parent=root
            )
            
            if command:
                self.send_quick_command(command)
            
            root.destroy()
            
        except Exception as e:
            logger.error(f"Quick command dialog error: {e}")
    
    def send_quick_command(self, command: str):
        """Send a quick command to JARVIS"""
        try:
            response = requests.post(
                f"{self.jarvis_url}/api/quick-command",
                json={"command": command},
                timeout=5
            )
            
            if response.status_code == 200:
                result = response.json()
                logger.info(f"✅ Command executed: {result.get('response', '')}")
                
                # Show result in a notification
                self.show_notification("JARVIS Response", result.get('response', 'Command completed'))
                
            else:
                logger.error(f"Command failed: {response.status_code}")
                
        except Exception as e:
            logger.error(f"Quick command error: {e}")
    
    def stop_voice_if_active(self):
        """Stop voice interface if it's currently active"""
        try:
            if self.is_voice_active:
                requests.post(f"{self.jarvis_url}/api/stop-voice", timeout=1)
                self.is_voice_active = False
                logger.info("🛑 Voice interface stopped")
                
        except Exception as e:
            logger.error(f"Error stopping voice: {e}")
    
    def show_notification(self, title: str, message: str):
        """Show a system notification"""
        try:
            # Use Windows toast notification
            subprocess.run([
                "powershell", "-Command",
                f"""
                Add-Type -AssemblyName System.Windows.Forms
                $notify = New-Object System.Windows.Forms.NotifyIcon
                $notify.Icon = [System.Drawing.SystemIcons]::Information
                $notify.Visible = $true
                $notify.ShowBalloonTip(3000, '{title}', '{message}', 'Info')
                Start-Sleep -Seconds 3
                $notify.Dispose()
                """
            ], shell=True, capture_output=True)
            
        except Exception as e:
            logger.error(f"Notification error: {e}")
    
    def show_error_dialog(self, message: str):
        """Show error dialog"""
        try:
            root = tk.Tk()
            root.withdraw()
            messagebox.showerror("JARVIS Global Hotkey Error", message)
            root.destroy()
            
        except Exception as e:
            logger.error(f"Error dialog failed: {e}")

class HotkeySystemTray:
    """System tray icon for hotkey manager"""
    
    def __init__(self, hotkey_manager):
        self.hotkey_manager = hotkey_manager
        
    def create_tray_icon(self):
        """Create system tray icon"""
        try:
            import pystray
            from PIL import Image, ImageDraw
            
            # Create a simple icon
            def create_icon():
                image = Image.new('RGB', (64, 64), color='blue')
                draw = ImageDraw.Draw(image)
                draw.text((10, 10), "J", fill='white')
                return image
            
            icon = pystray.Icon(
                "JARVIS",
                create_icon(),
                menu=pystray.Menu(
                    pystray.MenuItem("JARVIS Global Hotkeys", None, enabled=False),
                    pystray.MenuItem("Shift+J: Voice", lambda: None, enabled=False),
                    pystray.MenuItem("Shift+Ctrl+J: Quick Command", lambda: None, enabled=False),
                    pystray.Menu.SEPARATOR,
                    pystray.MenuItem("Exit", self.quit_application)
                )
            )
            
            return icon
            
        except ImportError:
            logger.warning("pystray not available, running without system tray")
            return None
        except Exception as e:
            logger.error(f"Tray icon creation failed: {e}")
            return None
    
    def quit_application(self, icon=None, item=None):
        """Quit the application"""
        if icon:
            icon.stop()
        os._exit(0)

def main():
    """Main function to start global hotkey system"""
    try:
        logger.info("🚀 Starting JARVIS Global Hotkey System...")
        
        # Initialize hotkey manager
        hotkey_manager = GlobalHotkeyManager()
        
        # Create system tray
        tray_manager = HotkeySystemTray(hotkey_manager)
        tray_icon = tray_manager.create_tray_icon()
        
        if tray_icon:
            # Run tray icon in separate thread
            tray_thread = threading.Thread(target=tray_icon.run, daemon=True)
            tray_thread.start()
            logger.info("📍 System tray icon created")
        
        # Start hotkey listener (this blocks)
        logger.info("🎯 Global hotkeys active. Press Shift+J to activate JARVIS!")
        hotkey_manager.start_hotkey_listener()
        
    except KeyboardInterrupt:
        logger.info("🛑 Shutting down global hotkey system...")
    except Exception as e:
        logger.error(f"💥 Critical error: {e}")
        input("Press Enter to exit...")

if __name__ == "__main__":
    main()
