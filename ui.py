
import streamlit as st
from agent import build_youtube_agent

st.set_page_config(
    page_title="YouTube Video Analyzer",
    page_icon="🎥",
    layout="wide"
)

st.title("YouTube Video Analyzer 🎥")


@st.cache_resource
def get_agent():
    return build_youtube_agent()


agent = get_agent()

video_url = st.text_input(
    "Enter YouTube Video URL:",
    placeholder="https://www.youtube.com/watch?v=JkaxUblCGz0"
)

if st.button("Analyze Video"):

    if not video_url:
        st.warning("Please enter a YouTube URL.")

    else:
        try:
            with st.spinner("Analyzing video..."):

                response_container = st.empty()
                full_response = ""

                for chunk in agent.run(
                    f"Analyze this video: {video_url}",
                    stream=True
                ):

                    if chunk.content:
                        full_response += chunk.content
                        response_container.markdown(full_response)

                st.success("Analysis completed!")

        except Exception as e:
            st.error(f"Something went wrong: {e}")
