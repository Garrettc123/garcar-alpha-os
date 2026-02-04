from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse
from datetime import datetime
import json

app = FastAPI(title="Garcar Alpha OS")

portfolio_data = {
    "value": 125430.67,
    "active_trades": 12,
    "pnl_24h": 3245.89,
    "trades": []
}

@app.get("/")
async def root():
    return {"status": "Garcar Alpha OS Live", "version": "1.0.0"}

@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "service": "garcar-alpha-os",
        "timestamp": datetime.utcnow().isoformat()
    }

@app.get("/api/portfolio")
async def portfolio():
    return JSONResponse({
        "portfolio_value": portfolio_data["value"],
        "active_trades": portfolio_data["active_trades"],
        "pnl_24h": portfolio_data["pnl_24h"],
        "timestamp": datetime.utcnow().isoformat()
    })

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
