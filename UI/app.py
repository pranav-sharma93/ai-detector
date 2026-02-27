import streamlit as st
import os
import sys

# Ensure Python can find the modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from agents.orchestrator import run_misinfo_crew

st.set_page_config(page_title="Multimodal Misinfo Detector", page_icon="🕵️‍♂️", layout="wide")

st.title("🕵️‍♂️ AI Agent Misinformation Detector")
st.write("Submit text, links, or images to our swarm of specialized AI Agents for verification.")

# Layout
col1, col2 = st.columns(2)

with col1:
    text_input = st.text_area("1. Enter a Claim or Text (Optional):", height=150)
    url_input = st.text_input("2. Enter an Article URL (Optional):")

with col2:
    image_input = st.file_uploader("3. Upload an Image (Optional):", type=["jpg", "png", "jpeg"])

st.markdown("---")

if st.button("Analyze Evidence", type="primary"):
    if not text_input and not url_input and not image_input:
        st.warning("Please provide at least one piece of evidence (Text, URL, or Image).")
    else:
        with st.spinner("🕵️‍♂️ Agents are investigating... Check terminal for live logs."):
            image_path = None
            
            # Save uploaded image temporarily for the agent to access
            if image_input:
                os.makedirs("temp", exist_ok=True)
                image_path = os.path.join("temp", image_input.name)
                with open(image_path, "wb") as f:
                    f.write(image_input.getbuffer())

            try:
                # Trigger the Orchestrator
                final_verdict = run_misinfo_crew(text=text_input, url=url_input, image_path=image_path)
                
                st.success("Analysis Complete!")
                st.markdown("### 📋 Final Verdict & Confidence Score")
                st.info(final_verdict)

            except Exception as e:
                st.error(f"An error occurred during processing: {e}")

            finally:
                # Cleanup temporary files
                if image_path and os.path.exists(image_path):
                    os.remove(image_path)