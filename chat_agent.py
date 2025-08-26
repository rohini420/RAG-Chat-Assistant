import openai

from llama_index.core.tools.query_engine import QueryEngineTool
from llama_index.core.tools.types import ToolMetadata
from llama_index.core.agent.react.base import ReActAgent
from llama_index.core.chat_engine.types import AgentChatResponse
from llama_index.llms.openai.base import OpenAI

import chainlit as cl
from chainlit.input_widget import Select, TextInput

from index_wikipages import create_index
from utils import get_apikey

# Add to chat_agent.py

@cl.on_chat_start
async def setup_settings():
    await cl.ChatSettings(
        [
            Select(
                id="MODEL",
                label="OpenAI Model",
                values=["gpt-3.5-turbo"],
            ),
            TextInput(
                id="WIKIPAGE_REQUEST",
                label="Request Wikipage",
                placeholder="please index: London, Paris, Barcelona",
            ),
        ]
    ).send()

# In chat_agent.py

def wikisearch_engine(index):
    return index.as_query_engine(
        response_mode="compact",
        verbose=True,
        similarity_top_k=10,
    )

# In chat_agent.py

def create_react_agent(index, MODEL):
    # Wrap the wiki index as a tool
    wiki_tool = QueryEngineTool.from_defaults(
    query_engine=wikisearch_engine(index),
    name="Wikipedia",
    description="Useful for performing searches on the Wikipedia knowledgebase."
)

    # LLM wrapper (uses the user-selected model)
    llm = OpenAI(model=MODEL)

    # ReAct agent using the tool + LLM
    agent = ReActAgent.from_tools(
        tools=[wiki_tool],
        llm=llm,
        verbose=True,
    )
    return agent

# In chat_agent.py

@cl.on_settings_update
async def setup_agent(settings):
    # Ensure API key is set
    openai.api_key = get_apikey()

    # 1) Get the Wikipage request from settings
    query = settings.get("WIKIPAGE_REQUEST")

    # 2) Build the index for those pages
    index = create_index(query)

    # 3) Get the selected OpenAI model
    MODEL = settings.get("MODEL")

    # 4) Create the ReAct agent and store it for later use
    agent = create_react_agent(index, MODEL)
    cl.user_session.set("agent", agent)

# In chat_agent.py

@cl.on_message
async def main(message: cl.Message):
    # get initialized agent
    agent = cl.user_session.get("agent")
    if agent is None:
        await cl.Message(content="Initialize the agent from the Settings panel first.").send()
        return

    # run the query
    response: AgentChatResponse = await cl.make_async(agent.chat)(message.content)

    # show the answer
    await cl.Message(content=response.response).send()
