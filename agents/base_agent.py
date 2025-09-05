# agents/base_agent.py

import asyncio
import websockets
import json
import os
import logging
from dotenv import load_dotenv

load_dotenv()

class Agent:
    def __init__(self, name, server_uri="ws://localhost:8765"):
        self.name = name
        self.uri = f"{server_uri}/{self.name}"
        self.websocket = None
        self.logger = logging.getLogger(self.name)
        logging.basicConfig(level=logging.INFO, format=f'%(asctime)s - [%(name)s] - %(message)s')

    async def connect(self):
        self.logger.info("Connecting to MCP server...")
        self.websocket = await websockets.connect(self.uri)
        self.logger.info("Connection established.")

    async def send_message(self, recipient, content):
        message = {
            "from": self.name,
            "to": recipient,
            "content": content
        }
        await self.websocket.send(json.dumps(message))
        self.logger.info(f"Sent message to '{recipient}': {content}")

    async def handle_message(self, message):
        """This method should be overridden by subclasses."""
        self.logger.warning(f"Received message but handle_message is not implemented: {message}")

    async def listen(self):
        try:
            async for message in self.websocket:
                data = json.loads(message)
                await self.handle_message(data)
        except websockets.exceptions.ConnectionClosed:
            self.logger.warning("Connection to server closed.")

    async def run(self):
        await self.connect()
        await self.listen()