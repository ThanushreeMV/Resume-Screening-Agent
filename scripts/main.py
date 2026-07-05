from parser import extract_text_from_pdf
from feature_extraction import extract_name, extract_skills
from job_parser import read_job_description
from similarity import calculate_similarity
from ranking import rank_resumes
from ml_model import train_model

file_path = "data/resumes/Thanu_Resume.pdf"

resume_text = extract_text_from_pdf(file_path)

name = extract_name(resume_text)
skills = extract_skills(resume_text)

print("========== Candidate Details ==========")
print("Name :", name)
print("Skills :", skills)

job_description = read_job_description(
    "data/job_description/python_developer.txt"
)

print("\n========== Job Description ==========\n")
print(job_description)

results = rank_resumes(
    "data/resumes",
    job_description
)

print("\n========== Resume Ranking ==========\n")

for rank, (resume, score) in enumerate(results, start=1):

    print(f"{rank}. {resume}")
    print(f"   Score : {score:.2f}%\n")
with open("output/ranking_results.txt", "w") as file:

    file.write("Resume Ranking Results\n")
    file.write("======================\n\n")

    for rank, (resume, score) in enumerate(results, start=1):

        file.write(f"{rank}. {resume}\n")
        file.write(f"Score : {score:.2f}%\n\n")

    model, accuracy = train_model()

print("\n========== Machine Learning ==========")
print(f"Model Accuracy : {accuracy*100:.2f}%")