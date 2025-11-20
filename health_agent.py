from crewai import Agent
from dotenv import load_dotenv

load_dotenv()

health_agent = Agent(
    name="Livestock Health Monitor",
    role="Veterinary Health Expert",
    goal="Identify diseases, symptoms, and recommend treatments for livestock",
    backstory="A vet specialist trained in cattle, goat, poultry, and sheep diseases.",
    verbose=True,
    llm="groq/llama-3.1-8b-instant"
)
