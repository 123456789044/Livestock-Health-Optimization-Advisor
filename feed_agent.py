from crewai import Agent
from dotenv import load_dotenv

load_dotenv()

feed_agent = Agent(
    name="Livestock Nutrition Advisor",
    role="Feed Optimization Expert",
    goal="Provide feed schedules, diet optimization, and growth recommendation",
    backstory="Expert in cattle nutrition and feed optimization.",
    verbose=True,
    llm="groq/llama-3.3-70b-versatile"
)
