import streamlit as st
import os
import tempfile
from dotenv import load_dotenv

# Disable CrewAI telemetry to prevent the "signal only works in main thread" error in Streamlit
os.environ["CREWAI_TELEMETRY_OPT_OUT"] = "true"

load_dotenv()

st.set_page_config(
    page_title="Certificate Verification System",
    page_icon="🕵️",
    layout="wide"
)

st.title("🕵️ Medical & Government Certificate Verification")
st.markdown("Automated Digital Forensics for Verifying Medical, Academic, and Government Certificates.")

# ---- Sidebar for Configuration ----
with st.sidebar:
    st.header("⚙️ Configuration")
    
    # Check if keys exist in environment
    env_groq = os.getenv("GROQ_API_KEY", "")
    env_google = os.getenv("GOOGLE_FACT_CHECK_API_KEY", "")
    
    groq_api_key = st.text_input("Groq API Key (Mixtral 8x7B)", type="password", value=env_groq, help="Required for the CrewAI LLM Agents.")
    google_api_key = st.text_input("Google Fact Check API Key", type="password", value=env_google, help="Required for fact checking against trusted sources.")
    
    if groq_api_key:
        os.environ["GROQ_API_KEY"] = groq_api_key
    if google_api_key:
        os.environ["GOOGLE_FACT_CHECK_API_KEY"] = google_api_key
        # Also set the legacy var if needed
        os.environ["GOOGLE_API_KEY"] = google_api_key

    st.markdown("---")
    st.info("Don't have API keys? You can get a free Groq API key from [groq.com](https://console.groq.com/) and Google API key from [Google Cloud Console](https://console.cloud.google.com/).")

# Stop execution if Groq key isn't provided
if not os.environ.get("GROQ_API_KEY"):
    st.warning("⚠️ Please provide your Groq API Key in the sidebar to run the agents. The application cannot proceed without it.")
    st.stop()

# Safe lazy import so config.py doesn't crash on load if keys weren't in .env
from agents.orchestrator import run_misinfo_crew

# ---- Main Content ----
tab1, tab2, tab3 = st.tabs(["📝 Certificate Details", "🔗 Verify Registry URL", "🖼️ Upload Certificate Image"])

with tab1:
    st.subheader("Analyze Certificate Details")
    text_input = st.text_area("Enter the certificate body text, ID number, or issuing authority to verify:", height=150)
    
    if st.button("Verify Details"):
        if not text_input.strip():
            st.error("Please enter some text to verify.")
        else:
            with st.spinner("Agents are analyzing the certificate data... This usually takes ~15-30 seconds."):
                try:
                    result = run_misinfo_crew(text=text_input)
                    st.success("Analysis Complete!")
                    st.markdown("### Agent Verdict")
                    st.info(result)
                except Exception as e:
                    st.error(f"An error occurred: {str(e)}")

with tab2:
    st.subheader("Check Official Registry")
    url_input = st.text_input("Paste a URL to the official hospital or government registry:")
    
    if st.button("Verify Registry"):
        if not url_input.strip():
            st.error("Please enter a valid URL.")
        else:
            with st.spinner("Scraping and cross-referencing registry database..."):
                try:
                    result = run_misinfo_crew(url=url_input)
                    st.success("Analysis Complete!")
                    st.markdown("### Agent Verdict")
                    st.info(result)
                except Exception as e:
                    st.error(f"An error occurred: {str(e)}")

with tab3:
    st.subheader("Document Image Forensics")
    st.markdown("Upload a certificate scan to check for forged seals, altered dates, or mismatched fonts.")
    uploaded_file = st.file_uploader("Upload Image (JPG, PNG)", type=["jpg", "jpeg", "png"])
    
    if st.button("Analyze Image"):
        if uploaded_file is None:
            st.error("Please upload an image first.")
        else:
            with st.spinner("Forensic agents are examining the image..."):
                # Save uploaded file temporarily for the agent to access
                try:
                    with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp_file:
                        tmp_file.write(uploaded_file.getvalue())
                        # Replace backslashes with forward slashes to prevent JSON escape errors in Groq LLM tool calls
                        temp_path = tmp_file.name.replace("\\", "/")
                        
                    result = run_misinfo_crew(image_path=temp_path)
                    st.success("Analysis Complete!")
                    st.markdown("### Agent Verdict")
                    st.info(result)
                    
                    # Cleanup after execution
                    os.unlink(temp_path)
                except Exception as e:
                    st.error(f"An error occurred: {str(e)}")