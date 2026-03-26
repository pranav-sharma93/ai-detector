from crewai import Agent, Task
from tools.web_scraper import scrape_article

def get_url_agent_and_task(llm, url_input):
    agent = Agent(
        role="Official Registry Verification Expert",
        goal="Scrape the provided registry URL to confirm if the certificate ID or issuing body exists and is valid.",
        backstory="A digital intelligence expert specializing in querying and validating official government and hospital databases.",
        tools=[scrape_article],
        verbose=True,
        allow_delegation=False,
        llm=llm
    )
    task = Task(
        description=f"Scrape and analyze the verification registry at this URL: '{url_input}'. Report on whether the source seems like a legitimate official database and summarize any certificate matches.",
        agent=agent,
        expected_output="An analysis of the registry website's credibility and any specific data found."
    )
    return agent, task