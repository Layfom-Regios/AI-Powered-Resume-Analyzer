📄 AI-Powered Resume Analyzer & CSV Generator

An AI-powered HR automation tool built using Streamlit, LangChain, and Google Gemini 2.5 Flash to convert unstructured resumes into structured, recruiter-ready data.

🚀 Features
📂 Bulk resume upload
Upload a ZIP file containing multiple resumes

📄 Multi-format support
PDF
DOCX

🧠 LLM-powered resume understanding
Uses Gemini 2.5 Flash for fast and accurate extraction

📐 Strict schema-based extraction
Enforces structured output (anti-hallucination)
Missing fields handled gracefully

📊 CSV generation
Aggregates all candidate data into a single CSV
Easy filtering and analysis for recruiters

📥 Downloadable output
One-click CSV download from the UI

⚡ Powered by Gemini 2.5 Flash (API v1)

🛠️ Tech Stack
Python
Streamlit
LangChain (Runnable architecture)
Google Gemini API
Gemini 2.5 Flash
Pydantic
Pandas
PyPDF2
python-docx
python-dotenv

⚙️ Setup Instructions
1️⃣ Clone the repository
git clone https://github.com/<your-username>/AI-Powered-Resume-Analyzer.git
cd AI-Powered-Resume-Analyzer

2️⃣ Create virtual environment
python -m venv venv
venv\Scripts\activate

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Set API key
Create a .env file in the project root:
GOOGLE_API_KEY=your_gemini_api_key_here

⚠️ Make sure .env is added to .gitignore

5️⃣ Run the app
python -m streamlit run app.py

📥 CSV Download Feature
Users can download the complete resume analysis as a .csv file for:
Resume screening
Candidate comparison
Skill-based filtering
Offline analysis
Portfolio documentation

👨‍💻 Author
Built as a learning & portfolio project to explore:
Real-world LLM applications beyond chatbots
Schema-controlled AI systems (anti-hallucination)
Document processing at scale (ZIP, PDF, DOCX)
Modern LangChain architectur
Practical HR & recruitment automation

🏆 Strong Portfolio Project
This project demonstrates:
Real-world AI automation
Bulk document processing
Schema-enforced LLM outputs
Modern LangChain usage
Secure API key management
Recruiter-focused problem solving