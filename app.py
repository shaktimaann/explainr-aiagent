import streamlit as st
from crew.crew import get_default_crew
import os

st.set_page_config(page_title="Explainr — Multi‑Level Concept Explanation Agent", layout="wide")

st.title("Explainr — Multi‑Level Concept Explanation Agent")
st.write("Enter a concept and get three explanations: ELI5, School, College.")

with st.sidebar:
    st.header("Configuration")
    st.markdown("Set `GROQ_API_KEY` in your environment for Groq completions.")
    model = st.text_input("Groq model (optional)", value=os.getenv("GROQ_MODEL", "mixtral-8x7b"))

concept = st.text_input("Concept", value="What is recursion?", placeholder="Enter any concept")

if st.button("Explain"):
    if not concept.strip():
        st.warning("Please enter a concept to explain.")
    else:
        crew = get_default_crew()
        with st.spinner("Generating explanations — running 3 agents sequentially..."):
            try:
                results = crew.explain(concept)
            except Exception as e:
                st.error(f"Error calling LLM: {e}")
                raise

        col1, col2, col3 = st.columns(3)
        with col1:
            st.subheader("Explain Like I'm 5")
            st.write(results['eli5'].output)
            st.caption(f"Words: {results['eli5'].word_count}")
        with col2:
            st.subheader("Explain Like I'm a School Kid")
            st.write(results['intermediate'].output)
            st.caption(f"Words: {results['intermediate'].word_count}")
        with col3:
            st.subheader("Explain Like I'm a College Student")
            st.write(results['technical'].output)
            st.caption(f"Words: {results['technical'].word_count}")

        with st.expander("Show prompts sent to the agents"):
            st.write("---")
            st.markdown("**Simplifier prompt**")
            st.code(results['eli5'].prompt)
            st.markdown("**Intermediate prompt**")
            st.code(results['intermediate'].prompt)
            st.markdown("**Technical prompt**")
            st.code(results['technical'].prompt)
