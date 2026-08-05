# AI Resume Screening & Job Recommendation System

## Overview

The AI Resume Screening & Job Recommendation System is a web application built using **Python** and **Flask** that analyzes a candidate's resume and recommends the most suitable job role. The application uses **Natural Language Processing (NLP)** techniques such as **TF-IDF Vectorization** and **Cosine Similarity** to compare resume content with predefined job descriptions and calculate a job match score.

The system also identifies important skills that are missing from the resume, helping candidates improve their profiles for better job opportunities.

---

## Features

* Upload resume in PDF format
* Extract text from resumes automatically
* Analyze resume using NLP
* Calculate resume-job match score
* Recommend the best matching job role
* Suggest missing skills
* Simple and user-friendly web interface
* Built using Flask

---

## Technologies Used

* Python
* Flask
* Scikit-learn
* Pandas
* PyPDF2
* HTML
* CSS
* Git

---

## Project Structure

```text
AI_Resume_Screener/
│
├── app.py
├── train_model.py
├── job_data.csv
├── model.pkl
├── requirements.txt
├── uploads/
│
└── templates/
    └── index.html
```

---

## How It Works

1. User uploads a resume in PDF format.
2. The application extracts text from the resume.
3. Resume text is converted into numerical vectors using TF-IDF.
4. Job descriptions are also converted into TF-IDF vectors.
5. Cosine Similarity compares the resume with available job roles.
6. The job role with the highest similarity score is recommended.
7. Missing skills are identified by comparing the resume content with the required skills for the recommended role.

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/AI-Resume-Screening-System.git
```

Move into the project folder:

```bash
cd AI-Resume-Screening-System
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment:

### Windows

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Train the model:

```bash
python train_model.py
```

Run the application:

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

---

## Sample Job Roles

* Data Scientist
* Data Analyst
* AI Engineer
* Web Developer
* Backend Developer

---

## Future Improvements

* Resume ranking for multiple applicants
* Support for DOCX resumes
* Skill gap visualization
* AI-generated resume improvement suggestions
* Admin dashboard
* Database integration
* User authentication
* Deployment on Render or Heroku

---

## Learning Outcomes

* Built a complete Flask web application
* Applied Natural Language Processing concepts
* Implemented TF-IDF Vectorization
* Used Cosine Similarity for recommendation
* Extracted text from PDF documents
* Worked with machine learning models using Scikit-learn
* Managed project structure using Git and GitHub

---

## Author

**Pedapati Siva Sai**

B.Tech – Computer Science and Management (AI & ML)

---

## License

This project is developed for educational and learning purposes.
