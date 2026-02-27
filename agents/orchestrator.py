from crewai import Crew, Process
from langchain_groq import ChatGroq
from utils.config import GROQ_API_KEY
from agents.text_agent import get_text_agent_and_task
from agents.url_agent import get_url_agent_and_task
from agents.image_agent import get_image_agent_and_task
from agents.verdict_agent import get_verdict_agent_and_task

def run_misinfo_crew(text=None, url=None, image_path=None):
    # Initialize the LLM (Mixtral is incredibly fast and free on Groq)
    llm = ChatGroq(
        temperature=0.1, 
        groq_api_key=GROQ_API_KEY, 
        model_name="mixtral-8x7b-32768"
    )

    agents = []
    tasks = []

    # Dynamically add agents based on input
    if text:
        agent, task = get_text_agent_and_task(llm, text)
        agents.append(agent)
        tasks.append(task)

    if url:
        agent, task = get_url_agent_and_task(llm, url)
        agents.append(agent)
        tasks.append(task)

    if image_path:
        agent, task = get_image_agent_and_task(llm, image_path)
        agents.append(agent)
        tasks.append(task)

    # Always add the Verdict Agent at the end
    verdict_agent, verdict_task = get_verdict_agent_and_task(llm)
    agents.append(verdict_agent)
    tasks.append(verdict_task)

    # Assemble the Crew
    crew = Crew(
        agents=agents,
        tasks=tasks,
        process=Process.sequential, # Runs tasks in order, passing context down
        verbose=True
    )

    # Execute
    result = crew.kickoff()
    return str(result)