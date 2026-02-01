import os
import requests
from dotenv import load_dotenv
import re 

load_dotenv()

# Récupérer la clé API OpenRouter depuis .env
OPENROUTER_API_KEY = os.getenv("API_KEY")

def clean_response(text):
    # remove <think> ... </think> blocks
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL)
    
    # strip junk spaces
    return text.strip()

# Water tracker class
class WaterIntakeAgent:
    
    def __init__(self):
        self.history = []  # garder l'historique des conversations
    
    def analyse_Intake(self, intake_ml):
        prompt = f"""
        You are a hydration assistant. The user consumed {intake_ml} ml of water today. 
        Give a DIRECT answer.
        """
        
        
        try:
            response = requests.post(
                "https://openrouter.ai/api/v1/completions",   # ⭐ pas chat/completions !
                headers={
                    "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": "deepseek/deepseek-r1-0528",
                    "prompt": prompt,
                    "max_tokens": 150
                },
                timeout=20
            )

            data = response.json()
            raw = data['choices'][0]['text']
            clean = clean_response(raw)
            return clean

        except Exception as e:
            return f"Error: {e}"

# Test the water intake agent
if __name__ == "__main__":
    agent = WaterIntakeAgent()
    intake_ml = 2500  # exemple
    feedback = agent.analyse_Intake(intake_ml)
    print(f"Hydration Analysis: {feedback}")
