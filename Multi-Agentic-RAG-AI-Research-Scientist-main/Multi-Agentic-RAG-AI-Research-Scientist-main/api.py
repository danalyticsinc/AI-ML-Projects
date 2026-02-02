"""
FastAPI backend for the Agentic RAG AI Research Scientist.
Provides REST API endpoints for research queries and monitoring.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
import uvicorn

from orchestrator import orchestrator
from config import config


# Request/Response Models
class ResearchQuery(BaseModel):
    """Request model for research queries."""
    query: str = Field(..., description="Research question to investigate")
    papers_k: Optional[int] = Field(None, description="Number of papers to retrieve")
    chunks_top_n: Optional[int] = Field(None, description="Number of chunks for retrieval")
    include_safety_check: bool = Field(True, description="Whether to run safety verification")


class ResearchResponse(BaseModel):
    """Response model for research queries."""
    query_id: str
    query: str
    response: str
    papers: List[Dict[str, Any]]
    chunks_used: int
    success: bool
    hallucination_detected: Optional[bool] = None
    citations: Optional[List[Dict[str, Any]]] = None
    metrics: Optional[Dict[str, Any]] = None
    error: Optional[str] = None


class HealthResponse(BaseModel):
    """Response model for health check."""
    status: str
    groq_configured: bool
    dev_mode: bool


class MonitoringStats(BaseModel):
    """Response model for monitoring statistics."""
    total_queries: int
    avg_latency_ms: float
    avg_papers_fetched: float
    avg_chunks_indexed: float
    hallucination_rate: float
    success_rate: float
    total_tokens_used: int


# FastAPI App
app = FastAPI(
    title="Agentic RAG AI Research Scientist",
    description="An agentic RAG system for researching and synthesizing academic papers",
    version="1.0.0"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Check API health and configuration status."""
    return HealthResponse(
        status="healthy",
        groq_configured=bool(config.GROQ_API_KEY),
        dev_mode=config.DEV_MODE
    )


@app.post("/research", response_model=ResearchResponse)
async def research(request: ResearchQuery):
    """
    Execute a research query through the Agentic RAG pipeline.
    
    This endpoint:
    1. Plans the search strategy
    2. Searches arXiv for relevant papers
    3. Downloads and chunks the PDFs
    4. Performs semantic retrieval
    5. Reranks chunks by relevance
    6. Synthesizes a comprehensive answer
    7. Verifies grounding and detects hallucinations
    """
    if not config.GROQ_API_KEY:
        raise HTTPException(
            status_code=500,
            detail="GROQ_API_KEY is not configured. Please set it in your .env file."
        )
    
    result = orchestrator.run(
        query=request.query,
        papers_k=request.papers_k,
        chunks_top_n=request.chunks_top_n,
        include_safety_check=request.include_safety_check
    )
    
    return ResearchResponse(**result)


@app.get("/monitoring/stats", response_model=MonitoringStats)
async def get_monitoring_stats():
    """Get aggregate monitoring statistics."""
    if not config.DEV_MODE:
        raise HTTPException(
            status_code=403,
            detail="Monitoring is only available in DEV_MODE"
        )
    
    stats = orchestrator.get_monitoring_stats()
    return MonitoringStats(**stats)


@app.get("/monitoring/logs")
async def get_monitoring_logs(limit: int = 20):
    """Get recent query logs."""
    if not config.DEV_MODE:
        raise HTTPException(
            status_code=403,
            detail="Monitoring is only available in DEV_MODE"
        )
    
    logs = orchestrator.get_recent_logs(limit)
    return {"logs": logs}


@app.get("/config")
async def get_config():
    """Get current configuration (non-sensitive)."""
    return {
        "fast_model": config.FAST_MODEL,
        "reasoning_model": config.REASONING_MODEL,
        "default_papers_k": config.DEFAULT_PAPERS_K,
        "default_chunks_top_n": config.DEFAULT_CHUNKS_TOP_N,
        "embedding_model": config.EMBEDDING_MODEL,
        "dev_mode": config.DEV_MODE
    }


def start_server(host: str = "0.0.0.0", port: int = 8000):
    """Start the FastAPI server."""
    uvicorn.run(app, host=host, port=port)


if __name__ == "__main__":
    start_server()
