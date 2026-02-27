from crewai import Agent, Task
from tools.image_analyzer import analyze_image

def get_image_agent_and_task(llm, image_path):
    agent = Agent(
        role="Digital Forensics Expert",
        goal="Analyze the image for manipulation, deepfakes, or misleading context.",
        backstory="An expert in computer vision and manipulated media detection.",
        tools=[analyze_image],
        verbose=True,
        allow_delegation=False,
        llm=llm
    )
    task = Task(
        description=f"Analyze the image located at '{image_path}'. Report any signs of tampering.",
        agent=agent,
        expected_output="A forensic report on the image."
    )
    return agent, task