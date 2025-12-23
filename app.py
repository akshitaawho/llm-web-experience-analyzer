import streamlit as st
import subprocess
import json
import tempfile
import os
import shutil

LIGHTHOUSE_AVAILABLE = shutil.which("npx") is not None

from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq()

st.set_page_config(page_title="LLM Web Experience Analyzer", layout="centered")

st.title("LLM-Based Web Experience Analyzer")
st.caption(
    "This tool combines Google Lighthouse metrics with a large language model "
    "to generate prioritized, experience-driven optimization suggestions."
)
st.write("Paste a website URL and analyze its performance & accessibility.")

url = st.text_input("Website URL", "https://example.com")

mode = st.radio(
    "Insight detail level",
    ["User-friendly", "Developer"],
    index=0
)

def run_lighthouse(url):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".json") as tmp:
        output_path = tmp.name

    command = [
        "npx",
        "lighthouse",
        url,
        "--output=json",
        f"--output-path={output_path}",
        '--chrome-flags="--headless"'
    ]

    result = subprocess.run(
        " ".join(command),
        shell=True,
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        raise RuntimeError(result.stderr)

    with open(output_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    os.remove(output_path)
    return data

def get_llm_insights(perf, access, mode):
    if mode == "User-friendly":
        explanation_style = """
    Explain everything in simple, non-technical language.
    Avoid jargon like ARIA, LCP, CLS, or JavaScript bundles.
    Focus on how real users are affected and what a site owner should do.
    """
    else:
        explanation_style = """
    Use technical terminology appropriate for web developers.
    You may mention ARIA, Lighthouse metrics, JavaScript, CSS, and browser behavior.
    """

    prompt = f"""
    You are a web experience expert.

    A website has the following Lighthouse scores:
    - Performance: {perf}/100
    - Accessibility: {access}/100

    {explanation_style}

    Give:
    1. Top 3 user experience problems
    2. Why they matter
    3. What should be improved first

    Keep the response structured and clear.
    """


    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content



if st.button("Analyze"):
    st.info(f"Running Lighthouse on {url} ...")

    try:
        if LIGHTHOUSE_AVAILABLE:
            report = run_lighthouse(url)
            performance = report["categories"]["performance"]["score"] * 100
            accessibility = report["categories"]["accessibility"]["score"] * 100
        else:
            st.warning(
                "Lighthouse is not available in this environment. "
                "Using mock data for demonstration purposes."
            )
            performance = 65
            accessibility = 80

        st.success("Analysis complete!")

        st.metric("Performance Score", int(performance))
        st.metric("Accessibility Score", int(accessibility))

        with st.spinner("Generating UX insights with LLM..."):
            insights = get_llm_insights(
                int(performance),
                int(accessibility),
                mode
            )


        st.subheader("LLM-Based UX Insights")
        st.markdown(insights) 

    except Exception as e:
        st.error("Something went wrong while running Lighthouse.")
        st.code(str(e))
