
import os
from dotenv import load_dotenv
from groq import Groq
from ddgs import DDGS

# Load API key
load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def research_topic(topic):

    print("\nRESEARCHER AGENT STARTED")
    print("Searching for information...\n")

    try:
        # Search the internet
        search_results = DDGS().text(
            topic,
            max_results=5
        )

        if not search_results:
            print("No search results found.")
            return None

        # Collect search results
        research_data = ""

        for i, result in enumerate(search_results, 1):

            research_data += f"""
            Source {i}
            Title: {result.get('title', 'No title')}
            URL: {result.get('href', 'No URL')}
            Information: {result.get('body', 'No description')}

            """

        print("Search completed!")
        print("Summarizing research...\n")

        # Ask Groq to summarize
        prompt = f"""
        You are an expert research agent.

        Research topic: {topic}

        Analyze the following search results:

        {research_data}

        Prepare a research report containing:

        1. Introduction
        2. Important findings
        3. Key facts
        4. Benefits and challenges
        5. Conclusion

        Use only information supported by the
        supplied search results.

        Include source URLs wherever relevant.
        Mention if information is uncertain.
        """

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.3
        )

        research_report = (
            response.choices[0].message.content
        )

        print("RESEARCH REPORT:")
        print(research_report)

        return research_report

    except Exception as e:
        print("Research error:", e)
        return None


# Test the Researcher Agent
if __name__ == "__main__":

    topic = input("Enter research topic: ")

    research_topic(topic)
