import os
from crewai import Crew
from crewai import LLM

from agents import legal_research_agent, summarizer_agent
from tasks import research_task, summary_task
from knowledge_store import save_research

# Set Groq API Key
os.environ["GROQ_API_KEY"] = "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"

# Tell CrewAI to use Groq instead of OpenAI
llm = LLM(
    model="groq/llama-3.3-70b-versatile",
    temperature=0.2
)

def run_agent(query):

    researcher = legal_research_agent(llm)
    summarizer = summarizer_agent(llm)

    task1 = research_task(researcher, query)
    task2 = summary_task(summarizer)

    crew = Crew(
        agents=[researcher, summarizer],
        tasks=[task1, task2],
        verbose=True
    )

    result = crew.kickoff()

    save_research(str(result))

    return result


if __name__ == "__main__":

    query = input("Enter legal query: ")
    result = run_agent(query)

    print("\nFinal Result\n")
    print(result)