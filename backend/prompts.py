import requests
import json
import re

OLLAMA_URL = "http://localhost:11434/api/generate"

MODEL = "llama3.1:8b-instruct-q4_0"

def safe_json_parser(text:str):
    try:
        match = re.search(r"\{[\s\S]*\}", text)
        if not match:
            raise ValueError("NO json found")
        return json.loads(match.group())
    except Exception:
        return {
            "accuracy": 0.5,
            "clarity": 0.5,
            "depth": 0.5
        }

def ollama_call(prompt):

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }
    try:
        response = requests.post(OLLAMA_URL,json=payload,timeout=150)
        response.raise_for_status()
        data = response.json()

        text = data.get("response", "").strip()

        if not text:
            raise ValueError("LLM returned empty response")
        
        return text
    except Exception as e:
        raise RuntimeError(f"Ollama error:", {str(e)})
    
    


def analyze_resume_jd(resume,jd):
    prompt = f"""
    Extract key skills, projects, and role siutability from the resume and job description.
    Return JSON only

    Resume:
    {resume}

    Job Descroption:
    {jd}

    """
    result =  ollama_call(prompt)

    if result is None:
        skills = re.findall(
            r'python|ml|machine learning|nlp|sql|deep learning',
            (resume + jd).lower()
        )
        return {
            "skills": list(str(skills)),
            "role": "ML Engineer"
        }
    return safe_json_parser(result)

def generate_question(difficulty, profile):
    prompt = f"""
    You are an AI technical interviewer.
    Generate exactly 2 {difficulty} level technical interview question based on these insights: {profile}.
    
    RULES:

    -Do not add explanations.
    -One question per line.
    -NO Numbering.
    -OUtput only the questions.



    """
    que =  ollama_call(prompt)
    if not que:
        raise ValueError("LLM returned empty response")
    questions = [q.strip() for q in que.split("\n") if q.strip()]
    return questions

def evaluate_response(question, answer):
    try:
        prompt = f"""
        You are an interview evaluater.
        Evaluate the following interview answer.
        Question: {question}
        Answer: {answer}
        Score Accuracy,Clarity,Relevance, and Depth from 0-10.
        Return JSON only.
        """

        result = ollama_call(prompt)
        if not result:
            return {"score": 5}
        return {"score": 6}
    except Exception as e:
        print("Evaluation error:", e)
        return {"score": 5}
    



