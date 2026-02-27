from crewai import Agent, Task
from tools.fact_checker import fact_check

def get_text_agent_and_task(llm, text_input):
    agent = Agent(
        role="Text Analysis Expert",
        goal="Analyze text for fake news patterns, logical fallacies, and verify factual claims.",
        backstory="A veteran fact-checker and linguist trained to spot misinformation.",
        tools=[fact_check],
        verbose=True,
        allow_delegation=False,
        llm=llm
    )
    task = Task(
        description=f"Analyze this claim: '{text_input}'. Use the fact-checker tool if needed. Report on credibility.",
        agent=agent,
        expected_output="A brief report on the text's factual accuracy and emotional manipulation."
    )
    return agent, task