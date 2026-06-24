def find_skill_gap(
        resume_skills,
        job_skills
):

    missing = []

    for skill in job_skills:

        if skill.lower() not in [
            s.lower()
            for s in resume_skills
        ]:
            missing.append(skill)

    return missing