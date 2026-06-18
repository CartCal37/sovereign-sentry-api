import json
import hashlib
import time
from typing import List, Dict, Any, Optional
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse, PlainTextResponse, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# Initialize the FastAPI Application
app = FastAPI(
    title="Sovereign Sentry C2",
    description="Command & Control Dashboard for Sovereign Sentry Proactive Victim Prevention System",
    version="1.0.0"
)

# --- SECURITY CLEARANCE (CORS) ---
# This allows your Framer website to fetch data from this Render server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://sovereignsentrycc.framer.website", "*"], # The * allows local testing too
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# ---------------------------------------------------------
# ROOT ENDPOINT (The Command & Control Dashboard UI)
# ---------------------------------------------------------
@app.get("/", response_class=HTMLResponse)
async def read_root():
    """
    Serves the initial HTML response to verify the backend is online
    and ready to connect to Framer.
    """
    html_content = """
    <!DOCTYPE html>
    <html>
        <head>
            <title>Sovereign Sentry C2 - Backend</title>
            <style>
                body { background-color: #050505; color: #00ffcc; font-family: monospace; padding: 40px; }
                h1 { color: #ff003c; border-bottom: 1px solid #333; padding-bottom: 10px; }
                .status { padding: 15px; border: 1px solid #00ffcc; background-color: #002211; display: inline-block; }
            </style>
        </head>
        <body>
            <h1>Sovereign Sentry - System Backend</h1>
            <div class="status">
                <strong>STATUS: ONLINE & LISTENING</strong>
            </div>
            <p>API routing established. Awaiting frontend connections from Framer and webhook payloads from Whop.</p>
        </body>
    </html>
    """
    return html_content

# ---------------------------------------------------------
# HEALTH CHECK ENDPOINT (For Render to monitor uptime)
# ---------------------------------------------------------
@app.get("/health")
async def health_check():
    """Simple endpoint to verify the server hasn't crashed."""
    return {
        "status": "operational",
        "timestamp": time.time(),
        "service": "Sovereign Sentry Core"
    }

# ---------------------------------------------------------
# WHOP WEBHOOK LISTENER (Handles Subscriptions/Payments)
# ---------------------------------------------------------
@app.post("/webhook/whop")
async def whop_webhook(request: Request):
    """
    Listens for events from the Whop payment gateway
    (e.g., membership.went_valid, payment.succeeded)
    """
    try:
        payload = await request.json()
        
        # Log the incoming payload from Whop to the Render console
        print(f"[WHOP EVENT RECEIVED]: {json.dumps(payload)}")
        
        # Here is where you will add logic to provision users
        # based on payload['event'] == 'membership.went_valid'
        
        return {"status": "success", "message": "Webhook processed successfully"}
        
    except Exception as e:
        print(f"[WEBHOOK ERROR]: {str(e)}")
        raise HTTPException(status_code=400, detail="Error processing webhook payload")

# ---------------------------------------------------------
# LOCAL EXECUTION BLOCK
# ---------------------------------------------------------
# ---------------------------------------------------------
# C2 DASHBOARD DATA ENDPOINT (Framer will pull from here)
# ---------------------------------------------------------
@app.get("/api/dashboard")
async def get_dashboard_data():
    """Feeds live threat intel to the Framer frontend."""
    return {
        "status": "SECURE",
        "threat_level": "LOW",
        "active_monitors": 1,
        "blocked_connections": 14,
        "recent_alerts": [
            {"time": "10:14 AM", "type": "Age Probing", "platform": "Roblox", "action": "Flagged"},
            {"time": "09:22 AM", "type": "Platform Migration Request", "platform": "Discord", "action": "Blocked"}
        ]
    }if __name__ == "__main__":
    import uvicorn
    # This allows you to run the app locally by typing `python api.py`
    uvicorn.run("api:app", host="0.0.0.0", port=10000, reload=True)
