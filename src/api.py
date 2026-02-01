from fastapi import FastAPI
from pydantic import BaseModel
from src.agent import WaterIntakeAgent
from src.database import log_intake, get_intake_history
from src.logger import log_message

app = FastAPI()
agent = WaterIntakeAgent()


class WaterIntakeRequest(BaseModel):
    user_id: str
    intake_ml: int
    
@app.post("/log_intake") # define the route for logging water intake
async def log_water_intake(request: WaterIntakeRequest):
    log_intake(request.user_id, request.intake_ml)
    analysis = agent.analyse_Intake(request.intake_ml)
    log_message(f"Logged {request.intake_ml}ml for user {request.user_id}")
    return {"message": "Water intake logged.", "analysis": analysis}


@app.get("/history/{user_id}")  # define the route for getting intake history
async def intake_history(user_id: str):
    history = get_intake_history(user_id)
    return {"user_id": user_id, "history": history}


