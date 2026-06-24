import pandas as pd


def match_internships(
        resume_skills,
        file_path="data/internships.csv"
):

    df = pd.read_csv(file_path)

    recommendations = []

    for _, row in df.iterrows():

        internship_skills = [
            skill.strip()
            for skill in row["Skills"].split(",")
        ]

        matched = []

        for skill in internship_skills:

            if skill.lower() in [
                s.lower()
                for s in resume_skills
            ]:
                matched.append(skill)

        score = (
            len(matched)
            / len(internship_skills)
        ) * 100

        recommendations.append(
            {
                "Title": row["Title"],
                "Company": row["Company"],
                "Location": row["Location"],
                "Score": round(score, 2),
                "Matched Skills": ", ".join(matched)
            }
        )

    result = pd.DataFrame(
        recommendations
    )

    result = result.sort_values(
        by="Score",
        ascending=False
    )

    return result