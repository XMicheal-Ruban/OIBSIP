# Project 3: Voice Assistant
voice_assistant_code = '''
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import os
import random
import requests
import json

class VoiceAssistant:
    def __init__(self):
        # Initialize speech recognition and text-to-speech
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.tts_engine = pyttsx3.init()
        
        # Configure TTS settings
        self.setup_tts()
        
        # Assistant name
        self.name = "Assistant"
        
        # Wake words
        self.wake_words = ['hey assistant', 'hello assistant', 'assistant']
    
    def setup_tts(self):
        """Configure text-to-speech settings"""
        voices = self.tts_engine.getProperty('voices')
        
        # Try to set a female voice if available
        for voice in voices:
            if 'female' in voice.name.lower() or 'zira' in voice.name.lower():
                self.tts_engine.setProperty('voice', voice.id)
                break
        
        # Set speech rate and volume
        self.tts_engine.setProperty('rate', 180)  # Speed of speech
        self.tts_engine.setProperty('volume', 0.8)  # Volume (0.0 to 1.0)
    
    def speak(self, text):
        """Convert text to speech"""
        print(f"Assistant: {text}")
        self.tts_engine.say(text)
        self.tts_engine.runAndWait()
    
    def listen(self):
        """Listen for user input via microphone"""
        try:
            with self.microphone as source:
                print("Listening...")
                # Adjust for ambient noise
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                # Listen for audio
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=5)
            
            print("Processing...")
            # Use Google's speech recognition
            command = self.recognizer.recognize_google(audio).lower()
            print(f"You said: {command}")
            return command
            
        except sr.WaitTimeoutError:
            return "timeout"
        except sr.UnknownValueError:
            return "unknown"
        except sr.RequestError as e:
            print(f"Could not request results; {e}")
            return "error"
    
    def get_current_time(self):
        """Get current time"""
        now = datetime.datetime.now()
        time_str = now.strftime("%I:%M %p")
        return f"The current time is {time_str}"
    
    def get_current_date(self):
        """Get current date"""
        now = datetime.datetime.now()
        date_str = now.strftime("%A, %B %d, %Y")
        return f"Today is {date_str}"
    
    def search_web(self, query):
        """Open web browser with search query"""
        search_url = f"https://www.google.com/search?q={query}"
        webbrowser.open(search_url)
        return f"Searching for {query} on Google"
    
    def open_application(self, app_name):
        """Open applications"""
        app_name = app_name.lower()
        
        applications = {
            'notepad': 'notepad.exe',
            'calculator': 'calc.exe',
            'paint': 'mspaint.exe',
            'chrome': 'chrome.exe',
            'firefox': 'firefox.exe',
            'explorer': 'explorer.exe',
            'cmd': 'cmd.exe',
            'command prompt': 'cmd.exe'
        }
        
        if app_name in applications:
            try:
                os.system(applications[app_name])
                return f"Opening {app_name}"
            except:
                return f"Could not open {app_name}"
        else:
            return f"I don't know how to open {app_name}"
    
    def tell_joke(self):
        """Tell a random joke"""
        jokes = [
            "Why don't scientists trust atoms? Because they make up everything!",
            "Why did the programmer quit his job? Because he didn't get arrays!",
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "What do you call a fake noodle? An impasta!",
            "Why don't eggs tell jokes? They'd crack each other up!"
        ]
        return random.choice(jokes)
    
    def get_weather_info(self, city=""):
        """Get weather information (mock implementation)"""
        if not city:
            return "Please specify a city for weather information"
        
        # This is a simplified version - in real implementation, 
        # you would integrate with a weather API
        return f"I would get weather information for {city}, but I need a weather API key to provide real data. You can integrate with OpenWeatherMap API."
    
    def process_command(self, command):
        """Process and respond to user commands"""
        command = command.lower().strip()
        
        # Greeting commands
        if any(greeting in command for greeting in ['hello', 'hi', 'hey']):
            responses = [
                "Hello! How can I help you today?",
                "Hi there! What would you like to do?",
                "Hey! I'm here to assist you."
            ]
            return random.choice(responses)
        
        # Time commands
        elif any(word in command for word in ['time', 'clock']):
            return self.get_current_time()
        
        # Date commands
        elif any(word in command for word in ['date', 'today', 'day']):
            return self.get_current_date()
        
        # Search commands
        elif 'search' in command or 'google' in command:
            query = command.replace('search', '').replace('google', '').strip()
            if query:
                return self.search_web(query)
            else:
                return "What would you like me to search for?"
        
        # Application commands
        elif 'open' in command:
            app_name = command.replace('open', '').strip()
            if app_name:
                return self.open_application(app_name)
            else:
                return "What application would you like me to open?"
        
        # Joke commands
        elif 'joke' in command or 'funny' in command:
            return self.tell_joke()
        
        # Weather commands
        elif 'weather' in command:
            words = command.split()
            city = ""
            if 'in' in words:
                idx = words.index('in')
                if idx + 1 < len(words):
                    city = ' '.join(words[idx + 1:])
            return self.get_weather_info(city)
        
        # Exit commands
        elif any(word in command for word in ['exit', 'quit', 'bye', 'goodbye']):
            return "goodbye"
        
        # Help commands
        elif 'help' in command or 'what can you do' in command:
            return """I can help you with:
            - Tell time and date
            - Search the web
            - Open applications (notepad, calculator, etc.)
            - Tell jokes
            - Get weather information
            - And much more! Just ask naturally."""
        
        # Default response
        else:
            return "I'm not sure how to help with that. Try asking for help to see what I can do."
    
    def run(self):
        """Main loop for the voice assistant"""
        self.speak(f"Hello! I'm your voice assistant. Say 'Hey Assistant' to wake me up, or just start talking!")
        
        listening_for_wake_word = False
        
        while True:
            try:
                if not listening_for_wake_word:
                    print("\\n" + "="*50)
                    print("Say 'Hey Assistant' to activate, or type 'text' for text mode")
                    print("="*50)
                
                # Get user input
                user_input = input("\\nPress Enter to listen, type 'text' for text mode, or 'quit' to exit: ").strip().lower()
                
                if user_input == 'quit':
                    self.speak("Goodbye!")
                    break
                elif user_input == 'text':
                    # Text mode
                    while True:
                        text_command = input("\\nYou (text): ").strip()
                        if text_command.lower() in ['quit', 'exit', 'voice']:
                            if text_command.lower() == 'voice':
                                print("Switching back to voice mode...")
                                break
                            else:
                                self.speak("Goodbye!")
                                return
                        
                        response = self.process_command(text_command)
                        if response == "goodbye":
                            self.speak("Goodbye!")
                            return
                        else:
                            self.speak(response)
                else:
                    # Voice mode
                    command = self.listen()
                    
                    if command == "timeout":
                        print("No input detected. Try again.")
                        continue
                    elif command == "unknown":
                        self.speak("Sorry, I didn't understand that. Please try again.")
                        continue
                    elif command == "error":
                        self.speak("There was an error with speech recognition.")
                        continue
                    
                    # Check for wake word if not already activated
                    if not listening_for_wake_word:
                        if any(wake_word in command for wake_word in self.wake_words):
                            listening_for_wake_word = True
                            self.speak("Yes, how can I help you?")
                            continue
                        else:
                            # Process command directly if no wake word system
                            pass
                    
                    # Process the command
                    response = self.process_command(command)
                    
                    if response == "goodbye":
                        self.speak("Goodbye!")
                        break
                    else:
                        self.speak(response)
                    
                    listening_for_wake_word = False
                    
            except KeyboardInterrupt:
                self.speak("Goodbye!")
                break

def main():
    print("=== Voice Assistant ===")
    print("\\nRequired packages:")
    print("pip install speechrecognition pyttsx3 pyaudio")
    print("\\nNote: You may need to install additional system dependencies")
    print("for microphone access depending on your operating system.")
    print()
    
    try:
        assistant = VoiceAssistant()
        assistant.run()
    except ImportError as e:
        print(f"Missing required package: {e}")
        print("Please install required packages:")
        print("pip install speechrecognition pyttsx3 pyaudio")
    except Exception as e:
        print(f"Error starting voice assistant: {e}")

if __name__ == "__main__":
    main()
'''

# Save the voice assistant code
with open('voice_assistant.py', 'w') as f:
    f.write(voice_assistant_code)

print("Voice Assistant code created successfully!")