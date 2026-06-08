# Resume Advisor

Resume Advisor is a streamlined resume review and coaching tool. Upload a PDF résumé to extract core details, get personalized advice, and collect feedback through a modern Streamlit interface.

## Features
- PDF resume parsing and extraction
- Candidate profile scoring and skill suggestions
- Role-specific course recommendations
- Feedback submission and admin analytics
- MySQL storage for user interactions and reviews
- Branded, modular package structure for maintainability

## Tech stack
- Python 3.9+
- Streamlit
- MySQL
- pandas
- Plotly
- pdfminer3
- geopy
- pyresparser

## Install and run
1. Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

3. Start the Streamlit app:

```bash
streamlit run main.py
```

4. Open the URL shown in your browser.

## Default admin access
- username: `admin`
- password: `admin@omjee`

## Project structure
- `main.py` — application entry point
- `resume_advisor/` — core modules for UI, parsing, recommendations, and database
- `uploads/` — generated resume uploads (ignored from version control)

## Notes
- The app auto-creates the `resume_advisor` MySQL database and required tables.
- Use a standard PDF resume without password protection for best results.
- `uploads/` is excluded from Git and is created on demand.

