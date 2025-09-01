import streamlit as st
from graph.langgraph_flow import build_graph
from dotenv import load_dotenv
import os

import sys, os
sys.path.append(os.path.abspath("."))

import streamlit as st

load_dotenv()

st.set_page_config(page_title="AI Explainer", layout="centered")

st.title("🧠 Educational AI Agent")
st.write("Enter a topic, and get an explanation along with a generated SVG diagram.")

user_input = st.text_input("🔎 Ask something:", placeholder="e.g., Explain types of AI with a diagram")

if st.button("🚀 Run Agent") and user_input.strip():
    with st.spinner("Thinking..."):
        graph = build_graph()
        result = graph.invoke({"input": user_input})

        st.success("✅ Done!")

        st.markdown("### 📘 Explanation:")
        st.write(result["output"])

        if "svg" in result and result["svg"]:
            st.markdown("### 🖼️ Diagram:")
            st.components.v1.html(result["svg"], height=400, scrolling=False)

            # Optional download button
            st.download_button(
                label="⬇️ Download SVG",
                data=result["svg"],
                file_name="diagram.svg",
                mime="image/svg+xml"
            )
        else:
            st.warning("No SVG diagram was returned. Try rephrasing your question.")
