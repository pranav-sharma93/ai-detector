from crewai import Crew, Process
import os
from utils.config import GROQ_API_KEY
from agents.text_agent import get_text_agent_and_task
from agents.url_agent import get_url_agent_and_task
from agents.image_agent import get_image_agent_and_task
from agents.verdict_agent import get_verdict_agent_and_task

def run_misinfo_crew(text=None, url=None, image_path=None):
    # Route ALL CrewAI default LLM calls (OpenAI) to Groq's highly compatible API
    key = os.getenv("GROQ_API_KEY") or GROQ_API_KEY
    os.environ["OPENAI_API_BASE"] = "https://api.groq.com/openai/v1"
    os.environ["OPENAI_MODEL_NAME"] = "llama-3.3-70b-versatile"
    os.environ["OPENAI_API_KEY"] = key
    
    # We no longer need to explicitly pass 'llm' to agents since the default is now Groq.
    # But passing None or skipping it works too. For safety, we keep llm=None in our params or set it appropriately.
    llm = None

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