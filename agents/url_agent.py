from crewai import Agent, Task
from tools.web_scraper import scrape_website

def get_url_agent_and_task(llm, url_input):
    agent = Agent(
        role="Web Intelligence Specialist",
        goal="Scrape the URL and evaluate the content's factual accuracy and site credibility.",
        backstory="A digital forensics expert specializing in source credibility.",
        tools=[scrape_website],
        verbose=True,
        allow_delegation=False,
        llm=llm
    )
    task = Task(
        description=f"Scrape and analyze this URL: '{url_input}'. Report on the content's credibility.",
        agent=agent,
        expected_output="An analysis of the website's content and potential biases."
    )
    return agent, task