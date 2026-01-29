"""
SEO Validator Agent.

Responsibilities:
- Validate output meets basic SEO constraints
- Provide issues/warnings/suggestions
- Produce a score and pass/fail flag

Production extension:
- Add keyword placement checks (title + first paragraph)
- Add readability scoring (e.g., Flesch)
- Add revision loop (bonus requirement)
"""

from __future__ import annotations

import logging

from app.models.schemas import SeoValidationResult

log = logging.getLogger(__name__)


class SEOValidatorAgent:
    """
    Validates SEO and structural constraints.
    """

    def validate(self, title_tag: str, markdown: str) -> SeoValidationResult:
        """
        Validate basic SEO constraints.

        Constraints validated:
        - title tag exists and has reasonable length
        - article includes H2 headings ("## ")
        - content has minimum length heuristic

        Args:
            title_tag: Proposed SEO title tag.
            markdown: Article content in Markdown.

        Returns:
            SeoValidationResult containing pass/fail, score, and messages.
        """
        issues, warnings, suggestions = [], [], []

        if not title_tag or len(title_tag.strip()) < 10:
            issues.append("Title tag is too short.")

        if "## " not in (markdown or ""):
            issues.append("Missing H2 headings (##).")

        word_count = len((markdown or "").split())
        if word_count < 300:
            warnings.append("Content is short; consider expanding.")

        if len(title_tag) > 60:
            suggestions.append("Consider shortening the title tag to <= 60 characters.")

        passed = len(issues) == 0
        score = 100.0 - (40 if issues else 0) - (15 if warnings else 0) - (10 if suggestions else 0)

        result = SeoValidationResult(
            passed=passed,
            score=max(0.0, score),
            issues=issues,
            warnings=warnings,
            suggestions=suggestions,
        )
        log.info("SEO validation: passed=%s score=%.1f", result.passed, result.score)
        return result
