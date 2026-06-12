from fastapi import FastAPI
from pydantic import BaseModel
import time
from typing import Dict, List, Tuple

# 1. The Core Engine (Same logic you just tested)
class SovereignSentryEngine:
    def __init__(self, risk_threshold: float = 2.5):
        self.risk_threshold = risk_threshold
        self.threat_lexicon: Dict[str, float] = {
            "extract": 1.5, "meet me": 2.0, "address": 1.5,
            "phone number": 1.5, "whatsapp": 1.0, "discord": 1.0,
            "secret": 0.8, "dont tell": 2.0, "send pic": 2.5,
        }

    def analyze_message(self, username: str, message: str) -> Dict:
        lowered_message = message.lower()
        detected_markers = [(phrase, weight) for phrase, weight in self.threat_lexicon.items() if phrase in lowered_message]
        total_risk_score = sum(weight for _, weight in detected_markers)
        
        return {
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "username": username,
            "message": message,
            "risk_score": round(total_risk_score, 2),
            "markers_found": [m[0] for m in detected_markers],
            "action_required": total_risk_score >= self.risk_threshold
        }

# 2. Define the Incoming Data Structure
class ChatLog(BaseModel):
    username: str
    message: str

# 3. Initialize the API
app = FastAPI(title="Sovereign Sentry API", description="Real-time Behavioral Threat-Detection for Gaming Environments")
sentry = SovereignSentryEngine(risk_threshold=2.5)

# 4. Create the API Endpoint
@app.post("/analyze")
async def analyze_chat(log: ChatLog):
    """Send a chat log here to receive an instant risk assessment."""
    return sentry.analyze_message(log.username, log.message)

