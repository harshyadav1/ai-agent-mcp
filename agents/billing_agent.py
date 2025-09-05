# agents/billing_agent.py
import google.generativeai as genai
from .base_agent import Agent
import os

genai.configure(api_key=os.environ["GEMINI_API_KEY"])
model = genai.GenerativeModel('gemini-pro')

class BillingAgent(Agent):
    def __init__(self):
        super().__init__("BillingAgent")

    async def handle_message(self, message):
        query = message.get('content')
        self.logger.info(f"Handling billing query: '{query}'")
        
        prompt = f"""
        You are a helpful customer support agent specializing in billing.
        Answer the following customer query in a friendly and professional tone.
        Query: "{query}"
        Answer:
        """
        
        response = model.generate_content(prompt)
        # In a real app, this would be sent back to the user via the MCP server.
        # For this demo, we'll just print it.
        print("\n--- BILLING RESPONSE ---\n")
        print(response.text)
        print("\n------------------------\n")

if __name__ == "__main__":
    import asyncio
    agent = BillingAgent()
    asyncio.run(agent.run())