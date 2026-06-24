def evaluate_answer(answer):

    if len(answer) > 100:
        return (
            "Good detailed answer.",
            8
        )

    elif len(answer) > 50:
        return (
            "Average answer. Add more details.",
            6
        )

    else:
        return (
            "Answer is too short.",
            4
        )