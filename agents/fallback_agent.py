# agents/fallback_agent.py
# ... (imports and model setup are the same) ...
import google.generativeai as genai
import os

from agents.base_agent import Agent

genai.configure(api_key=os.environ["GEMINI_API_KEY"])
model = genai.GenerativeModel('gemini-pro')



class FallbackAgent(Agent):
    def __init__(self):
        super().__init__("FallbackAgent")

    async def handle_message(self, message):
        query = message.get('content')
        self.logger.info(f"Handling uncategorized query: '{query}'")
        
        prompt = f"""
        You are a general support agent. The system could not categorize the user's query.
        Politely inform the user that their request is being forwarded to a human agent who will get back to them shortly.
        Original Query: "{query}"
        Response:
        """

        response = model.generate_content(prompt)
        print("\n--- FALLBACK RESPONSE ---\n")
        print(response.text)
        print("\n-------------------------\n")
        
if __name__ == "__main__":
    import asyncio
    agent = FallbackAgent()
    asyncio.run(agent.run())