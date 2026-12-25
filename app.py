"""Personal Chef: a Streamlit chatbot that finds recipes for your leftovers."""
import logging
import uuid

import streamlit as st
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain.messages import AIMessageChunk, HumanMessage
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
from tavily import TavilyClient

SYSTEM_PROMPT = """
You are a personal chef. The user will give you a list of ingredients they have
left over in their house.

Using the web search tool, search the web for recipes that can be made with the
ingredients they have.

Return recipe suggestions and eventually the recipe instructions to the user,
if requested.
"""

st.set_page_config(page_title="Personal Chef", page_icon="🍳")


def build_agent(gemini_key, tavily_key, memory):
    """Create an agent that uses the visitor's own API keys."""
    tavily_client = TavilyClient(api_key=tavily_key)

    @tool
    def web_search(query: str) -> dict:
        """Search the web for information"""
        return tavily_client.search(query)

    model = init_chat_model(
        model="gemini-3.5-flash-lite",
        model_provider="google_genai",
        temperature=1.0,
        api_key=gemini_key,
    )
    return create_agent(
        model=model,
        tools=[web_search],
        system_prompt=SYSTEM_PROMPT,
        checkpointer=memory,
    )


def new_chat():
    st.session_state.thread_id = str(uuid.uuid4())
    st.session_state.messages = []
    st.session_state.memory = InMemorySaver()  # private to this visitor


if "thread_id" not in st.session_state:
    new_chat()

st.title("🍳 Personal Chef")
st.write("Tell me what's left in your kitchen and I'll find you a recipe.")
with st.sidebar:
    st.subheader("Your API keys")
    gemini_key = st.text_input("Gemini API key", type="password").strip()
    tavily_key = st.text_input("Tavily API key", type="password").strip()
    st.caption(
        "Get a [Gemini key](https://aistudio.google.com/apikey) and a "
        "[Tavily key](https://tavily.com). The app uses them for your session "
        "and does not save them to disk."
    )
    st.button("New chat", on_click=new_chat)

has_keys = bool(gemini_key and tavily_key)
if not has_keys:
    st.info("Enter both API keys in the sidebar to start chatting.")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("e.g. leftover chicken and rice", disabled=not has_keys)

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        box = st.empty()
        box.markdown("👨‍🍳 Thinking...")
        answer = ""
        try:
            config = {"configurable": {"thread_id": st.session_state.thread_id}}
            agent = build_agent(gemini_key, tavily_key, st.session_state.memory)
            for chunk, _ in agent.stream(
                {"messages": [HumanMessage(content=prompt)]},
                config=config,
                stream_mode="messages",
            ):
                if not isinstance(chunk, AIMessageChunk):
                    continue  # skip raw search results
                if chunk.tool_call_chunks and not answer:
                    box.markdown("🔎 Searching the web for recipes...")
                if chunk.text:
                    answer += chunk.text
                    box.markdown(answer)
        except Exception:
            logging.exception("Agent request failed")  # details go to the app logs
            answer += "\n\n⚠️ Something went wrong. Check your API keys and quota, then try again."
            box.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})
