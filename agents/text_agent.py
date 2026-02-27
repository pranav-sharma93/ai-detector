from crewai import Agent, Task, LLM
import os
from dotenv import load_dotenv

load_dotenv()

def create_text_agent():
    llm = LLM(
        model="groq/llama-3.3-70b-versatile",
        api_key=os.getenv("GROQ_API_KEY"),
        temperature=0.1
    )

    agent = Agent(
        role="Misinformation Detection Specialist",
        goal="Analyze text and detect if it contains fake news or misinformation.",
        backstory="""You are an expert fact-checker with 20 years of experience. 
        You detect fake news, propaganda, and misleading content. You are 
        methodical, evidence-based, and always explain your reasoning clearly.""",
        llm=llm,
        verbose=True,
        allow_delegation=False
    )
    return agent

TEXT_ANALYSIS_PROMPT = """
Analyze the following text for misinformation and fake news.

TEXT TO ANALYZE:
{text}

Perform this analysis:

1. CLAIM EXTRACTION: What are the top 3 main claims made?
2. LANGUAGE ANALYSIS: Is the language sensational or emotionally manipulative?
3. SOURCE EVALUATION: Are claims backed by credible sources?
4. BIAS DETECTION: Is information selectively presented?
5. CREDIBILITY SCORE: Rate from 0-100 where:
   - 0-30 = Fake News / Misinformation
   - 31-60 = Misleading / Partially True
   - 61-80 = Mostly Credible
   - 81-100 = Highly Credible

Respond in EXACTLY this format:
---
CREDIBILITY_SCORE: [0-100]
VERDICT: [FAKE / MISLEADING / PARTIALLY TRUE / CREDIBLE]
MAIN_CLAIMS: [List the claims]
RED_FLAGS: [List any red flags]
REASONING: [2-3 sentence explanation]
RECOMMENDATIONS: [What should the user do to verify]
---
"""