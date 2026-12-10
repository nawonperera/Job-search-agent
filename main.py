from typing import List
from pydantic import BaseModel, Field

from dotenv import load_dotenv

load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI

# from tavily import TavilyClient
from langchain_tavily import TavilySearch

# tavily = TavilyClient()

# @tool
# def search(query: str) -> str:
#     """
#     Tool that searches over internet
#     Args:
#         query (str): The search query
#     Returns:
#         str: The search results
#     """
#     print(f"Searching for: {query}")
#     return tavily.search(query=query)


class Source(BaseModel):
    """Schema for a source used by agent"""

    url: str = Field(..., description="The URL of the source")


"""==NOTES==
... means in Pydantic, Field(...) (with Ellipsis) marks the field as required with no default value.

If there is a default value, you pass it as the first argument instead of ... (or use         
  default=...):
  
    class Source(BaseModel):
        url: str = Field("", description="The URL of the source")
        # or:
        url: str | None = Field(default=None, description="The URL of the source") 
  
  With a default value, the field becomes optional when instantiating Source() — if omitted,   
  Pydantic uses that default. (Note: for mutable defaults like lists or dicts, use
  default_factory=list instead of default=[].)
"""


class AgentResponse(BaseModel):
    """Schema for the agent response"""

    answer: str = Field(..., description="The agent's answer to the query")
    sources: List[Source] = Field(
        default_factory=list, description="List of sources used to generaete the answer"
    )


llm = ChatOpenAI(model="gpt-4o", temperature=0)
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools, response_format=AgentResponse)


def main():
    print("Hello from react-search-agent!")
    response = agent.invoke(
        {
            "messages": [
                HumanMessage(
                    content="search for 3 job postings for and ai engineer using langchain in sri lanka and list their details"
                )
            ]
        }
    )
    print(f"Agent response: {response}")


if __name__ == "__main__":
    main()
