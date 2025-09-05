# agents/tech_agent.py
import google.generativeai as genai
from .base_agent import Agent
import os

genai.configure(api_key=os.environ["GEMINI_API_KEY"])
model = genai.GenerativeModel('gemini-pro')

from agents.base_agent import Agent


class TechAgent(Agent):
    def __init__(self):
        super().__init__("TechAgent")

    async def handle_message(self, message):
        query = message.get('content')
        self.logger.info(f"Handling technical query: '{query}'")
        
        prompt = f"""
        You are an expert technical support agent. Provide a clear, step-by-step solution
        or helpful advice for the following technical problem.
        Problem: "{query}"
        Solution:
        """
        
        response = model.generate_content(prompt)
        print("\n--- TECHNICAL RESPONSE ---\n")
        print(response.text)
        print("\n--------------------------\n")
        
if __name__ == "__main__":
    import asyncio
    agent = TechAgent()
    asyncio.run(agent.run())