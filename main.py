from crewai import Crew
from task import health_task, feed_task, environment_task

def run_livestock_advisor(symptoms, animal_type, temperature, humidity):
    crew = Crew(
        agents=[
            health_task.agent,
            feed_task.agent,
            environment_task.agent
        ],
        tasks=[health_task, feed_task, environment_task]
    )

    result = crew.kickoff(inputs={
        "symptoms": symptoms,
        "animal_type": animal_type,
        "temperature": temperature,
        "humidity": humidity
    })

    return result
