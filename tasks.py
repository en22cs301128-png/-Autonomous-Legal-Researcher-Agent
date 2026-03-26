from crewai import Task

def research_task(agent, query):

    return Task(
        description=f"Research the legal query: {query}",
        agent=agent,
        expected_output="Detailed legal explanation with sources"
    )


def summary_task(agent):

    return Task(
        description="Summarize the research findings clearly",
        agent=agent,
        expected_output="Short structured legal summary"
    )