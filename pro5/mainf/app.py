import streamlit as st
import zipfile
import os
import tempfile
import pandas as pd
from typing import List
from dotenv import load_dotenv

from pydantic import BaseModel, Field
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

import PyPDF2
import docx

load_dotenv()

st.set_page_config(
    page_title="AI-Powered Resume Analyzer",
    layout="wide"
)

st.title("📄 AI-Powered Resume Analyzer & CSV Generator")


class ResumeSchema(BaseModel):
    full_name: str = Field(default="")
    email: str = Field(default="")
    phone: str = Field(default="")
    total_experience_years: str = Field(default="")
    primary_skills: List[str] = Field(default_factory=list)
    secondary_skills: List[str] = Field(default_factory=list)
    education: str = Field(default="")
    current_role: str = Field(default="")
    previous_companies: List[str] = Field(default_factory=list)
    linkedin: str = Field(default="")
    github_or_portfolio: str = Field(default="")
    professional_summary: str = Field(default="")

parser = PydanticOutputParser(pydantic_object=ResumeSchema)


llm = ChatGoogleGenerativeAI(model="models/gemini-2.5-flash", api_version="v1", temperature=0)

prompt = PromptTemplate(
    template="""
You are an AI resume analyzer used by HR teams.

Extract structured information from the resume text below.
Follow the schema strictly.
If a field is missing, return an empty string or empty list.
DO NOT guess or hallucinate.

{format_instructions}

Resume Text:
{resume_text}
""",
    input_variables=["resume_text"],
    partial_variables={
        "format_instructions": parser.get_format_instructions()
    },
)

chain = prompt | llm | parser


def read_pdf(file_path: str) -> str:
    text = ""
    with open(file_path, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages:
            text += page.extract_text() or ""
    return text


def read_docx(file_path: str) -> str:
    document = docx.Document(file_path)
    return "\n".join(p.text for p in document.paragraphs)


def extract_text(file_path: str) -> str:
    if file_path.lower().endswith(".pdf"):
        return read_pdf(file_path)
    elif file_path.lower().endswith(".docx"):
        return read_docx(file_path)
    return ""


def process_zip(zip_file):
    results = []

    with tempfile.TemporaryDirectory() as temp_dir:
        zip_path = os.path.join(temp_dir, "resumes.zip")

        with open(zip_path, "wb") as f:
            f.write(zip_file.read())

        with zipfile.ZipFile(zip_path, "r") as zip_ref:
            zip_ref.extractall(temp_dir)

        for root, _, files in os.walk(temp_dir):
            for file in files:
                if file.lower().endswith((".pdf", ".docx")):
                    file_path = os.path.join(root, file)
                    resume_text = extract_text(file_path)

                    if not resume_text.strip():
                        continue

                    try:
                        parsed = chain.invoke(
                            {"resume_text": resume_text}
                        )

                        row = parsed.model_dump()
                        row["resume_file"] = file
                        results.append(row)

                    except Exception as e:
                        st.warning(f"❌ Failed to process {file}: {e}")

    return results


uploaded_zip = st.file_uploader(
    "📤 Upload ZIP file containing resumes (PDF / DOCX)",
    type=["zip"]
)

if uploaded_zip:
    with st.spinner("🔍 Analyzing resumes using Gemini 2.5 Flash..."):
        data = process_zip(uploaded_zip)

    if data:
        df = pd.DataFrame(data)

        st.success(f"✅ Successfully processed {len(df)} resumes")
        st.dataframe(df, use_container_width=True)

        csv_bytes = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "📥 Download CSV",
            csv_bytes,
            file_name="resume_analysis.csv",
            mime="text/csv"
        )
    else:
        st.error("⚠️ No valid resumes found in the ZIP file.")
