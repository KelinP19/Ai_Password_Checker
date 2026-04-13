from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import zxcvbn

app = FastAPI(title="AI Password Checker API")

# Setup CORS for development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class PasswordCheckRequest(BaseModel):
    password: str

class PasswordCheckResponse(BaseModel):
    score: int  # 0 to 4
    feedback: dict
    guesses: int
    calc_time: float

@app.post("/api/check", response_model=PasswordCheckResponse)
async def check_password(request: PasswordCheckRequest):
    if not request.password:
        return PasswordCheckResponse(score=0, feedback={"warning": "", "suggestions": []}, guesses=0, calc_time=0.0)
    
    # Analyze the password using zxcvbn (machine-learning based entropy estimator)
    result = zxcvbn.zxcvbn(request.password)
    
    return PasswordCheckResponse(
        score=result.get("score", 0),
        feedback=result.get("feedback", {"warning": "", "suggestions": []}),
        guesses=result.get("guesses", 0),
        calc_time=result.get("calc_time", 0.0)
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
