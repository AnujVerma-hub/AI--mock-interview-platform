import uuid
from scoring import score_answer
from prompts import generate_question,analyze_resume_jd

MAX_TIME = 60

def start_interview(resume_text,jd_text):
    profile = analyze_resume_jd(resume_text,jd_text)
    questions = generate_question("easy", profile=profile)

    interview_id = str(uuid.uuid4())
    state = {
        "profile": profile,
        "difficulty": "easy",
        "questions": [],
        "scores": [],
        "time_penalties": 0,
        "question_count": 0,
        "current_question": questions[0]
    }

    return interview_id, state


def evaluate_answer(state, answer, response_time):
    time_score = 10 if response_time <= MAX_TIME else 5
    if response_time > MAX_TIME:
        state["time_penalties"] +=1

    score = score_answer(state["current_question"], answer, time_score)

    state["scores"].append(score)

    state["question_count"] +=1

    avg = sum(state["scores"])/len(state["scores"])

    if avg > 7:
        state["difficulty"] = "hard"
    elif avg < 4:
        state["difficulty"] = "easy"

    else:
        state["difficulty"] = "medium"

    terminate = avg < 3 and state["question_count"]>= 3
    return {"terminate": terminate}

def next_question(state):
    q = generate_question(state["difficulty"],state["profile"])
    state["current_question"] = q
    state["questions"].append(q)
    return q

def final_report(state):
    avg_score = sum(state["scores"])/len(state["scores"])

    readiness = int(avg_score * 10)

    if readiness >= 80:
        label = "strong"
    elif readiness >= 50:
        label = "Average"

    else:
        label = "Needs Improvement"

    return {
        "final_score": readiness,
        "difficulty": state["difficulty"],
        "time_penalties": state["time_penalties"],
        "readiness": label
    }