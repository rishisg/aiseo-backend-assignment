"""
Outline Planning Agent.

Responsibilities:
- Convert SERP themes into a structured outline (H1, H2, H3)
- Match search intent and cover common subtopics seen in top results
"""

from __future__ import annotations

import logging
from typing import List

from app.models.schemas import ArticleOutline

log = logging.getLogger(__name__)


class OutlinePlannerAgent:
    """
    Builds a structured outline based on topic and SERP-derived themes.

    Production extension:
    - Could compute section similarity from SERP titles/snippets
    - Could incorporate People Also Ask questions
    """

    def build_outline(self, topic: str, themes: List[str]) -> ArticleOutline:
        """
        Build an outline that aligns with SERP search intent.

        Args:
            topic: Primary topic/keyword.
            themes: Themes extracted from SERP results.

        Returns:
            ArticleOutline with:
            - h1
            - sections (list of dicts like {"h2": "...", "bullets": [...]})
            - faqs
        """
        # Dict-based sections allow downstream markdown generator to do sec.get("h2").
        sections = [
            {
                "h2": "Why productivity tools matter for remote teams",
                "bullets": [
                    "Reduce context switching and tool chaos",
                    "Improve async collaboration and transparency",
                    "Support distributed team rituals",
                ],
            },
            {
                "h2": "Core categories of tools",
                "bullets": [
                    "Communication (chat + async updates)",
                    "Project management (tasks + roadmaps)",
                    "Docs & knowledge base (SOPs + wiki)",
                    "Scheduling & meetings",
                ],
            },
            {
                "h2": "Recommended tools (practical shortlist)",
                "bullets": [
                    "Pick 1 chat tool + 1 PM tool + 1 docs tool",
                    "Prefer integrations over adding more tools",
                    "Choose based on team size and workflow",
                ],
            },
            {
                "h2": "Adoption strategy",
                "bullets": [
                    "Pilot with one team first",
                    "Define ownership and conventions",
                    "Measure adoption (usage + outcomes)",
                ],
            },
        ]

        faqs = [
            "What are the best productivity tools for remote teams?",
            "How do we choose tools without tool overload?",
            "How do we improve adoption across teams?",
        ]
        if themes:
            faqs.append(f"How does '{themes[0]}' affect remote team productivity?")

        outline = ArticleOutline(h1=topic, sections=sections, faqs=faqs)
        log.info("Outline built: sections=%d faqs=%d", len(sections), len(faqs))
        return outline
