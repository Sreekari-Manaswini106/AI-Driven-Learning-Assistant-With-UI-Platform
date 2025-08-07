from dotenv import load_dotenv
load_dotenv()

import os
from fastapi import FastAPI, UploadFile
from pydantic import BaseModel
from typing import List
from ai_agent import get_response_from_ai_agent

import joblib
import pandas as pd
from io import StringIO

# ✅ Load API Keys from .env
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

# ✅ Debug prints (optional - remove later)
print("GROQ_API_KEY Loaded:", bool(GROQ_API_KEY))
print("OPENAI_API_KEY Loaded:", bool(OPENAI_API_KEY))
print("TAVILY_API_KEY Loaded:", bool(TAVILY_API_KEY))

# Load ML model
model = joblib.load("dropout_model.joblib")

# Pydantic schema for LLM agent
class RequestState(BaseModel):
    model_name: str
    model_provider: str
    system_prompt: str
    messages: List[str]
    allow_search: bool

# Allowed models
ALLOWED_MODEL_NAMES = [
    "llama3-70b-8192",
    "mixtral-8x7b-32768",
    "llama-3.3-70b-versatile",
    "gpt-4o-mini"
]

app = FastAPI(title="LangGraph AI Agent")

# ✅ LLM Agent Chat Endpoint with Error Debugging
@app.post("/chat")
def chat_endpoint(request: RequestState):
    try:
        if request.model_name not in ALLOWED_MODEL_NAMES:
            return {"error": "Invalid model name. Kindly select a valid AI model"}

        response = get_response_from_ai_agent(
            llm_id=request.model_name,
            query=request.messages,
            allow_search=request.allow_search,
            system_prompt=request.system_prompt,
            provider=request.model_provider
        )
        return {"response": response}

    except Exception as e:
        return {"error": f"Server exception: {str(e)}"}

# ✅ Dropout Risk Prediction Endpoint
@app.post("/predict_dropout")
async def predict_dropout(file: UploadFile):
    contents = await file.read()
    df = pd.read_csv(StringIO(contents.decode("utf-8")))

    required_cols = ["Quiz_Score", "Time_Spent", "Feedback_Rating"]
    if not all(col in df.columns for col in required_cols):
        return {"error": "CSV must contain: Quiz_Score, Time_Spent, Feedback_Rating"}

    X = df[required_cols]
    predictions = model.predict(X)
    df["Predicted_Dropout"] = predictions
    return df.to_dict(orient="records")

# ✅ Local Run
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=9999)
