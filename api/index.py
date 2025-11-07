"""
FastAPI backend for InsightAgent - Vercel serverless function
"""
import os
import sys
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, Any

# Add parent directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from insight_agent import InsightAgentEngine

app = FastAPI(title="InsightAgent API", version="1.0.0")

# CORS middleware for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize engine (lazy loading)
_engine = None


def get_engine():
    global _engine
    if _engine is None:
        provider = os.getenv("LLM_PROVIDER", "anthropic")
        _engine = InsightAgentEngine(provider=provider)
    return _engine


class AnalyzeRequest(BaseModel):
    query: str
    data_source: Dict[str, Any]


@app.get("/")
async def root():
    return {
        "service": "InsightAgent Engine",
        "version": "1.0.0",
        "status": "operational"
    }


@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.post("/api/analyze")
async def analyze(request: AnalyzeRequest):
    """
    Main endpoint for insight analysis
    """
    try:
        engine = get_engine()
        response = engine.analyze(
            query=request.query,
            data_source=request.data_source
        )
        return response.model_dump()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/demo")
async def demo():
    """
    Demo endpoint with sample data
    """
    try:
        engine = get_engine()
        response = engine.analyze(
            query="What are the trends and correlations in my marketing data?",
            data_source={
                "source_type": "csv",
                "reference": "demo_marketing_data.csv",
                "columns": ["date", "ad_spend", "revenue", "impressions", "clicks", "conversion_rate"],
                "sample_data": [
                    {"date": "2024-01-01", "ad_spend": 1000, "revenue": 5000, "impressions": 50000, "clicks": 2500, "conversion_rate": 0.05}
                ]
            }
        )
        return response.model_dump()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Vercel serverless handler
handler = app
