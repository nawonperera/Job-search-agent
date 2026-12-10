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

llm=ChatOpenAI(model="gpt-4o", temperature=0)
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools)

def main():
    print("Hello from react-search-agent!")
    response = agent.invoke({"messages": [HumanMessage(content="search for 3 job postings for and ai engineer using langchain in sri lanka and list their details")]})
    print(f"Agent response: {response}")


if __name__ == "__main__":
    main()
