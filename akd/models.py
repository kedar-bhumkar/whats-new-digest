from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Literal

DIMENSIONS = ("significance", "relevance", "actionability", "novelty")


@dataclass(frozen=True)
class Item:
    id: str
    source: str
    title: str
    url: str
    text: str
    published_at: datetime
    # The items this one was rolled up from (see rollup.py). They are published as `also`
    # links, which is also how a later run knows they have already been shown.
    parts: tuple[Item, ...] = ()


@dataclass
class Scored:
    item: Item
    category: str
    scores: dict[str, float]  # keys: DIMENSIONS, each normalized 0..1
    hype_p: float
    confidence: float
    rank: float = 0.0
    low_confidence: bool = False
    also: list[Item] = field(default_factory=list)  # other items covering the same story (see group.py)


@dataclass
class Selected:
    scored: Scored
    tier: Literal["pick", "notable"]
    why: str = field(default="")
    # Short bullets for a rolled-up item: the changes worth knowing about, not every entry
    # in the changelog. Empty for ordinary items.
    points: list[str] = field(default_factory=list)
