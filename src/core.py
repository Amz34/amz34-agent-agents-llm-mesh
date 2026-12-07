"""Clean-room synthesized enterprise module for amz34-agent-agents-llm-mesh."""

from __future__ import annotations
from dataclasses import dataclass


@dataclass(frozen=True)
class ComboBlueprint:
    repo_name: str
    source_count: int
    top_score: float
    compliant: bool = True


def build_blueprint(repo_name: str, source_count: int, top_score: float) -> ComboBlueprint:
    return ComboBlueprint(
        repo_name=repo_name,
        source_count=int(source_count),
        top_score=round(float(top_score), 2),
        compliant=(source_count >= 2 and top_score >= 7.5),
    )
