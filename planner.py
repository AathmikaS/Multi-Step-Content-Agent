
import os
from dotenv import load_dotenv
from groq import Groq

# Load API key from .env
load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def create_plan(topic):

    print("\nPLANNER AGENT STARTED")
    print("Creating a plan...\n")

    prompt = f"""
    You are an expert content planning agent.

    Create a detailed content plan for this topic:
    {topic}

    Divide the work into these sections:
    1. Content objective
    2. Target audience
    3. Research tasks
    4. Main content points
    5. Suggested content structure

    Make the plan clear and easy to follow.
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.5
    )

    plan = response.choices[0].message.content

    print("CONTENT PLAN:")
    print(plan)

    return plan


# Test the Planner Agent
if __name__ == "__main__":

    topic = input("Enter your content topic: ")

    create_plan(topic)
