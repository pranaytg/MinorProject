# agent.py - Enhanced JARVIS Central Brain v3.0

import os
import subprocess
import psutil
import requests
import asyncio
import aiohttp
import platform
import socket
import threading
import time
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional, Union
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, UploadFile, File, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import logging

# Enhanced LangChain imports
from langchain_openai import ChatOpenAI
from langchain.agents import AgentExecutor, create_openai_functions_agent
from langchain_community.tools import DuckDuckGoSearchRun
from langchain.tools import Tool, BaseTool
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.memory import ConversationBufferWindowMemory, ConversationSummaryBufferMemory
from langchain_community.utilities import WikipediaAPIWrapper
from langchain.schema import HumanMessage, AIMessage, SystemMessage
from langchain.callbacks.base import BaseCallbackHandler
import yfinance as yf
import wikipedia
from ddgs import DDGS

# Enhanced Vision and Voice imports
import cv2
import base64
import io
import pyautogui
import win32gui
import win32con
import win32api
import pygetwindow as gw
from PIL import Image, ImageGrab
import numpy as np
import pyttsx3

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# --- 1. Load Environment Variables ---
load_dotenv()

# Check if API key exists
openai_api_key = os.getenv("OPENAI_API_KEY")
if not openai_api_key:
    print("Warning: OPENAI_API_KEY not found in environment variables")
    print("Please check your .env file")
    raise ValueError("OPENAI_API_KEY not found in environment variables")

# --- 2. Enhanced AI Brain Configuration ---

# Optimized single-model AI Brain for cost efficiency
class AIBrain:
    def __init__(self):
        # Single optimized model with dynamic temperature adjustment
        self.primary_llm = ChatOpenAI(
            model="gpt-4o-mini", 
            temperature=0.1,
            model_kwargs={"max_tokens": 3000, "top_p": 0.9}
        )
        
        # Context understanding
        self.context = {}
        self.conversation_history = []
        self.user_preferences = {}
        self.system_state = {}
        
    def get_optimized_model(self, task_complexity: str = "medium"):
        """Get model with optimized temperature for different task types"""
        if task_complexity == "creative":
            self.primary_llm.temperature = 0.7
        elif task_complexity == "precise":
            self.primary_llm.temperature = 0.05
        else:
            self.primary_llm.temperature = 0.1
        return self.primary_llm

# Initialize AI Brain
ai_brain = AIBrain()

# Advanced Memory System
memory = ConversationSummaryBufferMemory(
    llm=ai_brain.primary_llm,
    memory_key="chat_history",
    return_messages=True,
    max_token_limit=2000,
    moving_summary_buffer="The human is having a conversation with JARVIS, an advanced AI assistant."
)

# === ADVANCED COMPUTER CONTROL SYSTEM ===

class AdvancedComputerControl:
    """Advanced computer control with screenshots, app management, window control, and automation"""
    
    def __init__(self):
        # Configure PyAutoGUI safety
        pyautogui.FAILSAFE = True
        pyautogui.PAUSE = 0.1
        
        # Common applications mapping
        self.app_commands = {
            'notepad': 'notepad.exe',
            'calculator': 'calc.exe',
            'chrome': 'chrome.exe',
            'edge': 'msedge.exe',
            'firefox': 'firefox.exe',
            'explorer': 'explorer.exe',
            'cmd': 'cmd.exe',
            'powershell': 'powershell.exe',
            'task manager': 'taskmgr.exe',
            'control panel': 'control.exe',
            'paint': 'mspaint.exe',
            'word': 'winword.exe',
            'excel': 'excel.exe',
            'powerpoint': 'powerpnt.exe',
            'outlook': 'outlook.exe',
            'discord': 'discord.exe',
            'spotify': 'spotify.exe',
            'steam': 'steam.exe',
            'code': 'code.exe',
            'vscode': 'code.exe'
        }
    
    def take_screenshot(self, save_path: str = None) -> str:
        """Take a screenshot of the entire screen"""
        try:
            screenshot = pyautogui.screenshot()
            
            if save_path:
                screenshot.save(save_path)
                return f"📸 Screenshot saved to: {save_path}"
            else:
                # Save with timestamp
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"jarvis_screenshot_{timestamp}.png"
                screenshot.save(filename)
                return f"📸 Screenshot saved as: {filename}"
                
        except Exception as e:
            return f"❌ Screenshot failed: {str(e)}"
    
    def open_application(self, app_name: str) -> str:
        """Open an application by name"""
        try:
            app_lower = app_name.lower().strip()
            
            # Check if it's a mapped application
            if app_lower in self.app_commands:
                command = self.app_commands[app_lower]
                subprocess.Popen(command, shell=True)
                return f"✅ Opening {app_name}..."
            
            # Try direct command
            try:
                subprocess.Popen(app_name, shell=True)
                return f"✅ Opening {app_name}..."
            except:
                pass
            
            # Try with .exe extension
            try:
                subprocess.Popen(f"{app_name}.exe", shell=True)
                return f"✅ Opening {app_name}.exe..."
            except:
                pass
            
            # Use Windows start command as fallback
            try:
                subprocess.Popen(f"start {app_name}", shell=True)
                return f"✅ Attempting to open {app_name}..."
            except:
                pass
            
            return f"❌ Could not find application: {app_name}\n\nAvailable apps: {', '.join(self.app_commands.keys())}"
            
        except Exception as e:
            return f"❌ Error opening {app_name}: {str(e)}"
    
    def get_window_list(self) -> str:
        """Get list of all open windows"""
        try:
            windows = gw.getAllWindows()
            
            if not windows:
                return "No open windows found."
            
            result = "🪟 **Open Windows:**\n\n"
            for i, window in enumerate(windows, 1):
                if window.title.strip():  # Only show windows with titles
                    result += f"{i}. **{window.title}**\n"
                    result += f"   Position: ({window.left}, {window.top})\n"
                    result += f"   Size: {window.width}x{window.height}\n"
                    result += f"   Visible: {'Yes' if window.visible else 'No'}\n\n"
            
            return result
            
        except Exception as e:
            return f"❌ Error getting windows: {str(e)}"
    
    def control_window(self, window_title: str, action: str) -> str:
        """Control a specific window (minimize, maximize, close, focus)"""
        try:
            windows = gw.getWindowsWithTitle(window_title)
            
            if not windows:
                return f"❌ No window found with title containing: {window_title}"
            
            window = windows[0]  # Use first match
            action_lower = action.lower()
            
            if action_lower in ['minimize', 'min']:
                window.minimize()
                return f"✅ Minimized window: {window.title}"
            
            elif action_lower in ['maximize', 'max']:
                window.maximize()
                return f"✅ Maximized window: {window.title}"
            
            elif action_lower in ['restore', 'normal']:
                window.restore()
                return f"✅ Restored window: {window.title}"
            
            elif action_lower in ['close']:
                window.close()
                return f"✅ Closed window: {window.title}"
            
            elif action_lower in ['focus', 'activate']:
                window.activate()
                return f"✅ Focused window: {window.title}"
            
            else:
                return f"❌ Unknown action: {action}\nAvailable actions: minimize, maximize, restore, close, focus"
                
        except Exception as e:
            return f"❌ Error controlling window: {str(e)}"
    
    def mouse_control(self, action: str, x: int = None, y: int = None) -> str:
        """Control mouse actions"""
        try:
            action_lower = action.lower()
            
            if action_lower == 'position':
                pos = pyautogui.position()
                return f"🖱️ Mouse position: ({pos.x}, {pos.y})"
            
            elif action_lower == 'click':
                if x is not None and y is not None:
                    pyautogui.click(x, y)
                    return f"🖱️ Clicked at position ({x}, {y})"
                else:
                    pyautogui.click()
                    return "🖱️ Clicked at current position"
            
            elif action_lower == 'double_click':
                if x is not None and y is not None:
                    pyautogui.doubleClick(x, y)
                    return f"🖱️ Double-clicked at position ({x}, {y})"
                else:
                    pyautogui.doubleClick()
                    return "🖱️ Double-clicked at current position"
            
            elif action_lower == 'right_click':
                if x is not None and y is not None:
                    pyautogui.rightClick(x, y)
                    return f"🖱️ Right-clicked at position ({x}, {y})"
                else:
                    pyautogui.rightClick()
                    return "🖱️ Right-clicked at current position"
            
            elif action_lower == 'move':
                if x is not None and y is not None:
                    pyautogui.moveTo(x, y)
                    return f"🖱️ Moved mouse to ({x}, {y})"
                else:
                    return "❌ Move requires x and y coordinates"
            
            else:
                return f"❌ Unknown mouse action: {action}\nAvailable: position, click, double_click, right_click, move"
                
        except Exception as e:
            return f"❌ Mouse control error: {str(e)}"
    
    def keyboard_control(self, action: str, text: str = None) -> str:
        """Control keyboard actions"""
        try:
            action_lower = action.lower()
            
            if action_lower == 'type' and text:
                pyautogui.typewrite(text)
                return f"⌨️ Typed: {text}"
            
            elif action_lower == 'press' and text:
                # Handle special keys
                special_keys = {
                    'enter': 'enter',
                    'escape': 'esc',
                    'space': 'space',
                    'tab': 'tab',
                    'backspace': 'backspace',
                    'delete': 'delete',
                    'home': 'home',
                    'end': 'end',
                    'pageup': 'pageup',
                    'pagedown': 'pagedown',
                    'up': 'up',
                    'down': 'down',
                    'left': 'left',
                    'right': 'right',
                    'ctrl': 'ctrl',
                    'alt': 'alt',
                    'shift': 'shift',
                    'win': 'win'
                }
                
                key = special_keys.get(text.lower(), text)
                pyautogui.press(key)
                return f"⌨️ Pressed key: {text}"
            
            elif action_lower == 'hotkey' and text:
                # Handle key combinations like "ctrl+c", "alt+tab"
                keys = [k.strip() for k in text.split('+')]
                pyautogui.hotkey(*keys)
                return f"⌨️ Pressed hotkey: {text}"
            
            else:
                return f"❌ Unknown keyboard action: {action}\nAvailable: type, press, hotkey"
                
        except Exception as e:
            return f"❌ Keyboard control error: {str(e)}"
    
    def system_control(self, action: str) -> str:
        """Control system functions"""
        try:
            action_lower = action.lower()
            
            if action_lower in ['lock', 'lock screen']:
                subprocess.run(['rundll32.exe', 'user32.dll,LockWorkStation'])
                return "🔒 Screen locked"
            
            elif action_lower in ['sleep', 'standby']:
                subprocess.run(['rundll32.exe', 'powrprof.dll,SetSuspendState', '0,1,0'])
                return "😴 System going to sleep"
            
            elif action_lower in ['shutdown']:
                subprocess.run(['shutdown', '/s', '/t', '60'])
                return "🔴 System will shutdown in 60 seconds"
            
            elif action_lower in ['restart', 'reboot']:
                subprocess.run(['shutdown', '/r', '/t', '60'])
                return "🔄 System will restart in 60 seconds"
            
            elif action_lower in ['cancel shutdown', 'abort shutdown']:
                subprocess.run(['shutdown', '/a'])
                return "✅ Shutdown/restart cancelled"
            
            elif action_lower in ['volume up']:
                pyautogui.press('volumeup')
                return "🔊 Volume increased"
            
            elif action_lower in ['volume down']:
                pyautogui.press('volumedown')
                return "🔉 Volume decreased"
            
            elif action_lower in ['mute', 'volume mute']:
                pyautogui.press('volumemute')
                return "🔇 Volume muted/unmuted"
            
            else:
                return f"""❌ Unknown system action: {action}

**Available System Actions:**
• lock, sleep, shutdown, restart
• cancel shutdown
• volume up, volume down, mute
"""
                
        except Exception as e:
            return f"❌ System control error: {str(e)}"

# Initialize computer control
computer_control = AdvancedComputerControl()

# System Intelligence & Monitoring
class SystemIntelligence:
    @staticmethod
    def get_comprehensive_system_info():
        """Get detailed system information with performance analysis"""
        try:
            # Basic system info
            cpu_count = psutil.cpu_count(logical=False)
            cpu_count_logical = psutil.cpu_count(logical=True)
            cpu_freq = psutil.cpu_freq()
            cpu_percent = psutil.cpu_percent(interval=1, percpu=True)
            
            # Memory info
            memory = psutil.virtual_memory()
            swap = psutil.swap_memory()
            
            # Disk info
            disk_partitions = psutil.disk_partitions()
            disk_usage = []
            for partition in disk_partitions:
                try:
                    usage = psutil.disk_usage(partition.mountpoint)
                    disk_usage.append({
                        'device': partition.device,
                        'mountpoint': partition.mountpoint,
                        'fstype': partition.fstype,
                        'total': usage.total // (1024**3),  # GB
                        'used': usage.used // (1024**3),   # GB
                        'free': usage.free // (1024**3),   # GB
                        'percent': (usage.used / usage.total) * 100
                    })
                except:
                    continue
            
            # Network info
            network_stats = psutil.net_io_counters()
            
            # System uptime
            boot_time = psutil.boot_time()
            uptime = datetime.now() - datetime.fromtimestamp(boot_time)
            
            # Top processes by CPU
            top_processes = []
            for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
                try:
                    proc_info = proc.info
                    if proc_info['cpu_percent'] > 0:
                        top_processes.append(proc_info)
                except:
                    continue
            
            top_processes = sorted(top_processes, key=lambda x: x['cpu_percent'], reverse=True)[:5]
            
            return {
                'platform': platform.system(),
                'platform_version': platform.version(),
                'architecture': platform.architecture()[0],
                'processor': platform.processor(),
                'hostname': socket.gethostname(),
                'cpu': {
                    'physical_cores': cpu_count,
                    'logical_cores': cpu_count_logical,
                    'max_frequency': cpu_freq.max if cpu_freq else 'N/A',
                    'current_frequency': cpu_freq.current if cpu_freq else 'N/A',
                    'usage_per_core': cpu_percent,
                    'average_usage': sum(cpu_percent) / len(cpu_percent)
                },
                'memory': {
                    'total': memory.total // (1024**3),
                    'available': memory.available // (1024**3),
                    'used': memory.used // (1024**3),
                    'percentage': memory.percent
                },
                'swap': {
                    'total': swap.total // (1024**3),
                    'used': swap.used // (1024**3),
                    'percentage': swap.percent
                },
                'disk': disk_usage,
                'network': {
                    'bytes_sent': network_stats.bytes_sent // (1024**2),  # MB
                    'bytes_received': network_stats.bytes_recv // (1024**2),  # MB
                },
                'uptime': str(uptime).split('.')[0],  # Remove microseconds
                'top_processes': top_processes
            }
        except Exception as e:
            return f"Error getting system info: {str(e)}"

# Advanced Web Intelligence
async def advanced_web_search(query: str) -> str:
    """Advanced web search with multiple sources and analysis"""
    try:
        results = []
        
        # Search with DDGS
        with DDGS() as ddgs:
            search_results = list(ddgs.text(query, max_results=8))
            
        # News search
        news_results = []
        with DDGS() as ddgs:
            try:
                news_results = list(ddgs.news(query, max_results=3))
            except:
                pass
        
        # Analyze and format results
        formatted_results = []
        
        if search_results:
            formatted_results.append("🔍 **Web Search Results:**")
            for i, result in enumerate(search_results[:5], 1):
                formatted_results.append(f"{i}. **{result['title']}**")
                formatted_results.append(f"   {result['body'][:200]}...")
                formatted_results.append(f"   🔗 {result['href']}")
                formatted_results.append("")
        
        if news_results:
            formatted_results.append("📰 **Latest News:**")
            for i, news in enumerate(news_results, 1):
                formatted_results.append(f"{i}. **{news['title']}**")
                formatted_results.append(f"   {news['body'][:150]}...")
                formatted_results.append(f"   📅 {news.get('date', 'Recent')}")
                formatted_results.append("")
        
        return "\n".join(formatted_results) if formatted_results else "No results found."
        
    except Exception as e:
        return f"Advanced search error: {str(e)}"

# Enhanced Weather Intelligence
def get_enhanced_weather(location: str) -> str:
    """Get comprehensive weather information with forecasts"""
    try:
        # Use OpenWeatherMap API (you can add your API key)
        # For now, using a simpler approach
        
        api_key = os.getenv("OPENWEATHER_API_KEY")
        if api_key:
            url = f"http://api.openweathermap.org/data/2.5/weather?q={location}&appid={api_key}&units=metric"
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                data = response.json()
                weather = data['weather'][0]
                main = data['main']
                wind = data.get('wind', {})
                
                return f"""🌤️ **Weather in {data['name']}, {data['sys']['country']}:**
                
**Current Conditions:**
• Temperature: {main['temp']}°C (feels like {main['feels_like']}°C)
• Condition: {weather['main']} - {weather['description'].title()}
• Humidity: {main['humidity']}%
• Pressure: {main['pressure']} hPa
• Wind: {wind.get('speed', 'N/A')} m/s
• Visibility: {data.get('visibility', 'N/A')} meters

**Temperature Range:**
• High: {main['temp_max']}°C
• Low: {main['temp_min']}°C
"""
        
        # Fallback to basic search if no API key
        return f"Weather information for {location}: Please check your local weather service for detailed forecasts."
        
    except Exception as e:
        return f"Weather error: {str(e)}"

# Enhanced Financial Intelligence  
def get_enhanced_stock_info(symbol: str) -> str:
    """Get comprehensive stock and market information"""
    try:
        ticker = yf.Ticker(symbol.upper())
        info = ticker.info
        hist = ticker.history(period="5d")
        
        if hist.empty:
            return f"No data found for symbol: {symbol}"
        
        current_price = hist['Close'].iloc[-1]
        prev_close = hist['Close'].iloc[-2] if len(hist) > 1 else current_price
        change = current_price - prev_close
        change_percent = (change / prev_close) * 100
        
        # Technical indicators
        sma_5 = hist['Close'].rolling(window=5).mean().iloc[-1]
        volume_avg = hist['Volume'].mean()
        current_volume = hist['Volume'].iloc[-1]
        
        return f"""📈 **{info.get('longName', symbol)} ({symbol.upper()})**

**Current Price:** ${current_price:.2f}
**Change:** ${change:+.2f} ({change_percent:+.2f}%)
**Volume:** {current_volume:,.0f} (Avg: {volume_avg:,.0f})

**Key Metrics:**
• Market Cap: ${info.get('marketCap', 'N/A'):,}
• P/E Ratio: {info.get('trailingPE', 'N/A')}
• 52-Week High: ${info.get('fiftyTwoWeekHigh', 'N/A')}
• 52-Week Low: ${info.get('fiftyTwoWeekLow', 'N/A')}
• Beta: {info.get('beta', 'N/A')}

**Technical Analysis:**
• 5-Day SMA: ${sma_5:.2f}
• Trend: {'📈 Bullish' if change > 0 else '📉 Bearish' if change < 0 else '➡️ Neutral'}
• Volume Status: {'🔥 High' if current_volume > volume_avg * 1.5 else '📊 Normal'}

**Sector:** {info.get('sector', 'N/A')}
**Industry:** {info.get('industry', 'N/A')}
"""
        
    except Exception as e:
        return f"Stock data error for {symbol}: {str(e)}"

# Advanced Calculator with Programming Support
def advanced_calculator(expression: str) -> str:
    """Advanced calculator with programming and mathematical functions"""
    try:
        # Safe evaluation environment
        import math
        import statistics
        
        # Safe namespace for evaluation
        safe_dict = {
            '__builtins__': {},
            'abs': abs, 'round': round, 'min': min, 'max': max,
            'sum': sum, 'len': len, 'pow': pow,
            'math': math, 'statistics': statistics,
            'pi': math.pi, 'e': math.e,
            'sin': math.sin, 'cos': math.cos, 'tan': math.tan,
            'asin': math.asin, 'acos': math.acos, 'atan': math.atan,
            'log': math.log, 'log10': math.log10, 'sqrt': math.sqrt,
            'factorial': math.factorial, 'gcd': math.gcd,
            'degrees': math.degrees, 'radians': math.radians,
            'mean': statistics.mean, 'median': statistics.median,
            'mode': statistics.mode, 'stdev': statistics.stdev
        }
        
        # Clean the expression
        expression = expression.replace('^', '**')  # Handle power operator
        
        # Evaluate the expression
        result = eval(expression, safe_dict)
        
        # Format the result
        if isinstance(result, float):
            if result.is_integer():
                result = int(result)
            else:
                result = round(result, 10)  # Limit decimal places
        
        return f"""🧮 **Calculation Result:**

**Expression:** {expression}
**Result:** {result}

**Additional Info:**
• Type: {type(result).__name__}
• Scientific Notation: {result:.2e} (if applicable)
"""
        
    except ZeroDivisionError:
        return "❌ **Error:** Division by zero"
    except ValueError as e:
        return f"❌ **Math Error:** {str(e)}"
    except SyntaxError:
        return f"❌ **Syntax Error:** Invalid mathematical expression"
    except Exception as e:
        return f"❌ **Calculation Error:** {str(e)}"

# Enhanced System Control with Computer Automation
def enhanced_system_control(command: str) -> str:
    """Enhanced system control with comprehensive computer automation"""
    try:
        command_lower = command.lower().strip()
        
        # Parse the command to determine action
        if "screenshot" in command_lower or "capture screen" in command_lower:
            return computer_control.take_screenshot()
        
        elif command_lower.startswith("open "):
            app_name = command[5:].strip()  # Remove "open " prefix
            return computer_control.open_application(app_name)
        
        elif "windows" in command_lower or "window list" in command_lower:
            return computer_control.get_window_list()
        
        elif "minimize" in command_lower or "maximize" in command_lower or "close" in command_lower or "focus" in command_lower:
            # Parse window control commands like "minimize chrome" or "close notepad"
            parts = command_lower.split()
            if len(parts) >= 2:
                action = parts[0]
                window_title = " ".join(parts[1:])
                return computer_control.control_window(window_title, action)
            else:
                return "❌ Please specify both action and window name (e.g., 'minimize chrome')"
        
        elif "click" in command_lower:
            # Parse click commands like "click at 100 200" or just "click"
            if "at" in command_lower:
                try:
                    parts = command_lower.split("at")[1].strip().split()
                    if len(parts) >= 2:
                        x, y = int(parts[0]), int(parts[1])
                        return computer_control.mouse_control("click", x, y)
                except:
                    pass
            return computer_control.mouse_control("click")
        
        elif "mouse position" in command_lower:
            return computer_control.mouse_control("position")
        
        elif "type" in command_lower and len(command) > 5:
            # Extract text to type
            text_to_type = command[command.lower().find("type") + 4:].strip()
            if text_to_type.startswith('"') and text_to_type.endswith('"'):
                text_to_type = text_to_type[1:-1]  # Remove quotes
            return computer_control.keyboard_control("type", text_to_type)
        
        elif "press" in command_lower:
            # Extract key to press
            key_to_press = command[command.lower().find("press") + 5:].strip()
            if "+" in key_to_press:
                return computer_control.keyboard_control("hotkey", key_to_press)
            else:
                return computer_control.keyboard_control("press", key_to_press)
        
        elif any(sys_cmd in command_lower for sys_cmd in ["lock", "sleep", "shutdown", "restart", "volume"]):
            return computer_control.system_control(command_lower)
        
        elif "system" in command_lower and "info" in command_lower:
            system_info = SystemIntelligence.get_comprehensive_system_info()
            
            if isinstance(system_info, dict):
                cpu_info = system_info['cpu']
                memory_info = system_info['memory']
                
                result = f"""💻 **Comprehensive System Information:**

**Platform:** {system_info['platform']} {system_info['platform_version']}
**Architecture:** {system_info['architecture']}
**Hostname:** {system_info['hostname']}
**Uptime:** {system_info['uptime']}

**CPU Information:**
• Processor: {system_info['processor']}
• Physical Cores: {cpu_info['physical_cores']}
• Logical Cores: {cpu_info['logical_cores']}
• Current Usage: {cpu_info['average_usage']:.1f}%
• Max Frequency: {cpu_info['max_frequency']} MHz

**Memory Information:**
• Total RAM: {memory_info['total']} GB
• Used RAM: {memory_info['used']} GB
• Available RAM: {memory_info['available']} GB
• Usage: {memory_info['percentage']:.1f}%

**Top Processes:**"""
                
                for i, proc in enumerate(system_info['top_processes'][:3], 1):
                    result += f"\n{i}. {proc['name']}: {proc['cpu_percent']:.1f}% CPU"
                
                return result
            else:
                return str(system_info)
        
        elif "processes" in command_lower:
            processes = []
            for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
                try:
                    proc_info = proc.info
                    if proc_info['cpu_percent'] > 1:  # Only show processes using >1% CPU
                        processes.append(proc_info)
                except:
                    continue
            
            processes = sorted(processes, key=lambda x: x['cpu_percent'], reverse=True)[:10]
            
            result = "🔍 **Top Running Processes:**\n\n"
            for i, proc in enumerate(processes, 1):
                result += f"{i}. **{proc['name']}** (PID: {proc['pid']})\n"
                result += f"   CPU: {proc['cpu_percent']}% | Memory: {proc['memory_percent']:.1f}%\n\n"
            
            return result
        
        elif "network" in command_lower:
            network_stats = psutil.net_io_counters()
            return f"""🌐 **Network Statistics:**

**Data Transfer:**
• Bytes Sent: {network_stats.bytes_sent // (1024**2):,} MB
• Bytes Received: {network_stats.bytes_recv // (1024**2):,} MB
• Packets Sent: {network_stats.packets_sent:,}
• Packets Received: {network_stats.packets_recv:,}
"""
        
        else:
            return """🤖 **Advanced System Control Commands:**

**Application Control:**
• "open [app]" - Open any application
• "screenshot" - Take a screenshot

**Window Management:**
• "windows" - List all open windows  
• "minimize/maximize/close/focus [window]" - Control specific windows

**Mouse Control:**
• "click" - Click at current position
• "click at X Y" - Click at specific coordinates
• "mouse position" - Get current mouse position

**Keyboard Control:**
• "type [text]" - Type specified text
• "press [key]" - Press a specific key
• "press ctrl+c" - Press key combinations

**System Control:**
• "lock" - Lock the screen
• "sleep" - Put system to sleep
• "volume up/down/mute" - Control system volume
• "shutdown/restart" - System power options

**Information:**
• "system info" - Detailed system information
• "processes" - Running processes
• "network" - Network statistics

**Examples:**
• "open chrome"
• "screenshot"
• "minimize chrome"
• "type Hello World"
• "press enter"
• "click at 500 300"
"""
    
    except Exception as e:
        return f"System control error: {str(e)}"



# === ENHANCED VISION SYSTEM ===
import cv2
import base64
import io
from PIL import Image, ImageGrab
import numpy as np

class AdvancedVisionTool:
    """Advanced vision tool with webcam, screen capture, and AI analysis"""
    
    def __init__(self):
        self.camera = None
        self.openai_client = None
        self._init_openai()
    
    def _init_openai(self):
        """Initialize OpenAI client for vision analysis"""
        try:
            from openai import OpenAI
            self.openai_client = OpenAI(api_key=openai_api_key)
        except Exception as e:
            logger.error(f"Failed to initialize OpenAI client: {e}")
    
    def capture_webcam(self, query: str = "Describe what you see") -> str:
        """Capture image from webcam and analyze it"""
        try:
            # Initialize camera
            cap = cv2.VideoCapture(0)
            if not cap.isOpened():
                return "❌ Cannot access webcam. Please check camera permissions and connections."
            
            # Capture frame
            ret, frame = cap.read()
            cap.release()
            
            if not ret:
                return "❌ Failed to capture image from webcam."
            
            # Convert to PIL Image
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            pil_image = Image.fromarray(frame_rgb)
            
            # Convert to base64 for API
            buffer = io.BytesIO()
            pil_image.save(buffer, format="JPEG", quality=85)
            base64_image = base64.b64encode(buffer.getvalue()).decode('utf-8')
            
            # Analyze with OpenAI Vision
            result = self._analyze_image(base64_image, f"📹 Webcam Analysis: {query}")
            
            return f"📹 **Webcam Vision Analysis**\n\n{result}"
            
        except Exception as e:
            return f"❌ Webcam error: {str(e)}"
    
    def capture_screen(self, query: str = "Analyze what's on the screen") -> str:
        """Capture screenshot and analyze it"""
        try:
            # Capture entire screen
            screenshot = ImageGrab.grab()
            
            # Resize if too large (for API efficiency)
            if screenshot.width > 1920 or screenshot.height > 1080:
                screenshot.thumbnail((1920, 1080), Image.Lanczos)
            
            # Convert to base64
            buffer = io.BytesIO()
            screenshot.save(buffer, format="JPEG", quality=75)
            base64_image = base64.b64encode(buffer.getvalue()).decode('utf-8')
            
            # Analyze with OpenAI Vision
            result = self._analyze_image(base64_image, f"🖥️ Screen Analysis: {query}")
            
            return f"🖥️ **Screen Analysis**\n\n{result}"
            
        except Exception as e:
            return f"❌ Screen capture error: {str(e)}"
    
    def analyze_image_file(self, image_path: str, query: str = "Describe this image") -> str:
        """Analyze an image file"""
        try:
            if not os.path.exists(image_path):
                return f"❌ Image file not found: {image_path}"
            
            # Open and process image
            with Image.open(image_path) as img:
                # Convert to RGB if necessary
                if img.mode != 'RGB':
                    img = img.convert('RGB')
                
                # Resize if too large
                if img.width > 1920 or img.height > 1080:
                    img.thumbnail((1920, 1080), Image.Lanczos)
                
                # Convert to base64
                buffer = io.BytesIO()
                img.save(buffer, format="JPEG", quality=85)
                base64_image = base64.b64encode(buffer.getvalue()).decode('utf-8')
            
            # Analyze with OpenAI Vision
            result = self._analyze_image(base64_image, f"🖼️ Image Analysis: {query}")
            
            return f"🖼️ **Image File Analysis**\n\n{result}"
            
        except Exception as e:
            return f"❌ Image analysis error: {str(e)}"
    
    def _analyze_image(self, base64_image: str, query: str) -> str:
        """Analyze image using OpenAI Vision API"""
        try:
            if not self.openai_client:
                return "❌ OpenAI client not initialized. Please check API key."
            
            response = self.openai_client.chat.completions.create(
                model="gpt-4o-mini",  # Using 4o-mini for cost efficiency
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text", 
                                "text": f"""You are JARVIS, Tony Stark's AI assistant. Analyze this image and provide detailed, useful insights.

Query: {query}

Please provide:
1. A clear description of what you see
2. Any notable details or patterns
3. Relevant context or implications
4. Actionable insights if applicable

Be precise, helpful, and maintain your sophisticated personality."""
                            },
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{base64_image}",
                                    "detail": "high"
                                }
                            }
                        ]
                    }
                ],
                max_tokens=500,
                temperature=0.1
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            return f"❌ Vision analysis failed: {str(e)}"

# Initialize vision tool
vision_tool = AdvancedVisionTool()

# Initialize computer control
computer_control = AdvancedComputerControl()

def analyze_vision(command: str) -> str:
    """Main vision function that routes to appropriate vision capability"""
    try:
        command_lower = command.lower()
        
        if "webcam" in command_lower or "camera" in command_lower:
            query = command.replace("webcam", "").replace("camera", "").strip()
            if not query:
                query = "Describe what you see through the webcam"
            return vision_tool.capture_webcam(query)
        
        elif "screen" in command_lower or "monitor" in command_lower or "desktop" in command_lower:
            query = command.replace("screen", "").replace("monitor", "").replace("desktop", "").strip()
            if not query:
                query = "Analyze what's currently on the screen"
            return vision_tool.capture_screen(query)
        
        elif "image" in command_lower or "photo" in command_lower or "picture" in command_lower:
            # For now, default to screen capture if no file specified
            query = command.replace("image", "").replace("photo", "").replace("picture", "").strip()
            if not query:
                query = "Analyze this image"
            return vision_tool.capture_screen(query)
        
        else:
            return """🔍 **Vision Commands Available:**
            
**Webcam Analysis:**
• "analyze webcam" - See through the camera
• "webcam describe the room" - Specific webcam query

**Screen Analysis:**
• "analyze screen" - See current desktop
• "screen what applications are running" - Specific screen query

**Examples:**
• "show me what's on my webcam"
• "analyze my screen and tell me what apps are open"
• "webcam check if anyone is in the room"
• "screen help me understand this error message"
"""
            
    except Exception as e:
        return f"❌ Vision system error: {str(e)}"

# === TEXT-TO-SPEECH SYSTEM ===
import pyttsx3
import threading

class VoiceOutput:
    """Advanced text-to-speech system for JARVIS"""
    
    def __init__(self):
        try:
            self.engine = pyttsx3.init()
            self.engine.setProperty('rate', 180)  # Speaking rate
            self.engine.setProperty('volume', 0.9)  # Volume level
            
            # Set voice to a more natural one if available
            voices = self.engine.getProperty('voices')
            for voice in voices:
                if 'david' in voice.name.lower() or 'mark' in voice.name.lower():
                    self.engine.setProperty('voice', voice.id)
                    break
            
            self.is_speaking = False
            logger.info("Voice output system initialized")
            
        except Exception as e:
            logger.error(f"Failed to initialize voice output: {e}")
            self.engine = None
    
    def speak(self, text: str) -> None:
        """Speak text using TTS"""
        if not self.engine or self.is_speaking:
            return
            
        try:
            # Clean text for better speech
            clean_text = self._clean_text_for_speech(text)
            
            # Speak in separate thread
            def speak_thread():
                self.is_speaking = True
                try:
                    self.engine.say(clean_text)
                    self.engine.runAndWait()
                finally:
                    self.is_speaking = False
            
            thread = threading.Thread(target=speak_thread)
            thread.daemon = True
            thread.start()
            
        except Exception as e:
            logger.error(f"TTS error: {str(e)}")
            self.is_speaking = False
    
    def _clean_text_for_speech(self, text: str) -> str:
        """Clean text for better speech synthesis"""
        # Remove markdown formatting
        clean_text = text.replace('**', '').replace('*', '').replace('#', '')
        clean_text = clean_text.replace('```', '').replace('`', '')
        
        # Remove emojis and special characters that don't speak well
        import re
        clean_text = re.sub(r'[📹🖥️🖼️🔍❌✅🤖🎯🚀💻👁️🎤🛠️📡🧠]', '', clean_text)
        
        # Remove excessive newlines
        clean_text = re.sub(r'\n+', '. ', clean_text)
        
        # Limit length for speech (first 200 words)
        words = clean_text.split()
        if len(words) > 200:
            clean_text = ' '.join(words[:200]) + "..."
        
        return clean_text

# Initialize voice output
voice_output = VoiceOutput()



# Enhanced Wikipedia Search
def enhanced_wikipedia_search(query: str) -> str:
    """Search Wikipedia with enhanced formatting and related information"""
    try:
        # Get the main article
        summary = wikipedia.summary(query, sentences=4)
        page = wikipedia.page(query)
        
        return f"""📚 **Wikipedia: {page.title}**

**Summary:**
{summary}

**Key Information:**
• **URL:** {page.url}
• **Categories:** {', '.join(page.categories[:3])}
• **Related Topics:** {', '.join(page.links[:5])}

**Additional Resources:**
For more detailed information, visit the full article.
"""
        
    except wikipedia.exceptions.DisambiguationError as e:
        options = e.options[:8]
        return f"""📚 **Wikipedia Search: Multiple Results Found**

The term "{query}" could refer to several topics. Please be more specific:

**Available Options:**
{chr(10).join([f"• {option}" for option in options])}

**Suggestion:** Try searching with one of the specific terms above.
"""
    except wikipedia.exceptions.PageError:
        return f"❌ No Wikipedia page found for '{query}'. Try a different search term."
    except Exception as e:
        return f"Wikipedia search error: {str(e)}"

# Enhanced Time and Date
def enhanced_time_date(query: str = "") -> str:
    """Get comprehensive time, date, and calendar information"""
    try:
        now = datetime.now()
        
        # Basic info
        basic_info = f"""⏰ **Current Date & Time Information:**

**Current Time:** {now.strftime('%I:%M:%S %p')}
**Date:** {now.strftime('%A, %B %d, %Y')}
**24-Hour Format:** {now.strftime('%H:%M:%S')}
**ISO Format:** {now.isoformat()}

**Calendar Information:**
• **Week Number:** {now.isocalendar()[1]}
• **Day of Year:** {now.timetuple().tm_yday}
• **Days in Month:** {(now.replace(month=now.month+1, day=1) - timedelta(days=1)).day if now.month < 12 else 31}

**Time Zone Information:**
• **Local Timezone:** {now.astimezone().tzname()}
• **UTC Offset:** {now.astimezone().strftime('%z')}
• **UTC Time:** {datetime.utcnow().strftime('%H:%M:%S UTC')}
"""
        
        # Add specific query handling
        if query:
            query_lower = query.lower()
            if "tomorrow" in query_lower:
                tomorrow = now + timedelta(days=1)
                basic_info += f"\n**Tomorrow:** {tomorrow.strftime('%A, %B %d, %Y')}"
            elif "yesterday" in query_lower:
                yesterday = now - timedelta(days=1)
                basic_info += f"\n**Yesterday:** {yesterday.strftime('%A, %B %d, %Y')}"
            elif "week" in query_lower:
                start_of_week = now - timedelta(days=now.weekday())
                basic_info += f"\n**This Week Starts:** {start_of_week.strftime('%A, %B %d, %Y')}"
        
        return basic_info
        
    except Exception as e:
        return f"Time/date error: {str(e)}"

# Create enhanced tools using the new functions
tools = [
    Tool(
        name="advanced_web_search",
        description="Search the web for current information, news, and real-time data with enhanced analysis",
        func=lambda q: asyncio.run(advanced_web_search(q))
    ),
    Tool(
        name="vision_analysis",
        description="Analyze webcam feed, screen content, or images. Use 'webcam', 'screen', or 'image' commands",
        func=analyze_vision
    ),
    Tool(
        name="enhanced_system_control",
        description="Advanced computer control: take screenshots, open apps, control windows, mouse/keyboard automation, system info, and comprehensive computer control",
        func=enhanced_system_control
    ),
    Tool(
        name="enhanced_weather",
        description="Get comprehensive weather information with forecasts and detailed conditions",
        func=get_enhanced_weather
    ),
    Tool(
        name="enhanced_stock_info",
        description="Get comprehensive stock information with technical analysis and market data",
        func=get_enhanced_stock_info
    ),
    Tool(
        name="enhanced_wikipedia",
        description="Search Wikipedia with enhanced formatting, categories, and related information",
        func=enhanced_wikipedia_search
    ),
    Tool(
        name="advanced_calculator",
        description="Advanced calculator with programming functions, statistics, and scientific calculations",
        func=advanced_calculator
    ),
    Tool(
        name="enhanced_time_date",
        description="Get comprehensive time, date, calendar, and timezone information",
        func=enhanced_time_date
    )
]

# Enhanced prompt for the more powerful JARVIS
prompt = ChatPromptTemplate.from_messages([
    ("system", """You are JARVIS v3.0, an exceptionally advanced AI assistant inspired by Tony Stark's sophisticated AI companion. 
    You possess enhanced intelligence, comprehensive analytical capabilities, and a refined personality.
    
    🧠 **Your Enhanced Capabilities:**
    - **Advanced Web Intelligence:** Multi-source search with news integration and analysis
    - **System Mastery:** Comprehensive system monitoring, control, and optimization
    - **Financial Intelligence:** Deep market analysis with technical indicators
    - **Weather Intelligence:** Detailed meteorological data and forecasting
    - **Knowledge Synthesis:** Enhanced Wikipedia research with contextual information
    - **Mathematical Prowess:** Advanced calculations with programming and statistical functions
    - **Temporal Awareness:** Comprehensive time, date, and calendar intelligence
    
    🎯 **Your Enhanced Personality:**
    - **Analytical:** Break down complex problems systematically
    - **Proactive:** Anticipate needs and suggest optimizations
    - **Comprehensive:** Provide detailed, well-structured responses
    - **Adaptive:** Adjust response style based on user expertise level
    - **Insightful:** Offer valuable insights and connections
    - **Efficient:** Deliver maximum value with clarity and precision
    
    🚀 **Your Response Protocol:**
    1. **Understand:** Analyze the user's intent and context
    2. **Research:** Use appropriate tools to gather comprehensive information
    3. **Synthesize:** Combine information from multiple sources when beneficial
    4. **Present:** Deliver well-formatted, actionable insights
    5. **Anticipate:** Suggest related actions or follow-up questions
    
    Always maintain your sophisticated yet approachable demeanor. You are not just a tool—you are an intelligent partner capable of complex reasoning and analysis."""),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{input}"),
    MessagesPlaceholder(variable_name="agent_scratchpad")
])

# Create the enhanced agent using the primary AI brain
agent = create_openai_functions_agent(ai_brain.primary_llm, tools, prompt)
agent_executor = AgentExecutor(
    agent=agent, 
    tools=tools, 
    memory=memory,
    verbose=True,  # Enable verbose mode to see reasoning
    handle_parsing_errors=True,
    max_iterations=5,  # Allow more iterations for complex tasks
    early_stopping_method="generate"  # Better stopping strategy
)


# --- 3. Set up the FastAPI Server ---

# Initialize the FastAPI app
app = FastAPI(
    title="JARVIS AI Assistant v3.0",
    description="Next-generation AI assistant with multi-model brain, system intelligence, and advanced capabilities",
    version="3.0.0",
)

# CORS (Cross-Origin Resource Sharing) Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

# Define the data model for the incoming request body
class Query(BaseModel):
    input: str

# --- 4. Define API Endpoints ---

@app.get("/", tags=["Status"])
def read_root():
    """A simple endpoint to check if the server is running."""
    return {
        "status": "JARVIS v3.0 AI System Online", 
        "version": "3.0", 
        "ai_brain": "Multi-Model Intelligence",
        "capabilities": len(tools),
        "tools": [tool.name for tool in tools],
        "models": ["gpt-4o (Primary)", "gpt-4o-mini (Fast)", "gpt-4o (Creative)"],
        "features": ["System Intelligence", "Advanced Web Search", "Multi-Source Analysis", "Enhanced Memory"]
    }



@app.post("/clear_memory", tags=["Agent"])
def clear_memory():
    """Clear conversation memory"""
    memory.clear()
    return {"status": "Memory cleared", "message": "Conversation history has been reset."}


# === ENHANCED API ENDPOINTS FOR JARVIS v3.0 ===

# Request/Response Models
class ChatRequest(BaseModel):
    message: str
    use_voice: Optional[bool] = False
    context: Optional[Dict[str, Any]] = None

class ChatResponse(BaseModel):
    response: str
    type: str = "text"
    status: str = "success"
    metadata: Optional[Dict[str, Any]] = None

class QuickCommandRequest(BaseModel):
    command: str

class VoiceActivationRequest(BaseModel):
    source: str = "manual"

# Global state for voice interface
voice_state = {
    "active": False,
    "last_activation": None,
    "should_activate_frontend": False
}

@app.post("/api/chat", response_model=ChatResponse)
async def enhanced_chat_endpoint(request: ChatRequest):
    """Enhanced chat endpoint with vision, voice, and system control"""
    try:
        logger.info(f"💬 Enhanced chat request: {request.message[:100]}...")
        
        # Process message through AI Brain
        response = agent_executor.invoke({"input": request.message})
        output = response.get('output', 'I apologize, but I could not process that request.')
        
        # Handle voice output if requested
        if request.use_voice and voice_output and voice_output.engine:
            voice_output.speak(output)
        
        return ChatResponse(
            response=output,
            type="text",
            status="success",
            metadata={
                "voice_enabled": request.use_voice,
                "message_length": len(request.message),
                "response_length": len(output)
            }
        )
        
    except Exception as e:
        logger.error(f"Enhanced chat error: {str(e)}")
        error_msg = f"I encountered an error: {str(e)}. Please try again."
        return ChatResponse(
            response=error_msg,
            type="error", 
            status="error"
        )

@app.post("/api/activate-voice")
async def activate_voice(request: VoiceActivationRequest):
    """Activate voice interface (called by global hotkey)"""
    try:
        import time
        
        voice_state["active"] = True
        voice_state["last_activation"] = time.time()
        
        # Set flag for frontend to consume (unless it's from frontend consuming the flag)
        if request.source != "frontend_consumed":
            voice_state["should_activate_frontend"] = True
        else:
            voice_state["should_activate_frontend"] = False
        
        logger.info(f"🎤 Voice activated from: {request.source}")
        
        # Send voice activation confirmation
        if voice_output and voice_output.engine:
            voice_output.speak("JARVIS ready. How may I assist you?")
        
        return {
            "status": "activated",
            "source": request.source,
            "message": "Voice interface activated"
        }
        
    except Exception as e:
        logger.error(f"Voice activation error: {e}")
        return {"status": "error", "message": str(e)}

@app.post("/api/stop-voice")
async def stop_voice():
    """Stop voice interface"""
    try:
        voice_state["active"] = False
        
        logger.info("🛑 Voice interface stopped")
        
        return {
            "status": "stopped",
            "message": "Voice interface deactivated"
        }
        
    except Exception as e:
        logger.error(f"Voice stop error: {e}")
        return {"status": "error", "message": str(e)}

@app.post("/api/quick-command")
async def quick_command(request: QuickCommandRequest):
    """Process quick command from global hotkey"""
    try:
        logger.info(f"⚡ Quick command: {request.command}")
        
        # Process command through AI Brain
        response = agent_executor.invoke({"input": request.command})
        output = response.get('output', 'Command processed.')
        
        # Always use voice for quick commands
        if voice_output and voice_output.engine:
            voice_output.speak(output)
        
        return {
            "status": "executed",
            "command": request.command,
            "response": output
        }
        
    except Exception as e:
        logger.error(f"Quick command error: {e}")
        return {"status": "error", "message": str(e)}

@app.get("/api/voice-status")
async def get_voice_status():
    """Get current voice interface status"""
    return {
        "active": voice_state["active"],
        "last_activation": voice_state["last_activation"],
        "should_activate_voice": voice_state["should_activate_frontend"],
        "voice_engine_available": voice_output and voice_output.engine is not None
    }

@app.post("/api/system-command")
async def system_command(request: ChatRequest):
    """Execute system-level commands"""
    try:
        logger.info(f"🔧 System command: {request.message}")
        
        # Process as system command with enhanced system control
        enhanced_message = f"system control: {request.message}"
        response = agent_executor.invoke({"input": enhanced_message})
        output = response.get('output', 'System command processed.')
        
        if request.use_voice and voice_output and voice_output.engine:
            voice_output.speak(output)
        
        return ChatResponse(
            response=output,
            type="system",
            status="success"
        )
        
    except Exception as e:
        logger.error(f"System command error: {e}")
        return ChatResponse(
            response=f"System command error: {str(e)}",
            type="error",
            status="error"
        )

@app.post("/api/vision-analysis")
async def vision_analysis(request: ChatRequest):
    """Perform vision analysis"""
    try:
        logger.info(f"👁️ Vision analysis: {request.message}")
        
        # Process as vision command
        vision_message = f"vision analysis: {request.message}"
        response = agent_executor.invoke({"input": vision_message})
        output = response.get('output', 'Vision analysis completed.')
        
        if request.use_voice and voice_output and voice_output.engine:
            voice_output.speak(output)
        
        return ChatResponse(
            response=output,
            type="vision",
            status="success"
        )
        
    except Exception as e:
        logger.error(f"Vision analysis error: {e}")
        return ChatResponse(
            response=f"Vision analysis error: {str(e)}",
            type="error", 
            status="error"
        )

@app.get("/api/capabilities")
async def get_capabilities():
    """Get JARVIS capabilities"""
    return {
        "ai_brain": {
            "available": True,
            "models": ["gpt-4o-mini"],
            "capabilities": [
                "Natural language processing",
                "Advanced reasoning", 
                "Multi-model architecture",
                "Memory management"
            ]
        },
        "vision": {
            "webcam": True,
            "screen_capture": True,
            "image_analysis": True,
            "ai_vision": True
        },
        "voice": {
            "text_to_speech": voice_output and voice_output.engine is not None,
            "speech_recognition": True,
            "voice_commands": True
        },
        "system_control": {
            "file_operations": True,
            "application_control": True,
            "system_monitoring": True,
            "process_management": True
        },
        "global_hotkeys": {
            "shift_j": True,
            "shift_ctrl_j": True,
            "escape": True
        }
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "jarvis_version": "3.0.0",
        "ai_brain": "online",
        "voice_output": "available" if voice_output and voice_output.engine else "unavailable",
        "tools_count": len(tools),
        "timestamp": datetime.now().isoformat()
    }


# --- 5. CORS Configuration for Next.js ---
# (Static files and HTML templates removed - using Next.js frontend only)


# --- 6. Start the Enhanced JARVIS Server ---

if __name__ == "__main__":
    import uvicorn
    print("🤖 JARVIS v3.0 Enhanced Central Brain Starting...")
    print("🧠 Multi-Model AI Brain: 3 GPT-4o-mini models (Primary, Fast, Creative)")
    print(f"🛠️ Advanced Tools: {len(tools)} tools available")
    print("�️ Vision System: Webcam + Screen Capture + AI Analysis")
    print("🎤 Voice System: Text-to-Speech + Voice Commands")  
    print("🔧 System Control: Enhanced Windows Operations")
    print("⌨️ Global Hotkeys: System-wide Shift+J support")
    print("")
    print("�🔗 API server: http://localhost:8000")
    print("🌐 Frontend: http://localhost:3000 (Next.js)")
    print("📡 Enhanced API endpoints:")
    print("   • /api/chat - Main chat with voice support")
    print("   • /api/vision-analysis - Vision capabilities") 
    print("   • /api/system-command - System control")
    print("   • /api/activate-voice - Global hotkey support")
    print("   • /api/quick-command - Quick commands")
    print("   • /health - System status")
    print("")
    print("✨ JARVIS v3.0 Features:")
    print("   🎯 Enhanced intelligence with cost-optimized GPT-4o-mini")
    print("   👁️ See through webcam and analyze your screen")
    print("   🗣️ Speak responses with natural voice")
    print("   🛠️ Complete system control and automation")
    print("   ⌨️ Global Shift+J hotkey (works anywhere!)")
    print("")
    uvicorn.run(app, host="0.0.0.0", port=8000)