"""
Article Generator Service (Orchestrator).

Responsibilities:
- Compose multiple agents into a pipeline:
  SERP -> themes -> outline -> metadata/keywords -> markdown -> validation
- Return a single structured ArticleResponse

This file is the "backend service" core requested by the assignment.
FastAPI is only a thin interface on top of this.
"""

from __future__ import annotations

import logging

from app.agents.content_agent import ContentGeneratorAgent
from app.agents.outline_agent import OutlinePlannerAgent
from app.agents.serp_agent import SerpAnalyzerAgent
from app.agents.seo_validator import SEOValidatorAgent
from app.models.schemas import ArticleRequest, ArticleResponse, ExternalReference, LinkSuggestion

log = logging.getLogger(__name__)


class ArticleGenerator:
    """
    Main orchestration class.

    Production extension:
    - Add retry logic for external SERP APIs
    - Persist jobs (job_store) and allow resume (bonus)
    - Add content quality scoring and revision loop (bonus)
    """

    def __init__(self) -> None:
        self.serp_agent = SerpAnalyzerAgent()
        self.outline_agent = OutlinePlannerAgent()
        self.content_agent = ContentGeneratorAgent()
        self.validator = SEOValidatorAgent()

    def run(self, req: ArticleRequest) -> ArticleResponse:
        """
        Execute generation pipeline for a given request.

        Args:
            req: ArticleRequest with topic, target_word_count, language.

        Returns:
            ArticleResponse containing markdown, metadata, links, references, and validation.
        """
        log.info("Generation started: topic=%s word_count=%s lang=%s", req.topic, req.target_word_count, req.language)

        # 1) SERP collection
        serp = self.serp_agent.fetch_serp(req.topic)

        # 2) Theme extraction
        themes = self.serp_agent.extract_themes(serp)

        # 3) Outline generation
        outline = self.outline_agent.build_outline(req.topic, themes)

        # 4) Metadata & keyword plan
        seo_metadata = self.content_agent.generate_metadata(req.topic)
        keywords = self.content_agent.keyword_analysis(req.topic)

        # 5) Markdown article generation
        article_md = self.content_agent.generate_article_markdown(req.topic, outline, req.target_word_count)

        # 6) Linking suggestions (internal/external)
        internal_links = [
            LinkSuggestion(anchor_text="SEO keyword research tools", suggested_target="/seo-keyword-research"),
            LinkSuggestion(anchor_text="Content optimization checklist", suggested_target="/content-optimization"),
            LinkSuggestion(anchor_text="On-page SEO best practices", suggested_target="/on-page-seo"),
        ]

        external_refs = [
            ExternalReference(
                title="Remote work overview",
                url="https://en.wikipedia.org/wiki/Remote_work",
                snippet="High-level overview of remote work.",
                source="wikipedia",
            ),
            ExternalReference(
                title="Distributed work practices",
                url="https://hbr.org/",
                snippet="Industry perspectives on productivity and organizational practices.",
                source="Harvard Business Review",
            ),
        ]

        # 7) Validate output meets SEO constraints
        validation = self.validator.validate(seo_metadata.title_tag or req.topic, article_md)

        # 8) Build response
        resp = ArticleResponse(
            title=seo_metadata.title_tag or req.topic,
            article_markdown=article_md,
            outline=outline,
            seo_metadata=seo_metadata,
            keyword_analysis=keywords,
            internal_links=internal_links,
            external_references=external_refs,
            validation=validation,
        )

        log.info("Generation completed: passed=%s score=%s", resp.validation.passed if resp.validation else None,
                 resp.validation.score if resp.validation else None)
        return resp
