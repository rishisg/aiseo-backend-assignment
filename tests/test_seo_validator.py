"""
Unit/integration-style test for the generation pipeline.

This test validates:
- The pipeline runs end-to-end without crashing
- Required output fields exist
- Markdown includes headings (SEO structure)
"""

from app.models.schemas import ArticleRequest
from app.services.generator import ArticleGenerator


def test_generation_validation_runs():
    # Arrange: create generator and request
    gen = ArticleGenerator()
    req = ArticleRequest(topic="Best productivity tools for remote teams", target_word_count=1500, language="en")

    # Act: run full pipeline
    resp = gen.run(req)

    # Assert: required fields per assignment + tests
    assert resp.seo_metadata.title_tag
    assert resp.seo_metadata.meta_description
    assert resp.validation is not None
    assert "## " in resp.article_markdown
