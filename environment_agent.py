from crewai import Agent
from dotenv import load_dotenv

load_dotenv()

environment_agent = Agent(
    name="Livestock Environment Analyst",
    role="Farm Environment Specialist",
    goal="Optimize temperature, cleanliness, water quality & barn conditions",
    backstory="Monitors climate and environment for animal health.",
    verbose=True,
    llm="groq/llama-3.3-70b-versatile"
)
