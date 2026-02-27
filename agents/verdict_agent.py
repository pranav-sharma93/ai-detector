from crewai import Agent, Task

def get_verdict_agent_and_task(llm):
    agent = Agent(
        role="Verdict Aggregator",
        goal="Synthesize findings from text, URL, and image agents to provide a final verdict.",
        backstory="The lead investigator who reviews all evidence to make the final call.",
        verbose=True,
        allow_delegation=False,
        llm=llm
    )
    task = Task(
        description="Review all previous agent reports. Provide a final verdict, a Confidence Score (0-100%, where 100% means definitely fake), and a 3-sentence explanation.",
        agent=agent,
        expected_output="Final Verdict, Confidence Score, and Explanation."
    )
    return agent, task