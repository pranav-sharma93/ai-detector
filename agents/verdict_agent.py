from crewai import Agent, Task

def get_verdict_agent_and_task(llm):
    agent = Agent(
        role="Certificate Authentication Authority",
        goal="Combine all analysis reports and deliver one clear final verdict on document authenticity.",
        backstory="""You are a senior authentication officer who takes complex 
        forensic reports from multiple specialists and turns them into a definitive 
        ruling on a document's legitimacy. You are concise, precise, and authoritative.""",
        verbose=True,
        allow_delegation=False,
        llm=llm
    )
    
    task = Task(
        description="Review all the findings from the previous specialist agents regarding the certificate. Provide a final verdict on whether the document is GENUINE, SUSPICIOUS, or FAKE.",
        agent=agent,
        expected_output="A final structured verdict starting with 'VERDICT: [GENUINE|SUSPICIOUS|FAKE]' followed by CONFIDENCE level, SUMMARY of anomalies, and RECOMMENDED ACTION."
    )
    
    return agent, task