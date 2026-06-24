def recommend_courses(
        missing_skills
):

    recommendations = {}

    for skill in missing_skills:

        recommendations[skill] = (
            f"Learn {skill} from YouTube, Coursera, or Udemy."
        )

    return recommendations