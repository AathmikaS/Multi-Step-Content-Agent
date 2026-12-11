
from groq import Groq
from dotenv import load_dotenv
import os

# Load API key
load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def review_content(content):

    print("\nReviewing generated content...\n")

    prompt = f"""
    You are a professional content reviewer.

    Review the following content:

    {content}

    Check the content based on these criteria:

    1. Grammar and spelling
    2. Clarity and readability
    3. Accuracy and relevance
    4. Structure and organization
    5. Engagement

    Give:
    - Overall feedback
    - Strengths
    - Weaknesses
    - Suggestions for improvement
    - Final improved version

    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    review = response.choices[0].message.content

    print("CONTENT REVIEW:")
    print(review)

    return review


if __name__ == "__main__":

    sample_content = """
    AI technology helps students learn better.
    It provides personalized learning and instant feedback.
    """

    review_content(sample_content)
