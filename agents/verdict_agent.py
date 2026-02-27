from crewai import Agent, LLM
import os
from dotenv import load_dotenv

load_dotenv()

def create_verdict_agent():
    llm = LLM(
        model="groq/llama-3.3-70b-versatile",
        api_key=os.getenv("GROQ_API_KEY"),
        temperature=0.1
    )

    return Agent(
        role="Final Verdict Analyst",
        goal="Combine all analysis reports and deliver one clear final verdict.",
        backstory="""You are a senior intelligence analyst who takes complex 
        reports from multiple specialists and turns them into clear, simple 
        verdicts that anyone can understand. You are concise and always 
        give practical advice.""",
        llm=llm,
        verbose=True,
        allow_delegation=False
    )

FINAL_VERDICT_PROMPT = """
You have received the following analysis report:

TEXT ANALYSIS:
{text_report}

Based on the above, provide a FINAL VERDICT in EXACTLY this format:
---
FINAL_VERDICT: [FAKE / MISLEADING / PARTIALLY TRUE / CREDIBLE]
CONFIDENCE: [0-100%]
SUMMARY: [2-3 simple sentences anyone can understand]
KEY_EVIDENCE: [Top 3 evidence points]
DANGER_LEVEL: [LOW / MEDIUM / HIGH]
WHAT_TO_DO: [Simple practical advice for the user]
---
"""