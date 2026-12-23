import os
import sys
from dotenv import load_dotenv
from crewai import Agent, Task, Crew

# Load environment variables from .env file if present
load_dotenv()

# Fail early if the API key is missing from the environment
if not os.getenv("OPENAI_API_KEY"):
    print("Error: OPENAI_API_KEY environment variable is not set.")
    print('Add it to your .env file or set it in PowerShell with: $env:OPENAI_API_KEY="your-key"')
    sys.exit(1)

# Default to openai/gpt-4o-mini if MODEL isn't set
os.environ.setdefault("MODEL", "openai/gpt-4o-mini")


def main() -> None:
    city = input("Which city? ").strip()
    if not city:
        print("Please enter a valid city name.")
        sys.exit(1)

    planner = Agent(
        role="Local Travel Planner",
        goal=(
            "Recommend the 3 best, most memorable places to visit in a given city "
            "for a first-time traveler, with concise, practical tips."
        ),
        backstory=(
            "You are a seasoned travel guide who specializes in short city breaks. "
            "You write for busy travelers who want a crisp, high-signal shortlist "
            "rather than long essays. Every recommendation highlights what makes the "
            "spot worth visiting and includes one quick, actionable tip."
        ),
        verbose=True,
    )

    task = Task(
        description=(
            "Suggest exactly 3 must-visit places in {city} for a first-time visitor. "
            "Pick diverse, iconic spots specific to {city}."
        ),
        expected_output=(
            "A clean numbered list of exactly 3 places with NO intro or outro paragraphs. "
            "Use this exact format:\n"
            "1. <Place Name> — <short highlight and one practical tip>\n"
            "2. <Place Name> — <short highlight and one practical tip>\n"
            "3. <Place Name> — <short highlight and one practical tip>"
        ),
        agent=planner,
    )

    crew = Crew(
        agents=[planner],
        tasks=[task],
    )

    result = crew.kickoff(inputs={"city": city})
    print("\n" + str(result))


if __name__ == "__main__":
    main()
