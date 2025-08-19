# streamlit_app.py
import streamlit as st
import asyncio
from agents import Agent, Runner
from connection import config
from dotenv import load_dotenv

load_dotenv()

# Define your poetry agent
poetry_agent = Agent(
    name="Poetry Agent",
    instructions="You are assigned to create beautiful and creative poetry for the user as per user's requirements."
)

# Async wrapper for running the agent
async def generate_poem(prompt: str):
    result = await Runner.run(poetry_agent, prompt, run_config=config)
    return result.final_output

# Run the async task using asyncio loop for Streamlit
def run_async_task(prompt):
    return asyncio.run(generate_poem(prompt))

# --- Streamlit UI ---
st.set_page_config(page_title="Poetry Generator", page_icon="📝", layout="centered")

# Background and title
st.markdown("""
    <style>
        .main {
            background-color: #fdf6f0;
        }
        h1 {
            color: #d17b0f;
            font-family: "Georgia", serif;
        }
        .stTextArea, .stButton {
            font-family: "Georgia", serif;
        }
    </style>
""", unsafe_allow_html=True)

st.title("📝 Poetry Generator")
st.markdown("Let the words flow... Tell the agent what kind of poem you’d like.")

# Input area
prompt = st.text_area("Describe your poem", 
                      value="Please write a poetry for my mom, it should depict love and respect, not too long nor too short, just 5-6 lines",
                      height=150)

# Submit button
if st.button("Generate Poem"):
    with st.spinner("Composing a poem..."):
        poem = run_async_task(prompt)
    st.markdown("### ✨ Here's your poem:")
    st.success(poem)
