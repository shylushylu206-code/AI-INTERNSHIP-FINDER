def generate_roadmap(career_goal):

    roadmap = {

        "AI Engineer": [
            "Learn Python Advanced",
            "Learn Data Structures",
            "Learn Machine Learning",
            "Learn Deep Learning",
            "Learn Generative AI",
            "Build AI Projects",
            "Apply for AI Internships"
        ],

        "Data Scientist": [
            "Learn Python",
            "Learn Statistics",
            "Learn SQL",
            "Learn Machine Learning",
            "Build Data Science Projects",
            "Apply for Internships"
        ],

        "Software Engineer": [
            "Learn DSA",
            "Learn OOP",
            "Learn DBMS",
            "Learn System Design",
            "Build Projects",
            "Practice Coding Problems"
        ]
    }

    return roadmap.get(
        career_goal,
        ["No roadmap found."]
    )