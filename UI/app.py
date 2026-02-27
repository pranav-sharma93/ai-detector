import streamlit as st
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from crewai import Crew, Task, Process
from agents.text_agent import create_text_agent, TEXT_ANALYSIS_PROMPT
from agents.verdict_agent import create_verdict_agent, FINAL_VERDICT_PROMPT
from tools.fact_checker import fact_check_claim
from tools.web_scraper import scrape_article

# ---- Page Config ----
st.set_page_config(
    page_title="TruthGuard AI",
    page_icon="🔍",
    layout="wide"
)

# ---- Custom Styling ----
st.markdown("""
<style>
    .main-header {
        font-size: 2.8rem;
        font-weight: bold;
        text-align: center;
        background: linear-gradient(90deg, #1f77b4, #ff4444);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        padding: 10px;
    }
    .subtitle {
        text-align: center;
        color: gray;
        font-size: 1.1rem;
        margin-bottom: 20px;
    }
    .verdict-box {
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        font-size: 1.5rem;
        font-weight: bold;
        margin: 10px 0;
    }
    .fake { background-color: #ff4444; color: white; }
    .misleading { background-color: #ffbb33; color: black; }
    .partial { background-color: #ff8c00; color: white; }
    .credible { background-color: #00C851; color: white; }
</style>
""", unsafe_allow_html=True)

# ---- Header ----
st.markdown('<p class="main-header">🔍 TruthGuard AI</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Multimodal Misinformation Detection powered by AI Agents</p>', unsafe_allow_html=True)
st.divider()

# ---- Input Section ----
col1, col2 = st.columns(2)

with col1:
    st.subheader("📝 Text / News Input")
    input_mode = st.radio("Choose input type:", ["Paste Text", "Enter URL"])

    if input_mode == "Paste Text":
        user_text = st.text_area(
            "Paste the news article or claim here:",
            height=250,
            placeholder="Paste any news, social media post, or claim you want to verify..."
        )
        url_input = None
    else:
        url_input = st.text_input(
            "Enter URL:",
            placeholder="https://example.com/news-article"
        )
        user_text = None

with col2:
    st.subheader("🖼️ Image Input (Optional)")
    uploaded_image = st.file_uploader(
        "Upload an image to analyze",
        type=["jpg", "jpeg", "png", "webp"]
    )
    if uploaded_image:
        st.image(uploaded_image, caption="Uploaded Image", use_column_width=True)
    else:
        st.info("💡 Image analysis coming in next version. For now, focus on text analysis.")

# ---- Analyze Button ----
st.divider()
analyze_btn = st.button(
    "🔍 Analyze for Misinformation",
    type="primary",
    use_container_width=True
)

# ---- Analysis Logic ----
if analyze_btn:

    # Validation
    if not user_text and not url_input:
        st.error("⚠️ Please provide some text or a URL to analyze!")
        st.stop()

    # Handle URL scraping
    if url_input:
        with st.spinner("🌐 Scraping article from URL..."):
            scraped = scrape_article(url_input)
            if scraped["success"]:
                user_text = scraped["title"] + "\n\n" + scraped["content"]
                st.success(f"✅ Successfully scraped: **{scraped['title']}**")
            else:
                st.error("❌ Failed to scrape URL. Please paste the text directly.")
                st.stop()

    # Progress tracking
    progress_bar = st.progress(0)
    status_text = st.empty()

    try:
        # ---- Step 1: Text Analysis ----
        status_text.text("🤖 Text Agent is analyzing content...")
        progress_bar.progress(20)

        text_agent = create_text_agent()

        text_task = Task(
            description=TEXT_ANALYSIS_PROMPT.format(text=user_text[:2000]),
            agent=text_agent,
            expected_output="Structured text analysis with credibility score and verdict."
        )

        text_crew = Crew(
            agents=[text_agent],
            tasks=[text_task],
            process=Process.sequential,
            verbose=False
        )

        text_result = text_crew.kickoff()
        text_report = str(text_result)
        progress_bar.progress(50)

        # ---- Step 2: Fact Check ----
        status_text.text("🔎 Checking against fact-check databases...")
        fact_results = fact_check_claim(user_text[:100])
        progress_bar.progress(70)

        # ---- Step 3: Final Verdict ----
        status_text.text("⚖️ Generating Final Verdict...")

        verdict_agent = create_verdict_agent()

        verdict_task = Task(
            description=FINAL_VERDICT_PROMPT.format(text_report=text_report),
            agent=verdict_agent,
            expected_output="Final verdict with confidence score and recommendations."
        )

        verdict_crew = Crew(
            agents=[verdict_agent],
            tasks=[verdict_task],
            process=Process.sequential,
            verbose=False
        )

        final_result = verdict_crew.kickoff()
        progress_bar.progress(100)
        status_text.text("✅ Analysis Complete!")

        # ---- Display Results ----
        st.divider()
        st.subheader("📊 Analysis Results")

        # Parse verdict for color coding
        final_str = str(final_result).upper()
        if "FAKE" in final_str:
            verdict_class = "fake"
            verdict_emoji = "🚨 FAKE NEWS DETECTED"
        elif "MISLEADING" in final_str:
            verdict_class = "misleading"
            verdict_emoji = "⚠️ MISLEADING CONTENT"
        elif "PARTIALLY" in final_str:
            verdict_class = "partial"
            verdict_emoji = "🟡 PARTIALLY TRUE"
        else:
            verdict_class = "credible"
            verdict_emoji = "✅ CREDIBLE CONTENT"

        # Show verdict banner
        st.markdown(
            f'<div class="verdict-box {verdict_class}">{verdict_emoji}</div>',
            unsafe_allow_html=True
        )

        # Tabs for detailed results
        tab1, tab2, tab3 = st.tabs([
            "🎯 Final Verdict",
            "📝 Detailed Text Analysis",
            "🔎 External Fact Checks"
        ])

        with tab1:
            st.markdown("### Final AI Verdict")
            st.markdown(str(final_result))

        with tab2:
            st.markdown("### Detailed Text Analysis")
            st.markdown(text_report)

        with tab3:
            st.markdown("### External Fact Check Results")
            if fact_results["found"]:
                for fc in fact_results["results"]:
                    st.info(f"""
                    **Source:** {fc['source']}
                    **Rating:** {fc['rating']}
                    **Claim:** {fc['claim']}
                    """)
            else:
                st.warning("No external fact checks found for this content in the database.")

    except Exception as e:
        st.error(f"❌ Something went wrong: {str(e)}")
        st.info("💡 Tip: Check your API keys in the .env file and try again.")