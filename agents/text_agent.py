from crewai import Agent, Task
from tools.fact_checker import check_fact

def get_text_agent_and_task(llm, text_input):
    agent = Agent(
        role="Certificate Data Analyst",
        goal="Analyze certificate text details to verify standard formats, issuing authority validity, and cross-reference known database structures.",
        backstory="""You are an expert document authentication specialist with 20 years of experience. 
        You detect forged medical notes, academic degrees, and government IDs. You are 
        methodical, evidence-based, and always explain your reasoning clearly.""",
        tools=[check_fact],
        verbose=True,
        allow_delegation=False,
        llm=llm
    )
    
    task = Task(
        description=f"Analyze the following certificate text or ID for signs of forgery: '{text_input}'. Use the fact reporting tool to check against known registries or templates if necessary.",
        agent=agent,
        expected_output="A detailed credibility analysis of the document data, highlighting expected formats, potential anomalies, and a credibility verdict."
    )
    
    return agent, task