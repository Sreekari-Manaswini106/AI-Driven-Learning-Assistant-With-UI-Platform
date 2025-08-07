from dotenv import load_dotenv
load_dotenv()

import os
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI
from langchain_community.tools.tavily_search import TavilySearchResults
from langgraph.prebuilt import create_react_agent
from langchain_core.messages.ai import AIMessage

# ✅ Load API Keys from .env
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "").strip()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "").strip()
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY", "").strip()


def get_response_from_ai_agent(llm_id, query, allow_search, system_prompt=None, provider="OpenAI"):
    """
    Generate a response from a LangGraph agent using either Groq or OpenAI backend.

    Parameters:
    - llm_id: Model name (e.g., "gpt-3.5-turbo", "mixtral-8x7b-32768")
    - query: User prompt (string or list of messages)
    - allow_search: Whether to enable web search with Tavily
    - system_prompt: System instruction for the agent
    - provider: "Groq" or "OpenAI"

    Returns:
    - Final AI response (str) or error message
    """

    # ✅ Select LLM based on provider
    if provider.lower() == "groq":
        if not GROQ_API_KEY:
            return "❌ GROQ_API_KEY is missing in .env"
        llm = ChatGroq(model=llm_id, api_key=GROQ_API_KEY)

    elif provider.lower() == "openai":
        if not OPENAI_API_KEY:
            return "❌ OPENAI_API_KEY is missing in .env"
        llm = ChatOpenAI(model=llm_id, api_key=OPENAI_API_KEY)

    else:
        return "❌ Invalid provider: Use 'Groq' or 'OpenAI'"

    # ✅ Prepare tools
    tools = []
    if allow_search:
        if not TAVILY_API_KEY:
            return "❌ TAVILY_API_KEY is missing in .env"
        tools = [TavilySearchResults(max_results=2, api_key=TAVILY_API_KEY)]

    # ✅ Normalize query input to message list format
    if isinstance(query, str):
        query = [{"role": "user", "content": query}]
    elif isinstance(query, list) and all(isinstance(msg, str) for msg in query):
        query = [{"role": "user", "content": msg} for msg in query]

    # ✅ Create and invoke LangGraph agent
    try:
        agent = create_react_agent(
            model=llm,
            tools=tools,
            state_modifier=system_prompt if system_prompt else None
        )

        result = agent.invoke({"messages": query})
        messages = result.get("messages", [])

        ai_messages = [msg.content for msg in messages if isinstance(msg, AIMessage)]
        return ai_messages[-1] if ai_messages else "⚠️ No valid AI message returned."

    except Exception as e:
        return f"❌ Error during agent execution: {str(e)}"
