# Resume Screening Agent

## Overview

This project is an AI-powered Resume Screening Agent that ranks resumes based on a given Job Description using Natural Language Processing (NLP) and Machine Learning.

## Features

- Parse PDF resumes
- Extract candidate information
- Read job descriptions
- Calculate resume-job similarity using TF-IDF and Cosine Similarity
- Rank multiple resumes
- Train a Logistic Regression model for candidate selection
- Save the trained model
- Generate ranking results

## Technologies Used

- Python
- Pandas
- Scikit-learn
- PDFPlumber
- Joblib

## Project Structure

```
Resume-Screening-Agent/
│
├── data/
│   ├── resumes/
│   ├── job_description/
│   └── dataset/
│
├── models/
│
├── output/
│
├── scripts/
│   ├── parser.py
│   ├── feature_extraction.py
│   ├── job_parser.py
│   ├── similarity.py
│   ├── ranking.py
│   ├── ml_model.py
│   └── main.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation

1. Clone the repository.
2. Create a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python scripts/main.py
```

## Output

- Resume similarity score
- Ranked resumes
- Machine learning model accuracy
- Saved model (`resume_ranking_model.pkl`)
- Ranking results (`ranking_results.txt`)

## Future Improvements

- Support DOCX resumes
- OCR support for scanned resumes
- Web interface using Flask
- Advanced skill extraction using spaCy