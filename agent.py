
import os
from textwrap import dedent

import streamlit as st
from dotenv import load_dotenv

from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.youtube import YouTubeTools


# Load local environment variables
load_dotenv()


# Load Groq API key from Streamlit Cloud secrets
if not os.getenv("GROQ_API_KEY"):
    try:
        if "GROQ_API_KEY" in st.secrets:
            os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]
    except Exception:
        pass


def build_youtube_agent():

    return Agent(
        name="YouTube Agent",

        model=Groq(
            id="openai/gpt-oss-120b"
        ),

        tools=[
            YouTubeTools()
        ],

        instructions=dedent("""
            You are an expert YouTube content analyst
            with a keen eye for detail.

            Your task is to analyze YouTube videos
            and generate comprehensive reports.

            1. VIDEO OVERVIEW
            - Identify the video title.
            - Check video duration and metadata.
            - Identify video type (tutorial, review,
              lecture, entertainment, etc.).
            - Explain the content structure.

            2. TIMESTAMP CREATION
            - Create meaningful timestamps.
            - Identify major topic transitions.
            - Highlight key moments and demonstrations.
            - Format:
              [start_time - end_time] Topic summary.

            3. CONTENT ORGANIZATION
            - Group related segments.
            - Identify main themes.
            - Track topic progression.

            4. KEY LEARNING POINTS
            - Highlight important concepts.
            - Include practical demonstrations.
            - Explain technical terms simply.
            - Mention useful references.

            5. ANALYSIS STYLE
            - Begin with a video overview.
            - Use clear headings.
            - Use relevant emojis:
              📚 Educational
              💻 Technical
              🎮 Gaming
              📱 Tech Review
              🎨 Creative

            QUALITY GUIDELINES:
            - Use retrieved video information.
            - Never invent timestamps.
            - Never fabricate video metadata.
            - If information is unavailable,
              clearly mention it.
            - Ensure comprehensive coverage.
            - Use clean Markdown formatting.
        """),

        add_datetime_to_context=True,

        markdown=True,
    )


# Create agent only when this file is executed directly
if __name__ == "__main__":

    youtube_agent = build_youtube_agent()

    youtube_agent.print_response(
        "Analyze this video: "
        "https://www.youtube.com/watch?v=JkaxUblCGz0",
        stream=True
    )
