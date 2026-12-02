"""Roll the watchlist's release notes up into one item.

A bare "anthropics/claude-code v2.3.1" entry carries no information: the reader learns a
number changed, not what changed. So every GitHub release left after dedupe is folded into
a single roundup item whose text holds each release body, and `summarize` turns that into a
short list of the changes that actually matter (see `ROUNDUP_PROMPT`).

This runs at the end of `gather`, *after* dedupe, not in the collector. The collector looks
back three days, so a release is visible on about three consecutive runs; rolling up before
dedupe would rebuild a roundup that repeats releases already published. After dedupe only
genuinely new releases remain, and the ones already published ride along as `also` links
(`publish._item_dict`), which `pipeline.published_ids_from` reads back on later days.
"""

from __future__ import annotations

from akd.collectors.base import MAX_TEXT
from akd.dedupe import item_id
from akd.models import Item

# A release only reaches here through the watchlist, whose release URLs all carry this path.
RELEASE_MARKER = "/releases/"
RELEASES_PAGE = "https://github.com/{repo}/releases"
TITLE = "Release notes: {repos}"
# Per-release budget inside the roundup text, so a long first body cannot crowd out the rest.
PER_RELEASE_CHARS = MAX_TEXT // 2


def is_release(item: Item) -> bool:
    return item.source == "github" and RELEASE_MARKER in item.url


def repo_of(item: Item) -> str:
    """"anthropics/claude-code v2.3.1" -> "anthropics/claude-code". The collector builds the
    title as "<repo> <tag>", and a repo name never contains a space."""
    return item.title.split(" ", 1)[0]


def _label(repo: str) -> str:
    """Last path segment, for a title a human reads: "anthropics/claude-code" -> "claude-code"."""
    return repo.rsplit("/", 1)[-1]


def _body(item: Item) -> str:
    text = item.text.strip()
    if len(text) > PER_RELEASE_CHARS:
        text = text[: PER_RELEASE_CHARS - 1].rstrip() + "…"
    return f"## {item.title}\n{item.url}\n{text or '(no release notes)'}"


def rollup_releases(items: list[Item]) -> list[Item]:
    """Replace every GitHub release item with one roundup item, in place of the first of them.

    A single release is rolled up too. Most days bring only one or two, and the point is not
    merely to merge them: even alone, a release goes out under a title without a version in it
    and with the bullets saying what changed, instead of as a bare "repo v1.2.3".
    """
    releases = [i for i in items if is_release(i)]
    if not releases:
        return items

    # Newest first, so the roundup text and the title lead with the most recent release.
    releases.sort(key=lambda i: i.published_at, reverse=True)
    repos: list[str] = []
    for item in releases:
        repo = repo_of(item)
        if repo not in repos:
            repos.append(repo)

    newest = releases[0]
    roundup = Item(
        # Identity follows the newest release, so this id is already in `published_ids` on the
        # next run and cannot be published twice under a different set of parts.
        id=item_id(newest.url),
        source="github",
        title=TITLE.format(repos=", ".join(_label(r) for r in repos)),
        # The releases page of the repo with the newest release: a landing page that stays
        # valid, rather than one arbitrary release among several.
        url=RELEASES_PAGE.format(repo=repo_of(newest)),
        text="\n\n".join(_body(i) for i in releases),
        published_at=newest.published_at,
        parts=tuple(releases),
    )

    out: list[Item] = []
    for item in items:
        if not is_release(item):
            out.append(item)
        elif roundup is not None:
            out.append(roundup)
            roundup = None  # keeps the first release's position in the list
    return out
