
import os
from dotenv import load_dotenv
from groq import Groq
from reviewer import review_content

# Load API key
load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def write_content(topic, research_report):

    print("\nWRITER AGENT STARTED")
    print("Creating content...\n")

    prompt = f"""
    You are a professional content writer.

    Topic: {topic}

    Use the following research report:

    {research_report}

    Create a high-quality article using this structure:

    1. Attractive title
    2. Introduction
    3. Main headings and paragraphs
    4. Important points
    5. Conclusion

    Requirements:
    - Use simple English.
    - Make the article informative.
    - Avoid unnecessary repetition.
    - Use clear headings.
    - Do not invent facts.
    - Follow the supplied research.
    """

    try:

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7
        )

        article = response.choices[0].message.content

        print("\nGENERATED ARTICLE:")
        print(article)

        # Send article to Reviewer Agent
        print("\nSending article to Reviewer Agent...")

        reviewed_article = review_content(article)

        print("\nWRITING AND REVIEW COMPLETED!")

        return reviewed_article

    except Exception as e:

        print("Writer error:", e)
        return None


# Test the Writer Agent
if __name__ == "__main__":

    topic = input("Enter article topic: ")

    research_report = input(
        "Enter a short research report: "
    )

    final_article = write_content(topic, research_report)

    if final_article:
        print("\nFINAL REVIEWED ARTICLE:")
        print(final_article)
