# 🍳 Personal Chef: AI Recipe Chatbot

Tell the chef what is left in your kitchen, and it searches the web for recipes you can make with it.

Built with LangChain, Google Gemini, Tavily Search and Gradio, and runs as a Streamlit web app or in Google Colab.

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://personal-chef-chatbot.streamlit.app/)

**Live demo:** https://personal-chef-chatbot.streamlit.app/

> You'll need your own Gemini and Tavily API keys to try it.
> 
## Features

- Recipe suggestions based on the ingredients you have
- Live web search through Tavily
- Streaming replies in a chat window
- Conversation memory, so you can ask follow-up questions
- A separate conversation for each browser session

## How it works

```mermaid
flowchart LR
    U[You] --> G[Chat window] --> A[LangChain agent]
    A <--> M[Gemini model]
    A <--> T[Tavily web search]
    A --> G
```

## Tech stack

| Part | Tool |
| --- | --- |
| Agent | LangChain `create_agent` |
| Model | Google Gemini (`gemini-3.5-flash-lite`) |
| Search | Tavily |
| Memory | LangGraph `InMemorySaver` |
| Interface | Streamlit (web app), Gradio (notebook) |

## Getting started

### Prerequisites

- A Google account for Colab
- A Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey)
- A Tavily API key from [Tavily](https://tavily.com)

### Run in Google Colab

1. Open [Google Colab](https://colab.research.google.com), then upload `PersonalChef_chatbot.ipynb` or open it from the **GitHub** tab.
2. Open **Secrets** (the key icon), add the following and turn on notebook access:

   | Name | Value |
   | --- | --- |
   | `GeminiAPI` | your Gemini API key |
   | `Tavily` | your Tavily API key |

3. Select **Runtime → Run all**.
4. Chat below the last cell, or open the `gradio.live` link.

## Project structure

```
app.py                        Streamlit web app
requirements.txt              Python dependencies
PersonalChef_chatbot.ipynb    Colab notebook with a Gradio chat
README.md
.gitignore
```

## Run the Streamlit app locally

```bash
pip install -r requirements.txt
```

Then start the app and enter your keys in the sidebar:

```bash
streamlit run app.py
```

## Deploy on Streamlit Community Cloud

1. Sign in at [share.streamlit.io](https://share.streamlit.io) with GitHub.
2. Click **Create app** and choose this repository, the `main` branch and `app.py`.
3. In **Advanced settings**, choose Python 3.12. No secrets are needed.
4. Click **Deploy**.

## Example prompts

- "I have leftover chicken and rice. What can I make?"
- "Eggs, tomatoes and bread"
- "Give me the instructions for the second recipe"

## Limitations

- Memory is lost when the app or Colab runtime restarts.
- Web app visitors need their own Gemini and Tavily API keys.
- Anyone with the notebook's Gradio link uses the notebook owner's API quota.
- Check recipes for allergens and food safety, especially when using leftovers.

## Future improvements

- Dietary preferences and allergy filters
- Ingredient detection from a fridge photo
