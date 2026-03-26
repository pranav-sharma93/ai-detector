from crewai import Agent, Task
from tools.image_analyzer import analyze_image

def get_image_agent_and_task(llm, image_path):
    agent = Agent(
        role="Document Forensics Expert",
        goal="Examine certificate images for signs of tampering, forged signatures, altered seals, or mismatched fonts.",
        backstory="An expert in computer vision, digital image forensics, and manipulated physical media detection.",
        tools=[analyze_image],
        verbose=True,
        allow_delegation=False,
        llm=llm
    )
    task = Task(
        description=f"Analyze the uploaded certificate scan located at '{image_path}'. Report any signs of tampering like edited EXIF data or cloned pixels.",
        agent=agent,
        expected_output="A forensic report on the document scan integrity."
    )
    return agent, task