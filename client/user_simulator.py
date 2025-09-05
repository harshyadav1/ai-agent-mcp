# client/user_simulator.py

import asyncio
import websockets
import json

async def send_queries():
    uri = "ws://localhost:8765/UserClient"
    async with websockets.connect(uri) as websocket:
        print("Connected to MCP Server as UserClient.")
        await asyncio.sleep(1) # Give agents time to connect
        print("Sending predefined queries.")
        
        queries = [
            "I have a problem with my bill.",
            "My internet is not working.",
            "I want to know the weather tomorrow.",
        ]

        for query in queries:
            print(f"> {query}")
            if query.lower() == 'exit':
                break
            
            message = {
                "from": "UserClient",
                "to": "TriageAgent", # Always send the initial query to the TriageAgent
                "content": query
            }
            
            await websocket.send(json.dumps(message))
            print("Query sent to TriageAgent.")
            await asyncio.sleep(2) # Wait a bit between queries

if __name__ == "__main__":
    try:
        asyncio.run(send_queries())
    except KeyboardInterrupt:
        print("\nExiting.")
