"""Streamlit frontend for the OpenRouter Agent."""
import streamlit as st
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from agent.agent import OpenRouterAgent
from agent.logger import logger

st.set_page_config(
    page_title="OpenRouter Agent",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 OpenRouter Agent with Tools")
st.markdown("Chat with an AI agent powered by free LLMs via OpenRouter")

# Initialize agent
@st.cache_resource
def get_agent():
    try:
        logger.info("Initializing agent from Streamlit")
        return OpenRouterAgent()
    except Exception as e:
        logger.error("Failed to initialize agent from Streamlit", error=str(e))
        st.error(f"Failed to initialize agent: {str(e)}")
        st.info("Make sure to set OPENROUTER_API_KEY in your .env file")
        return None

agent = get_agent()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask me anything..."):
    logger.info("User submitted message", session_id=st.session_state.get("session_id", "unknown"))
    
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Get agent response
    if agent:
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    response = agent.run(prompt)
                    st.markdown(response)
                    st.session_state.messages.append({"role": "assistant", "content": response})
                except Exception as e:
                    error_msg = f"Error: {str(e)}"
                    logger.error("Error in chat interaction", error=str(e))
                    st.error(error_msg)
                    st.session_state.messages.append({"role": "assistant", "content": error_msg})

# Sidebar
with st.sidebar:
    st.header("About")
    st.markdown("""
    This agent uses:
    - **AgentSDK** for agent framework
    - **OpenRouter** for free LLM access
    - **Streamlit** for the UI
    
    ### Available Tools:
    - 🌤️ Weather lookup
    - 📚 Wikipedia search
    
    ### Example queries:
    - "What's the weather in London?"
    - "Tell me about Python programming"
    """)
    
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()
