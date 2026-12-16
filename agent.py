
from textwrap import dedent
from dotenv import load_dotenv

from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.youtube import YouTubeTools

load_dotenv()


def build_youtube_agent():

    return Agent(
        name="YouTube Agent",

        model=Groq(
            id="openai/gpt-oss-120b"
        ),

        tools=[YouTubeTools()],

        instructions=dedent("""\
            You are an expert YouTube content analyst.

            Follow these steps:

            1. Video Overview
            - Check video length and metadata.
            - Identify video type.
            - Explain the content structure.

            2. Timestamp Creation
            - Create meaningful timestamps.
            - Identify major topic transitions.
            - Highlight important demonstrations.
            - Format: [start_time, end_time, summary].

            3. Content Organization
            - Group related segments.
            - Identify main themes.
            - Track topic progression.

            4. Analysis
            - Highlight key learning points.
            - Include practical demonstrations.
            - Avoid hallucinating timestamps.
            - Provide comprehensive coverage.

            Use clear headings and markdown formatting.
        """),

        add_datetime_to_context=True,
        markdown=True,
    )
