"""Main agent implementation using OpenAI Swarm and OpenRouter."""
import os
from typing import List, Dict, Any
from swarm import Swarm, Agent
from openai import OpenAI
from dotenv import load_dotenv
from .tools import get_weather, search_wikipedia
from .logger import logger

load_dotenv()


class OpenRouterAgent:
    """Agent that uses OpenRouter for LLM inference with Swarm framework."""
    
    def __init__(self):
        self.api_key = os.getenv("OPENROUTER_API_KEY")
        self.model = os.getenv("MODEL", "openai/gpt-oss-20b:free")
        
        if not self.api_key:
            logger.error("OPENROUTER_API_KEY not found in environment")
            raise ValueError("OPENROUTER_API_KEY not found in environment")
        
        logger.info("Initializing OpenRouter Agent", model=self.model)
        
        # Initialize OpenAI client with OpenRouter endpoint
        self.client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=self.api_key
        )
        
        # Initialize Swarm client
        self.swarm = Swarm(client=self.client)
        
        # Initialize agent with tools
        self.agent = Agent(
            name="OpenRouter Assistant",
            instructions="""You are a helpful AI assistant with access to tools.
            When users ask about weather, use the get_weather function.
            When users need information from Wikipedia, use the search_wikipedia function.
            Always provide clear and concise responses.""",
            functions=[get_weather, search_wikipedia],
            model=self.model
        )
        
        logger.info("Agent initialized successfully")
    
    def run(self, user_message: str) -> str:
        """
        Run the agent with a user message.
        
        Args:
            user_message: The user's input message
            
        Returns:
            The agent's response
        """
        logger.info("Processing user message", message_length=len(user_message))
        
        try:
            # Run the agent
            messages = [{"role": "user", "content": user_message}]
            response = self.swarm.run(
                agent=self.agent,
                messages=messages
            )
            
            # Extract final response
            if response and response.messages:
                last_message = response.messages[-1]
                content = last_message.get("content", "") if isinstance(last_message, dict) else last_message.content
                
                logger.info("Agent response generated", response_length=len(content))
                return content
            
            logger.warning("No response generated from agent")
            return "No response generated"
            
        except Exception as e:
            logger.error("Error running agent", error=str(e), error_type=type(e).__name__)
            raise
