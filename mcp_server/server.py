import asyncio
import websockets
import json
import logging


logging.basicConfig(level=logging.INFO, format='%(asctime)s - [MCP server] - %(message)s')

CONNECTED_AGENTS = {}

async def handler(websocket, path):
    """
    Handles new websocket connections and message routing.
    The agent's name is part of the connection path, e.g., ws://localhost:8765/TriageAgent
    """
    agent_name = path.strip('/')
    if not agent_name:
        logging.error("Connection attempt without agent name. Closing.")
        await websocket.close()
        return

    CONNECTED_AGENTS[agent_name] = websocket
    logging.info(f"Agent '{agent_name}' connected. Total agents: {len(CONNECTED_AGENTS)}")
    
    try:
        async for message in websocket:
            try:
                data = json.loads(message)
                recipient = data.get('to')
                sender = data.get('from', agent_name)
                
                logging.info(f"Received message from '{sender}' to '{recipient}'")

                if recipient and recipient in CONNECTED_AGENTS:
                    recipient_websocket = CONNECTED_AGENTS[recipient]
                    await recipient_websocket.send(json.dumps(data))
                    logging.info(f"Message routed successfully to '{recipient}'")
                else:
                    logging.warning(f"Recipient '{recipient}' not found or not specified.")
                    # Optional: send an error message back to the sender
                    error_msg = {"error": f"Agent '{recipient}' not connected."}
                    await websocket.send(json.dumps(error_msg))

            except json.JSONDecodeError:
                logging.error("Received non-JSON message.")
            except Exception as e:
                logging.error(f"An error occurred in message handling: {e}")

    finally:
        if agent_name in CONNECTED_AGENTS:
            del CONNECTED_AGENTS[agent_name]
            logging.info(f"Agent '{agent_name}' disconnected. Total agents: {len(CONNECTED_AGENTS)}")

async def main():
    logging.info("MCP Server starting on ws://localhost:8765")
    async with websockets.serve(handler, "localhost", 8765):
        await asyncio.Future()  # run forever

if __name__ == "__main__":
    asyncio.run(main())