"""Orchestration: collect -> dedupe -> score (Jev) -> rank -> select -> summarize -> publish.

Scoring and summarizing are injected callables so client lifecycles live in the CLI and
the pipeline stays testable. A scorer error propagates: nothing is published unranked.
"""

from __future__ import annotations

import logging
from collections.abc import Callable
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from akd.collectors.base import Collector, collect_all
from akd.config import Config
from akd.dedupe import dedupe, item_id
from akd.models import DIMENSIONS, Item, Scored, Selected
from akd.publish import write_outputs
from akd.rank import rank, select
from akd.rollup import rollup_releases

log = logging.getLogger("akd.pipeline")

Scorer = Callable[[list[Item], str], list[Scored]]
Summarizer = Callable[[list[Selected], str], list[Selected]]
Grouper = Callable[[list[Scored]], list[Scored]]


def published_ids_from(doc: dict, exclude_day: date) -> set[str]:
    """Ids already published on earlier days. The day being (re)run is excluded so a
    rerun recomputes that whole day instead of losing its earlier items."""
    ids: set[str] = set()
    for day in doc.get("days", []):
        if day["date"] == exclude_day.isoformat():
            continue
        for i in day.get("picks", []) + day.get("notable", []):
            ids.add(i["id"])
            # `also` links were published too, so they must not come back as items of their
            # own. This is what stops a release already shown inside a roundup (rollup.py)
            # from reappearing while the collector's lookback window still returns it.
            ids.update(item_id(a["url"]) for a in i.get("also", []))
    return ids


def filter_fresh(items: list[Item], now: datetime, max_age_days: int) -> list[Item]:
    """Drop items older than the window. Some feeds return their whole archive."""
    cutoff = now - timedelta(days=max_age_days)
    return [i for i in items if i.published_at >= cutoff]


def gather(cfg: Config, collectors: list[Collector], published_ids: set[str], now: datetime) -> list[Item]:
    """Collect, drop stale items, dedupe, roll the release notes up into one item.

    Shared by `run` and `tune` so both see the same input. The rollup comes last: it must see
    only releases that have not been published yet (see rollup.py).
    """
    fresh = filter_fresh(collect_all(collectors), now, cfg.max_age_days)
    return rollup_releases(dedupe(fresh, published_ids))


def rank_all(scored: list[Scored], cfg: Config) -> list[Scored]:
    return rank(scored, cfg)


def drop_empty_rollups(selected: list[Selected]) -> list[Selected]:
    """A roundup whose summary produced no points is exactly the contentless version-bump
    entry the rollup exists to remove, so it is not published at all. Ordinary items keep
    the old behaviour: a failed summary still publishes, and the site falls back to the title.
    """
    out = []
    for sel in selected:
        if sel.scored.item.parts and not sel.points:
            log.warning("roll-up %s has no summary points; dropping it", sel.scored.item.url)
            continue
        out.append(sel)
    return out


def run(
    cfg: Config,
    profile: str,
    collectors: list[Collector],
    scorer: Scorer,
    summarizer: Summarizer,
    published_ids: set[str],
    day: date,
    digest_dir: Path,
    site_dir: Path,
    now: datetime | None = None,
    on_scored: Callable[[list[Scored]], None] | None = None,
    grouper: Grouper | None = None,
) -> list[Selected]:
    now = now or datetime.now(timezone.utc)
    items = gather(cfg, collectors, published_ids, now)
    log.info("%d new items after freshness filter and dedupe", len(items))
    if not items:
        return []
    ranked = rank_all(scorer(items, profile), cfg)
    if on_scored:
        on_scored(ranked)  # every scored item, selected or not, kept for debugging (spec 3.4)
    if grouper:
        try:
            ranked = grouper(ranked)
        except Exception:
            log.exception("grouping failed; publishing without it")  # an enhancement, never a reason to publish nothing
    selected = select(ranked, cfg)
    if not selected:
        log.info("nothing above the rank floor; publishing nothing")
        return []
    selected = drop_empty_rollups(summarizer(selected, profile))
    if not selected:
        log.info("nothing left after dropping empty roll-ups; publishing nothing")
        return []
    write_outputs(selected, day, digest_dir, site_dir, cfg.window_days, now)
    return selected


def format_tune(ranked: list[Scored], n: int = 20) -> str:
    """Human-readable top/bottom sample for weight tuning."""

    def line(i: int, s: Scored) -> str:
        dims = " ".join(f"{d[:3]}={s.scores[d]:.2f}" for d in DIMENSIONS)
        flag = " LOWCONF" if s.low_confidence else ""
        return f"{i:>3}. {s.rank:.3f} [{s.category}] {s.item.title[:70]} ({s.item.source}) {dims} hype={s.hype_p:.2f}{flag}"

    top = ranked[:n]
    bottom = ranked[-n:] if len(ranked) > n else []
    out = [f"TOP {len(top)} of {len(ranked)}"]
    out += [line(i, s) for i, s in enumerate(top, 1)]
    if bottom:
        out += ["", f"BOTTOM {len(bottom)}"]
        out += [line(len(ranked) - len(bottom) + i, s) for i, s in enumerate(bottom, 1)]
    return "\n".join(out)
