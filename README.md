<div align="center">

#  Resume Advisor

### AI-Powered Resume Analysis, Candidate Intelligence & Career Recommendation Platform

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=24&pause=1000&center=true&vCenter=true&width=900&lines=AI-Powered+Resume+Analyzer;NLP-Based+Candidate+Profiling;Skill+Gap+Detection+Engine;Personalized+Career+Recommendations;Interactive+Analytics+Dashboard;End-to-End+Resume+Intelligence+Platform" />

<br>

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge\&logo=python\&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge\&logo=streamlit\&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge\&logo=mysql\&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge\&logo=pandas\&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge\&logo=plotly\&logoColor=white)
![spaCy](https://img.shields.io/badge/spaCy-NLP-blue?style=for-the-badge)
![NLP](https://img.shields.io/badge/NLP-Powered-success?style=for-the-badge)

<br>

![GitHub last commit](https://img.shields.io/github/last-commit/yourusername/resume-advisor?style=flat-square)
![GitHub repo size](https://img.shields.io/github/repo-size/yourusername/resume-advisor?style=flat-square)
![GitHub stars](https://img.shields.io/github/stars/yourusername/resume-advisor?style=flat-square)
![GitHub forks](https://img.shields.io/github/forks/yourusername/resume-advisor?style=flat-square)

</div>

---

##  Project Vision

Resume Advisor was built to solve one of the most common challenges faced by students and professionals:

**"How do I know whether my resume is actually good enough for the role I want?"**

Traditional resume reviews are subjective, inconsistent, and often expensive. Resume Advisor introduces a data-driven approach by combining Natural Language Processing, resume parsing, analytics, and recommendation systems into a unified platform that can automatically:

✅ Extract candidate information

✅ Analyze profile strength

✅ Detect missing skills

✅ Generate personalized recommendations

✅ Suggest learning pathways

✅ Provide actionable resume improvement insights

The result is a scalable resume intelligence platform capable of transforming static resumes into structured career insights.

---

#  System Architecture

```text
                          PDF Resume
                               │
                               ▼
                   Resume Upload Interface
                               │
                               ▼
                    Resume Processing Layer
                               │
                               ▼
                     NLP Parsing Engine
                               │
       ┌───────────────────────┼───────────────────────┐
       ▼                       ▼                       ▼
   Skills Parser         Education Parser      Experience Parser
       │                       │                       │
       └───────────────────────┼───────────────────────┘
                               ▼
                    Candidate Profiling Layer
                               │
                               ▼
                     Resume Scoring Engine
                               │
                               ▼
                      Skill Gap Detection
                               │
                               ▼
                 Recommendation Generation
                               │
                               ▼
                   Analytics & Visualization
                               │
                               ▼
                         MySQL Database
```

---

# 🛠 Technology Stack

<div align="center">

## Core Technologies

<img src="https://skillicons.dev/icons?i=python,mysql" />

## Data Processing & Analytics

<img src="https://skillicons.dev/icons?i=python" height="50"/>

Pandas • NumPy • Plotly

## NLP & Resume Intelligence

spaCy • pyresparser • pdfminer3

## Frontend & User Experience

<img src="https://skillicons.dev/icons?i=streamlit" />

Streamlit Dashboard • Interactive Visualizations

</div>

---

#  Key Features

##  Intelligent Resume Parsing

The platform automatically extracts and structures candidate information from uploaded PDF resumes.

### Extracted Information

* Full Name
* Contact Information
* Email Address
* Phone Number
* Educational Qualifications
* Work Experience
* Technical Skills
* Certifications
* Projects
* Resume Metadata

---

##  Candidate Profiling Engine

Transforms unstructured resume data into a structured candidate profile.

### Profile Dimensions

* Education Strength
* Experience Maturity
* Skill Coverage
* Technical Competency
* Career Readiness
* Professional Development Indicators

---

## Resume Quality Assessment

Evaluates resumes using multiple scoring dimensions.

### Assessment Parameters

| Parameter            | Description                           |
| -------------------- | ------------------------------------- |
| Skills Coverage      | Measures technical competency breadth |
| Resume Completeness  | Detects missing sections              |
| Education Profile    | Evaluates academic background         |
| Experience Strength  | Assesses professional experience      |
| Presentation Quality | Reviews structure and readability     |
| Content Quality      | Measures resume effectiveness         |

---

##  Skill Gap Analysis

Identifies missing competencies and opportunities for professional growth.

### Example Insights

* Missing Machine Learning fundamentals
* Limited cloud computing exposure
* Absence of relevant certifications
* Lack of project diversity
* Weak technical keyword coverage

---

##  Recommendation Engine

Generates role-specific recommendations based on detected skills and career objectives.

### Supported Domains

* Artificial Intelligence
* Machine Learning
* Data Science
* Software Engineering
* Full Stack Development
* Cloud Computing
* Cybersecurity
* Business Analytics

---

##  Analytics Dashboard

Interactive dashboards built using Plotly provide detailed candidate insights.

### Dashboard Components

* Resume Score Distribution
* Skills Analytics
* Candidate Statistics
* Recommendation Trends
* Feedback Metrics
* Platform Usage Statistics

---

##  Database Layer

MySQL powers all persistent storage requirements.

### Stored Entities

* Candidate Profiles
* Resume Metadata
* Recommendations
* Feedback Records
* User Activity
* Administrative Reports

---

#  Repository Structure

```bash
Resume-Advisor/
│
├── main.py
│
├── resume_advisor/
│   │
│   ├── parser/
│   ├── recommendation/
│   ├── scoring/
│   ├── analytics/
│   ├── dashboard/
│   ├── feedback/
│   ├── database/
│   └── utilities/
│
├── uploads/
│
├── requirements.txt
│
└── README.md
```

---

#  Installation

```bash
git clone <repository-url>

cd Resume-Advisor

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

python -m spacy download en_core_web_sm

streamlit run main.py
```

---

#  Admin Access

```text
Username : admin
Password : admin@omjee
```

---

#  Engineering Highlights

### Software Engineering

* Modular Architecture
* Separation of Concerns
* Reusable Components
* Database Abstraction Layer

### Data Engineering

* Automated Resume Processing
* Structured Data Extraction
* Persistent Data Storage

### Machine Learning & NLP

* Named Entity Recognition
* Resume Parsing
* Skill Extraction
* Candidate Profiling

### Product Design

* Interactive Dashboard
* User Feedback System
* Admin Analytics Panel
* Recommendation Framework

---

#  Future Roadmap

### Phase 1

* ATS Compatibility Scoring
* Job Description Matching
* Resume Benchmarking

### Phase 2

* LLM Resume Reviewer
* AI Resume Rewriting
* Cover Letter Generation

### Phase 3

* Recruiter Dashboard
* Resume Ranking System
* Candidate Shortlisting Engine

---

#  Author

## Omjee R. Giri

AI & Machine Learning Engineer • Data Science Enthusiast • Competitive Programmer

*"Building intelligent systems that transform unstructured information into actionable insights."*

</div>
