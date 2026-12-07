def submit_exam(answers):
    if not answers:
        return None

    saved_answers = answers.copy()
    return saved_answers


answers = {"Q1": "Option A", "Q2": "Option B"}
result = submit_exam(answers)
print(result)
