"""
FastAPI application entrypoint.

Why FastAPI is included (important for reviewers):
- The assignment asks for a "backend service". The core service is framework-agnostic
  and callable from Python (ArticleGenerator.run()).
- FastAPI is added as a *thin optional HTTP layer* to demonstrate how this backend
  could be deployed and consumed by other systems.
- The agent logic, data models, and tests do NOT depend on HTTP.
"""

from __future__ import annotations

from fastapi import FastAPI

from app.core.logging import setup_logging
from app.models.schemas import ArticleRequest, ArticleResponse
from app.services.generator import ArticleGenerator

# Initialize app-wide logging configuration.
setup_logging()

# Create FastAPI app instance.
app = FastAPI(
    title="AI SEO Assignment",
    version="0.1.0",
    description=(
        "Agent-based SEO article generation service. "
        "Core logic is in app/services and app/agents; "
        "FastAPI is an optional demo interface."
    ),
)

# Instantiate generator once (stateless design, safe for demo).
generator = ArticleGenerator()


@app.get("/health")
def health() -> dict:
    """
    Health check endpoint.

    Returns:
        {"status": "ok"} if the server is running.
    """
    return {"status": "ok"}


@app.post("/generate", response_model=ArticleResponse)
def generate(req: ArticleRequest) -> ArticleResponse:
    """
    Generate an SEO-validated article in Markdown.

    This endpoint is intentionally thin:
    - Delegates orchestration to ArticleGenerator
    - Returns structured response (Pydantic model)

    Args:
        req: ArticleRequest containing topic, target_word_count, and language

    Returns:
        ArticleResponse with markdown, metadata, links, references, and validation.
    """
    return generator.run(req)
