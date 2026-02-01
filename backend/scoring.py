from prompts import evaluate_response

def score_answer(question, answer, time_score):
    evaluation = evaluate_response(question, answer)
    base = evaluation.get("score",5)

    final = (
        0.3 * base +
        0.2 * base +
        0.2 * base +
        0.2 * base +
        0.1 * time_score

    )
    return round(final,2)