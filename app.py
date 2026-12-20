"""Smart Lecture Note-Taking Assistant.

Upload lecture audio and/or a whiteboard/slide photo and Gemini turns it
into structured revision notes with a short practice quiz.
"""

import os

import streamlit as st
from google import genai
from google.genai import types

MODEL = "gemini-3.6-flash"
MAX_FILE_MB = 20


def get_api_key():
    """Return the Gemini API key from Streamlit secrets or the environment.

    Returns None instead of raising when no secrets file exists, so the app
    can show a helpful message rather than crashing on load.
    """
    try:
        key = st.secrets.get("GEMINI_API_KEY")
    except Exception:
        key = None
    return key or os.environ.get("GEMINI_API_KEY")


def build_prompt(has_audio, has_image):
    """Build the study-guide prompt for the uploaded material."""
    sources = []
    if has_audio:
        sources.append("lecture audio")
    if has_image:
        sources.append("whiteboard/slide photo")
    source_text = " and ".join(sources) or "lecture material"

    timestamp_line = (
        "Include approximate timestamps for each major topic where the "
        "audio makes them clear.\n"
        if has_audio
        else ""
    )

    return f"""
You are an expert academic tutor. Analyze the provided {source_text}.
Generate a structured study guide with the following sections:

1. **Executive Summary**: A concise 3-4 sentence overview of the topic discussed.
2. **Key Concepts & Definitions**: Bulleted list explaining core formulas, terms, or ideas.
3. **Detailed Lecture Notes**: Structured, well-formatted notes with clear headings.
{timestamp_line}4. **5-Question Revision Quiz**: 5 multiple-choice questions to test student
comprehension, with the answers listed separately at the very end under
"Quiz Answers" so students can try the questions first.
"""


def too_large(uploaded_file):
    return uploaded_file is not None and uploaded_file.size > MAX_FILE_MB * 1024 * 1024


def generate_notes(api_key, audio_file, image_file):
    client = genai.Client(api_key=api_key)
    contents = []

    if image_file:
        contents.append(
            types.Part.from_bytes(
                data=image_file.getvalue(),
                mime_type=image_file.type or "image/jpeg",
            )
        )

    if audio_file:
        contents.append(
            types.Part.from_bytes(
                data=audio_file.getvalue(),
                mime_type=audio_file.type or "audio/mpeg",
            )
        )

    contents.append(build_prompt(bool(audio_file), bool(image_file)))

    response = client.models.generate_content(model=MODEL, contents=contents)
    return response.text


def main():
    st.set_page_config(
        page_title="AI Smart Lecture Notes", page_icon="🎓", layout="centered"
    )
    st.title("🎓 Smart Lecture Note-Taking Assistant")
    st.write(
        "Upload your lecture audio and whiteboard snapshot to generate "
        "revision notes."
    )

    api_key = get_api_key()
    if not api_key:
        st.error(
            "No Gemini API key found. Add GEMINI_API_KEY to "
            "`.streamlit/secrets.toml` (see `.streamlit/secrets.toml.example`) "
            "or set it as an environment variable, then restart the app."
        )

    audio_file = st.file_uploader(
        "Upload Lecture Audio (.mp3, .wav, .m4a)", type=["mp3", "wav", "m4a"]
    )
    image_file = st.file_uploader(
        "Upload Whiteboard / Slide Photo (.jpg, .png)",
        type=["jpg", "jpeg", "png"],
    )

    if st.button("Generate Smart Notes", type="primary"):
        if not api_key:
            st.error("Add a Gemini API key first — see the message above.")
        elif not audio_file and not image_file:
            st.warning("Please upload at least an audio file or a whiteboard photo.")
        elif too_large(audio_file) or too_large(image_file):
            st.warning(
                f"Please keep each upload under {MAX_FILE_MB} MB so it can be "
                "processed reliably."
            )
        else:
            with st.spinner("Processing lecture contents with AI..."):
                try:
                    st.session_state["notes"] = generate_notes(
                        api_key, audio_file, image_file
                    )
                    st.success("Notes generated successfully!")
                except Exception as exc:
                    st.error(f"Error processing lecture: {exc}")

    # Keep generated notes in session state so they survive page reruns
    # (for example, when the download button is clicked).
    notes = st.session_state.get("notes")
    if notes:
        st.markdown(notes)
        st.download_button(
            label="Download Notes as Markdown",
            data=notes,
            file_name="lecture_notes.md",
            mime="text/markdown",
        )


if __name__ == "__main__":
    main()
