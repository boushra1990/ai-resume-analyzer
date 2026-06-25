import streamlit as st
import pdfplumber


# Function
def extract_text_from_pdf(file):
    text = ""

    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text


# UI
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄"
)

st.title("📄 AI Resume Analyzer")

st.sidebar.title("About")

st.sidebar.info(
    """
    AI Resume Analyzer

    Compare your resume with a job description
    and identify missing keywords.
    """
)

st.write("Upload your resume and compare it with a job description.")

job_description = st.text_area(
    "Paste Job Description Here"
)

uploaded_file = st.file_uploader(
    "Upload Your Resume",
    type=["pdf"]
)

analyze_button =st.button("Analyze resume")

if uploaded_file is not None and analyze_button:

    st.success("PDF uploaded successfully!")

    text = extract_text_from_pdf(uploaded_file)

    with st.expander("View Extracted Resume Text"):
        st.write(text)

    if job_description:

        # Job words
        job_words = set(job_description.lower().split())

        # Resume words
        cv_words = set(text.lower().split())

        # Matching words
        matched_words = job_words.intersection(cv_words)

        # Missing words
        missing_words = job_words - cv_words

        # Score
        score = len(matched_words) / len(job_words) * 100

        st.subheader("📊 Match Score")
        st.markdown( f"## 🎯 {score:.1f}% Match")

        st.progress(score / 100)

        if score >= 80:
            st.success(f"Excellent Match: {score:.2f}%")

        elif score >= 60:
            st.warning(f"Average Match: {score:.2f}%")

        else:
            st.error(f"Low Match: {score:.2f}%")

        # Statistics
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Score", f"{score:.1f}%")

        with col2:
            st.metric("Matched", len(matched_words))

        with col3:
            st.metric("Missing", len(missing_words))

        # Matched keywords
        st.subheader("✅ Matched Keywords")

        if matched_words:
            for word in sorted(list(matched_words)):
                st.success(word)       
        else:
            st.write("No matching keywords found.")

        # Missing keywords
        st.subheader("❌ Missing Keywords")

        if missing_words:
            for word in sorted(list(missing_words)):
                st.warning(word)        
        else:
            st.write("No missing keywords.")

        # Suggestions
        st.subheader("💡 Suggestions")

        if missing_words:

            st.write(
                "Consider adding these skills if they match your experience:"
            )

            for word in sorted(list(missing_words))[:20]:
                st.write(f"• {word}")

        else:
            st.success(
                "Great! Your resume contains all detected keywords."
            )


    st.markdown("---")
    st.caption("Created with Python & Streamlit")