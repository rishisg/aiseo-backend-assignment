"""
Pydantic data models (structured contract across the system).

Why structured models:
- The assignment asks for programmatically validatable output.
- Pydantic ensures schema correctness and clear interfaces between agents.

Important test-compatibility notes:
- Tests expect:
  - SeoMetadata.title_tag
  - ArticleResponse.article_markdown
  - Headings '## ' inside article_markdown
"""

from __future__ import annotations

from enum import Enum
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field


class ArticleRequest(BaseModel):
    """
    Input payload for article generation.

    Fields match assignment requirements:
    - topic (primary keyword)
    - target_word_count (default 1500 in assignment; we allow default 800 and can override)
    - language
    """
    topic: str = Field(..., min_length=1)
    target_word_count: int = Field(default=1500, ge=100, le=5000)
    language: str = Field(default="en")


class LinkSuggestion(BaseModel):
    """
    Internal linking opportunity.

    Required by assignment:
    - 3–5 relevant anchor texts
    - suggested target page/topic
    """
    anchor_text: str = ""
    suggested_target: str = ""
    reason: str = ""
    link_type: str = "internal"  # internal/external


class ExternalReference(BaseModel):
    """
    External reference/citation.

    Required by assignment:
    - 2–4 authoritative sources
    - context for placement
    """
    title: str = ""
    url: Optional[str] = None
    snippet: str = ""
    source: str = ""


class SeoMetadata(BaseModel):
    """
    SEO metadata output.

    Tests expect:
    - title_tag
    - meta_description
    """
    title_tag: str = ""
    meta_description: str = ""
    slug: str = ""
    canonical_url: Optional[str] = None
    tags: List[str] = Field(default_factory=list)

    # Compatibility: if some code uses .title, map it to title_tag.
    @property
    def title(self) -> str:
        return self.title_tag


class KeywordAnalysis(BaseModel):
    """
    Keyword analysis output.

    Required by assignment:
    - primary keyword
    - secondary keywords used
    """
    primary_keyword: str = ""
    secondary_keywords: List[str] = Field(default_factory=list)
    entities: List[str] = Field(default_factory=list)
    keyword_density: Dict[str, float] = Field(default_factory=dict)


class ArticleOutline(BaseModel):
    """
    Structured outline.

    Design choice:
    - sections is List[Dict[str, Any]] because some generation code
      uses dict access like sec.get("h2").
    """
    h1: str = ""
    sections: List[Dict[str, Any]] = Field(default_factory=list)
    faqs: List[str] = Field(default_factory=list)


class SeoValidationResult(BaseModel):
    """
    Validation output.

    Required by assignment:
    - validate that output meets SEO criteria
    """
    passed: bool = True
    score: float = 100.0
    issues: List[str] = Field(default_factory=list)
    warnings: List[str] = Field(default_factory=list)
    suggestions: List[str] = Field(default_factory=list)


class ArticleResponse(BaseModel):
    """
    Full output payload returned by service.

    Tests expect:
    - article_markdown
    Also includes:
    - outline, seo_metadata, keyword_analysis, validation
    - internal_links, external_references
    """
    title: str = ""
    article_markdown: str = ""
    content: str = ""  # optional compatibility alias

    outline: Optional[ArticleOutline] = None
    seo_metadata: Optional[SeoMetadata] = None
    keyword_analysis: Optional[KeywordAnalysis] = None
    validation: Optional[SeoValidationResult] = None

    internal_links: List[LinkSuggestion] = Field(default_factory=list)
    external_references: List[ExternalReference] = Field(default_factory=list)

    def model_post_init(self, __context: Any) -> None:
        """
        Keep content and article_markdown in sync for compatibility.
        """
        if self.article_markdown and not self.content:
            self.content = self.article_markdown
        if self.content and not self.article_markdown:
            self.article_markdown = self.content


class SerpItem(BaseModel):
    """
    One SERP result item.

    Assignment minimum:
    - rank
    - url
    - title
    - snippet
    """
    title: str = ""
    url: Optional[str] = None
    snippet: str = ""
    position: Optional[int] = None  # rank


class SerpResult(BaseModel):
    """
    Container for SERP results.
    """
    query: str = ""
    items: List[SerpItem] = Field(default_factory=list)
    meta: Dict[str, Any] = Field(default_factory=dict)


class JobStatus(str, Enum):
    """
    Bonus feature placeholder: job tracking status.
    """
    PENDING = "PENDING"
    RUNNING = "RUNNING"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"


class JobRecord(BaseModel):
    """
    Bonus feature placeholder: a job record for resumable workflows.
    """
    job_id: str = ""
    status: JobStatus = JobStatus.PENDING
    created_at: Optional[str] = None
    updated_at: Optional[str] = None
    result: Optional[ArticleResponse] = None
    error: Optional[str] = None
