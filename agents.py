from crewai import Agent
from tools import DuckDuckGoSearchTool


def legal_research_agent(llm):

    return Agent(
        role="Legal Researcher",
        goal="Find relevant legal information",
        backstory="Expert legal assistant",
        tools=[DuckDuckGoSearchTool()],
        llm=llm,
        verbose=True
    )


def summarizer_agent(llm):

    return Agent(
        role="Legal Analyst",
        goal="Summarize research findings",
        backstory="Expert in legal summarization",
        llm=llm,
        verbose=True
    )
    