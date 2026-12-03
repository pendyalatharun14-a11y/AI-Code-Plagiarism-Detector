
import streamlit as st
from utils.plagiarism_checker import analyze_code

st.set_page_config(
    page_title="AI Code Plagiarism Detector",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 AI Code Plagiarism Detector")
st.write("Compare two Python programs and identify similarities.")

st.info("Upload two Python files to begin comparison.")

file1 = st.file_uploader(
    "Upload First Python File",
    type=["py"],
    key="file1"
)

file2 = st.file_uploader(
    "Upload Second Python File",
    type=["py"],
    key="file2"
)

if file1 is not None and file2 is not None:

    code1 = file1.read().decode("utf-8")
    code2 = file2.read().decode("utf-8")

    if st.button("🔍 Compare Code", type="primary"):

        results = analyze_code(code1, code2)

        st.subheader("Comparison Results")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Text Similarity",
            f"{results['text_similarity']}%"
        )

        col2.metric(
            "Structure Similarity",
            f"{results['structure_similarity']}%"
        )

        col3.metric(
            "Overall Similarity",
            f"{results['overall_similarity']}%"
        )

        score = results["overall_similarity"]

        st.progress(int(score))

        if score >= 75:
            st.warning("High similarity detected. Manual review recommended.")
        elif score >= 40:
            st.info("Moderate similarity detected. Please review the code.")
        else:
            st.success("Low similarity detected.")

        st.caption(
            "Similarity is an indicator, not proof of plagiarism."
        )
