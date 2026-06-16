from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import time
from typing import Dict, List, Tuple

# ... [Keep your SovereignSentryEngine class exactly the same] ...

# Initialize API
app = FastAPI(title="Sovereign Sentry API")

# The Secure Bridge (CORS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://sovereignsentrycc.framer.website"], # Locks access ONLY to your Framer site
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ... [Keep your @app.post("/analyze") endpoint exactly the same] ...

# 1. The Core Engine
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

# 2. Data Structure
class ChatLog(BaseModel):
    username: str
    message: str

# 3. Initialize API
app = FastAPI(title="Sovereign Sentry API")
sentry = SovereignSentryEngine(risk_threshold=2.5)

# 4. The Data Endpoint
@app.post("/analyze")
async def analyze_chat(log: ChatLog):
    return sentry.analyze_message(log.username, log.message)

# 5. The Command & Control Dashboard
@app.get("/", response_class=HTMLResponse)
async def c2_dashboard():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Sovereign Sentry C2</title>
        <style>
            body { background-color: #0f172a; color: #38bdf8; font-family: monospace; padding: 40px; }
            .container { max-width: 800px; margin: 0 auto; background: #1e293b; padding: 30px; border-radius: 8px; border: 1px solid #38bdf8; box-shadow: 0 0 15px rgba(56, 189, 248, 0.2); }
            h1 { border-bottom: 1px solid #38bdf8; padding-bottom: 10px; text-transform: uppercase; letter-spacing: 2px; }
            input, button { width: 100%; padding: 12px; margin: 10px 0; background: #0f172a; color: white; border: 1px solid #475569; border-radius: 4px; font-family: monospace; font-size: 16px; box-sizing: border-box; }
            button { background: #0284c7; cursor: pointer; font-weight: bold; text-transform: uppercase; transition: 0.3s; }
            button:hover { background: #0369a1; }
            #result { margin-top: 20px; padding: 15px; background: #000; border-radius: 4px; white-space: pre-wrap; font-size: 16px; line-height: 1.5; }
            .alert { color: #ef4444; font-weight: bold; }
            .clear { color: #22c55e; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Sovereign Sentry // C2 Console</h1>
            <input type="text" id="user" placeholder="Target Username" value="Shadow_Tactics">
            <input type="text" id="msg" placeholder="Intercepted Transmission..." value="Hey tell me your address, let's meet me outside the game.">
            <button onclick="runAnalysis()">Execute Behavioral Scan</button>
            <div id="result">System Online. Awaiting input...</div>
        </div>

        <script>
            async function runAnalysis() {
                const user = document.getElementById('user').value;
                const msg = document.getElementById('msg').value;
                const resultDiv = document.getElementById('result');
                resultDiv.innerHTML = "Running heuristic scan...";

                const response = await fetch('/analyze', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ username: user, message: msg })
                });
                
                const data = await response.json();
                let statusHtml = data.action_required 
                    ? `<span class="alert">⚠️ ALERT: High Risk Detected! Flags: ${data.markers_found.join(', ')}</span>`
                    : `<span class="clear">✅ Status: Clear</span>`;

                resultDiv.innerHTML = `[${data.timestamp}] User: ${data.username}\nChat: "${data.message}"\nRisk Score: ${data.risk_score} / Threshold: 2.5\n${statusHtml}`;
            }
        </script>
    </body>
    </html>
    """
