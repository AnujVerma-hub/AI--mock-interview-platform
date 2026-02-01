from fastapi import FastAPI, UploadFile, Form, HTTPException
from interview_engine import start_interview, next_question, evaluate_answer, final_report
import pdfplumber
from pydantic import BaseModel


app = FastAPI()
interviews = {}

class AnswerRequest(BaseModel):
    interview_id: str
    answer : str
    response_time: int


def extract_text_from_pdf(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text


@app.post("/start-interview")
async def start(resume:UploadFile,jd:str = Form(...)):
    resume_text = extract_text_from_pdf(resume.file)
    interview_id, state = start_interview(resume_text,jd)
    interviews[interview_id] = state
    return {"interview_id": interview_id,"first_question": state["current_question"]}

@app.post("/answer")
async def answer(payload:AnswerRequest):
    interview_id = payload.interview_id
    answer = payload.answer
    response_time = payload.response_time

    print("raw interview id", interview_id)
    print("current interviews", interviews)
    if interview_id not in interviews:
        raise HTTPException(
            status_code = 404,
            detail = "interview session not found. Please start interview again"
        )
    state = interviews[interview_id]
    result = evaluate_answer(state,answer, response_time)

    if result["terminate"]:
        report = final_report(state)
        return {"terminated": True, "report":report}
    question = next_question(state)

    return {"terminated": False, "next_question": question}

@app.get("/report/{interview_id}")
def report(interview_id:str):
    return final_report(interviews[interview_id])


    
