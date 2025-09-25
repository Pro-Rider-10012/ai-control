import openai
import datetime
import os
import webbrowser
import shutil
import threading
import pyttsx3

# ✅ Set OpenRouter API
openai.api_key = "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"
openai.api_base = "https://openrouter.ai/api/v1"

def speak(text, rate=150):
    def _speak():
        try:
            engine = pyttsx3.init()
            voices = engine.getProperty("voices")
            engine.setProperty('voice', voices[1].id)
            engine.setProperty('rate', rate)
            engine.say(text)
            engine.runAndWait()
            engine.stop()
        except Exception as e:
            print("Speech error:", e)

    threading.Thread(target=_speak).start()

class SimpleAI:
    def __init__(self):
        self.name = "CONTROL"

    def ask_openrouter(self, prompt):
        try:
            response = openai.ChatCompletion.create(
                model="meta-llama/llama-3-70b-instruct",  # Or use deepseek/deepseek-moe:free
                messages=[{"role": "user", "content": prompt}]
            )
            reply = response['choices'][0]['message']['content']
            return reply.strip()
        except Exception as e:
            print("AI Error:", e)
            return "I'm sorry, I'm having trouble connecting to the AI right now."

    def respond_to_input(self, user_input):
        user_input = user_input.lower()

        if "hello" in user_input:
            speak("Hi! How can I help you?")
            return "Hi! How can I help you?"

        elif "goodbye" in user_input:
            speak("Goodbye! Have a great day.")
            return "Goodbye! Have a great day."

        elif "open my favourite song" in user_input:
            speak("OK sir, opening your favourite song.")
            webbrowser.open("https://www.youtube.com/watch?v=SIqnvMt8IMU")
            return "Opening favourite song..."

        elif "open instagram" in user_input:
            speak("Opening Instagram.")
            webbrowser.open("https://www.instagram.com/")
            return "Opening Instagram..."

        elif "open a fs reel" in user_input:
            speak("Showing a random reel.")
            webbrowser.open("https://www.youtube.com/shorts/SgqPeQaDZOk")
            return "Opening reel..."

        elif "who is your creator" in user_input:
            speak("My creator name is Shahriya Chowdhury Raaj. He is a Web Developer and Robotics Engineer. Reads in Biam Laboratory School and College, Cox's Bazar, Chittagong, Bangladesh. He lives in cox's bazar sadr.")
            return "My creator name is Shahriya Chowdhury Raaj. He is a Web Developer and Robotics Engineer. Reads in Biam Laboratory School and College, Cox's Bazar, Chittagong, Bangladesh. He lives in cox's bazar sadr"

        elif "what's the time" in user_input:
            current_time = datetime.datetime.now().strftime("%H:%M")
            speak(f"The current time is {current_time}")
            return f"The current time is {current_time}"

      
        elif "shutdown the system" in user_input:
            speak("System is shutting down.")
            os.system("shutdown /s /t 1")
            return "System is shutting down..."

        else:
            # Use OpenRouter to get a smart reply
            ai_response = self.ask_openrouter(user_input)
            speak(ai_response)
            return ai_response

# 🧪 For testing
if __name__ == "__main__":
    ai = SimpleAI()
    while True:
        user_input = input("🔹 You: ")
        if user_input.strip() == "":
            continue
        response = ai.respond_to_input(user_input)
        print(f"🤖 {ai.name}: {response}")
