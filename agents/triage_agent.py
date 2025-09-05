# agents/triage_agent.py

import google.generativeai as genai
from .base_agent import Agent
import os

genai.configure(api_key=os.environ["GEMINI_API_KEY"])
model = genai.GenerativeModel('gemini-pro')

class TriageAgent(Agent):
    def __init__(self):
        super().__init__("TriageAgent")

    async def handle_message(self, message):
        query = message.get('content')
        sender = message.get('from', 'UnknownUser')
        self.logger.info(f"Received query from '{sender}': '{query}'")

        # Use Gemini to classify the query
        prompt = f"""
        Classify the following customer support query into one of these categories: BILLING, TECHNICAL, or UNKNOWN.
        Respond with only one of the category words.
        Query: "{query}"
        Category: 
        """
        
        try:
            response = model.generate_content(prompt)
            category = response.text.strip().upper()
            self.logger.info(f"Gemini classified query as: {category}")
            
            if "BILLING" in category:
                await self.send_message("BillingAgent", query)
            elif "TECHNICAL" in category:
                await self.send_message("TechAgent", query)
            else:
                await self.send_message("FallbackAgent", query)

        except Exception as e:
            self.logger.error(f"Error calling Gemini API: {e}")
            await self.send_message("FallbackAgent", query)

if __name__ == "__main__":
    import asyncio
    agent = TriageAgent()
    asyncio.run(agent.run())