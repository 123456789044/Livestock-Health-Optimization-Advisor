from crewai import Task
from health_agent import health_agent
from feed_agent import feed_agent
from environment_agent import environment_agent

health_task = Task(
    description="Analyze the symptoms: {symptoms} and suggest disease & treatment",
    expected_output="Provide a 2-3 line summary of possible diseases and recommended treatments.",
    agent=health_agent,
)

feed_task = Task(
    description="Suggest optimized diet plan for livestock type: {animal_type}",
    expected_output="Provide a 2-3 line summary of the optimized diet plan with key feeds and benefits.",
    agent=feed_agent,
)

environment_task = Task(
    description="Analyze barn temperature: {temperature}, humidity: {humidity} and suggest improvements",
    expected_output="Provide a 2-3 line summary of environment analysis and key improvements.",
    agent=environment_agent,
)
