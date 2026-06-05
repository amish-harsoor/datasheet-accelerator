import streamlit as st
import requests
import json
from pathlib import Path

st.set_page_config(page_title="Datasheet Accelerator", layout="wide")
st.title("📄 Datasheet Accelerator")
st.caption("Fast extraction + reusable mappings for engineering datasheets")

API_URL = "http://api:8000/process"

uploaded_file = st.file_uploader(
    "Upload Datasheet (PDF)", 
    type=["pdf"],
    help="Supports valve datasheets, performance tables, and sizing calculations"
)

if uploaded_file:
    if st.button("🚀 Process Datasheet", type="primary"):
        with st.spinner("Processing... This may take 10-30 seconds"):
            files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")}
            
            try:
                response = requests.post(API_URL, files=files, timeout=120)
                response.raise_for_status()
                result = response.json()
                
                st.success("Processing complete!")
                
                # Display results
                col1, col2 = st.columns([2, 1])
                
                with col1:
                    st.subheader("Extracted Data")
                    st.json(result)
                
                with col2:
                    st.subheader("Summary")
                    st.metric("Document Type", result.get("document_type", "Unknown"))
                    st.metric("Confidence", f"{result.get('confidence', 0)*100:.1f}%")
                    
                    if result.get("tag_number"):
                        st.metric("Tag Number", result["tag_number"])
                    if result.get("fluid"):
                        st.metric("Fluid", result["fluid"])
                
                # Show cases if it's a performance table
                if result.get("cases"):
                    st.subheader("Operating Cases")
                    st.dataframe(result["cases"])
                
                # Simple reuse suggestion
                st.info("💡 Similar mappings can be reused automatically in future uploads.")
                
            except Exception as e:
                st.error(f"Error processing file: {str(e)}")