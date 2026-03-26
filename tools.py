from langchain_community.tools import DuckDuckGoSearchRun
from crewai.tools import BaseTool


class DuckDuckGoSearchTool(BaseTool):
    name: str = "DuckDuckGo Search"
    description: str = "Search the internet for legal information."

    def _run(self, query: str):
        search = DuckDuckGoSearchRun()
        return search.run(query)