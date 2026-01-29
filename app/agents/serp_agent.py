"""
SERP Analysis Agent.

Responsibilities:
- Fetch search results (real provider or mocked offline data)
- Extract common themes/topics from top ranking pages

Assignment guidance:
- Real SERP via SerpAPI/DataForSEO/ValueSERP is allowed
- Mock data is also allowed if structured realistically

Design choice for evaluation:
- Use deterministic offline SERP results by default (no network dependency).
- This demonstrates architecture and logic while keeping tests stable.
"""

from __future__ import annotations

import logging
from typing import List, Union

from app.models.schemas import SerpItem, SerpResult

log = logging.getLogger(__name__)


class SerpAnalyzerAgent:
    """
    SERP analyzer agent.

    In production:
    - fetch_serp() would call an external SERP provider and handle failures/retries.
    For assignment:
    - we return realistic mock data (top 3 shown; can be extended to top 10).
    """

    def fetch_serp(self, query: str) -> SerpResult:
        """
        Fetch SERP results for a query.

        Args:
            query: Topic/keyword to search.

        Returns:
            SerpResult with list of SerpItem including rank/title/snippet/url.
        """
        log.info("Fetching SERP (offline mock) for query=%s", query)

        # Realistic, structured mock items (extendable to 10 items easily).
        items = [
            SerpItem(
                position=1,
                url="https://example.com/productivity-tools",
                title=f"15 Best Productivity Tools for Remote Teams in 2025",
                snippet="Discover tools that help remote teams collaborate and deliver work efficiently...",
            ),
            SerpItem(
                position=2,
                url="https://example.com/remote-collaboration",
                title="Remote Team Collaboration: Tools and Best Practices",
                snippet="A breakdown of communication, project management, and documentation tools...",
            ),
            SerpItem(
                position=3,
                url="https://example.com/tool-stack-guide",
                title="How to Choose a Remote Work Tool Stack",
                snippet="Criteria to evaluate tools, avoid tool overload, and improve adoption...",
            ),
        ]

        return SerpResult(query=query, items=items, meta={"source": "offline-mock"})

    def extract_themes(self, serp: Union[SerpResult, List[SerpItem]]) -> List[str]:
        """
        Extract common themes/topics across SERP results.

        This informs the outline and ensures we match ranking content's search intent.

        Args:
            serp: SerpResult container or list of SerpItem.

        Returns:
            List of extracted themes (keywords/topics).
        """
        items = serp.items if isinstance(serp, SerpResult) else serp
        text = " ".join([f"{i.title} {i.snippet}" for i in items]).lower()

        themes: List[str] = []
        candidates = [
            "productivity",
            "remote teams",
            "collaboration",
            "tool stack",
            "project management",
            "async communication",
            "adoption",
            "best practices",
        ]
        for c in candidates:
            if c in text and c not in themes:
                themes.append(c)

        log.info("Extracted themes=%s", themes)
        return themes
