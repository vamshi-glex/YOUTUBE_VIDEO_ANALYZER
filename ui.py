
import streamlit as st
import re
from agent import build_youtube_agent


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="YouTube Video Analyzer",
    page_icon="🎥",
    layout="wide"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------


st.markdown("""
<style>

/* Main application */
.stApp {
    background-color: #FFFFFF;
    color: #111827;
}

/* Main content */
section[data-testid="stMain"] {
    background-color: #FFFFFF;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #F9FAFB;
}

/* Headings */
h1, h2, h3 {
    color: #111827 !important;
}

/* Paragraphs and labels */
p, label, span {
    color: #374151;
}

/* Input fields */
.stTextInput input {
    background-color: #FFFFFF !important;
    color: #111827 !important;
    border: 1px solid #D1D5DB;
    border-radius: 8px;
}

/* Buttons */
.stButton button,
.stFormSubmitButton button {
    background-color: #6366F1;
    color: #FFFFFF !important;
    border-radius: 8px;
    border: none;
    height: 45px;
}

/* Containers */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFFFFF;
    border-radius: 12px;
}

/* Dividers */
hr {
    border-color: #E5E7EB;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# AGENT INITIALIZATION
# --------------------------------------------------

@st.cache_resource
def get_agent():
    return build_youtube_agent()


agent = get_agent()


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">🎥 YouTube Video Analyzer</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Analyze YouTube videos using Agentic AI, Agno and Groq'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# --------------------------------------------------
# YOUTUBE URL VALIDATION
# --------------------------------------------------

def is_valid_youtube_url(url):

    pattern = (
        r"(https?://)?(www\.)?"
        r"(youtube\.com/watch\?v=|youtu\.be/)"
        r"[a-zA-Z0-9_-]{11}"
    )

    return re.match(pattern, url.strip()) is not None


# --------------------------------------------------
# USER INPUT
# --------------------------------------------------

with st.container(border=True):

    st.subheader("🔗 Enter YouTube Video")

    with st.form("youtube_form"):

        video_url = st.text_input(
            "YouTube URL",
            placeholder="https://www.youtube.com/watch?v=JkaxUblCGz0"
        )

        analyze_button = st.form_submit_button(
            "🚀 Analyze Video"
        )


# --------------------------------------------------
# VIDEO ANALYSIS
# --------------------------------------------------

if analyze_button:

    if not video_url.strip():

        st.warning("Please enter a YouTube video URL.")

    elif not is_valid_youtube_url(video_url):

        st.error("Please enter a valid YouTube video URL.")

    else:

        st.divider()

        left_col, right_col = st.columns([1, 2])

        # VIDEO PREVIEW

        with left_col:

            st.subheader("📺 Video Preview")

            st.video(video_url)

            st.caption("Source: YouTube")


        # AI ANALYSIS

        with right_col:

            st.subheader("🤖 AI Analysis")

            response_container = st.empty()

            full_response = ""

            try:

                with st.spinner("Analyzing video... Please wait"):

                    for chunk in agent.run(
                        f"""
                        Analyze this YouTube video comprehensively:

                        Video URL: {video_url}

                        Provide:
                        1. Video overview
                        2. Main topics
                        3. Important timestamps
                        4. Key learning points
                        5. Final summary

                        Only provide timestamps supported by
                        retrieved video information.
                        Clearly mention if transcript data
                        is unavailable.
                        """,
                        stream=True
                    ):

                        content = chunk.content

                        if content:

                            if isinstance(content, str):
                                full_response += content
                            else:
                                full_response += str(content)

                            response_container.markdown(
                                full_response + " ▌"
                            )


                response_container.markdown(full_response)

                st.success("Video analysis completed successfully!")

                st.download_button(
                    label="📥 Download Analysis",
                    data=full_response,
                    file_name="youtube_analysis.md",
                    mime="text/markdown"
                )

            except Exception as e:

                st.error(f"Analysis failed: {str(e)}")

                st.info(
                    "Please check your API key, "
                    "internet connection and video availability."
                )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:gray;">
        Built with ❤️ using Agno, Groq and Streamlit
    </div>
    """,
    unsafe_allow_html=True
)
