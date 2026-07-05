import os

from parser import extract_text_from_pdf
from similarity import calculate_similarity


def rank_resumes(resume_folder, job_description):

    results = []

    for file in os.listdir(resume_folder):

        if file.endswith(".pdf"):

            file_path = os.path.join(resume_folder, file)

            resume_text = extract_text_from_pdf(file_path)

            score = calculate_similarity(
                resume_text,
                job_description
            )

            results.append((file, score))

    results.sort(
        key=lambda x: x[1],
        reverse=True
    )

    return results