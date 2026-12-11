
from planner import create_plan
from researcher import research_topic
from writer import write_content


def main():

    print("=" * 50)
    print("MULTI-STEP CONTENT CREATION AGENT")
    print("=" * 50)

    # Get topic from user
    topic = input("\nEnter your content topic: ")

    if not topic.strip():
        print("Error: Topic cannot be empty.")
        return

    print("\nSTEP 1: PLANNER AGENT")

    plan = create_plan(topic)

    if not plan:
        print("Planning failed!")
        return

    print("\nGENERATED PLAN:")
    print(plan)

    print("\nSTEP 2: RESEARCHER AGENT")

    research_report = research_topic(topic, plan)

    if not research_report:
        print("Research failed!")
        return

    print("\nRESEARCH REPORT:")
    print(research_report)

    print("\nSTEP 3: WRITER AGENT")

    final_article = write_content(topic, research_report)

    if not final_article:
        print("Content creation failed!")
        return

    print("\nSTEP 4: REVIEWER AGENT")
    print("Review completed through Writer Agent.")

    # Save final reviewed article
    with open("final_article.txt", "w", encoding="utf-8") as file:
        file.write(final_article)

    print("\n" + "=" * 50)
    print("CONTENT CREATION COMPLETED!")
    print("=" * 50)

    print("\nFinal article saved as final_article.txt")


if __name__ == "__main__":
    main()
