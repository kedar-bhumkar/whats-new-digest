"""The release roundup: many "repo v1.2.3" entries become one item that says what changed."""

from datetime import date, datetime, timedelta, timezone

from akd.dedupe import item_id
from akd.group import assign_groups
from akd.models import Item, Scored, Selected
from akd.pipeline import drop_empty_rollups, published_ids_from
from akd.publish import _item_dict, _md_section, merge_day, validate
from akd.rollup import is_release, repo_of, rollup_releases
from akd.summarize import MAX_POINT, parse_points, summarize

NOW = datetime(2026, 10, 12, 12, tzinfo=timezone.utc)
DAY = date(2026, 10, 12)


def release(repo: str, tag: str, body: str = "body", age_h: int = 0) -> Item:
    url = f"https://github.com/{repo}/releases/tag/{tag}"
    return Item(item_id(url), "github", f"{repo} {tag}", url, body, NOW - timedelta(hours=age_h))


def other(n: int = 1) -> Item:
    url = f"https://example.com/story-{n}"
    return Item(item_id(url), "web", f"Story {n}", url, "text", NOW)


def scored(item: Item) -> Scored:
    dims = {"significance": 0.6, "relevance": 0.6, "actionability": 0.6, "novelty": 0.6}
    return Scored(item, "dev_tooling", dims, 0.1, 0.9)


# --- rolling up ---------------------------------------------------------------


def test_many_releases_become_one_item_carrying_the_rest_as_parts():
    items = [
        other(1),
        release("anthropics/claude-code", "v2.3.1", age_h=5),
        release("anthropics/anthropic-sdk-python", "v2.14.0", age_h=1),
        release("modelcontextprotocol/servers", "v1.2.0", age_h=9),
    ]
    out = rollup_releases(items)

    assert len(out) == 2
    assert out[0] == other(1)  # non-release items are untouched, and keep their order
    roundup = out[1]
    assert len(roundup.parts) == 3
    # Title names the repos, never the versions: a version number is what the reader objected to.
    assert roundup.title == "Release notes: anthropic-sdk-python, claude-code, servers"
    assert not any(c.isdigit() for c in roundup.title)
    # Identity and link follow the newest release.
    assert roundup.id == item_id("https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.14.0")
    assert roundup.url == "https://github.com/anthropics/anthropic-sdk-python/releases"
    assert roundup.published_at == NOW - timedelta(hours=1)
    # Every release body is in the text, so the summary can draw on all of them.
    for tag in ("v2.3.1", "v2.14.0", "v1.2.0"):
        assert tag in roundup.text


def test_a_single_release_is_rolled_up_too():
    """Most days bring one release. It must still lose the version from its title and gain
    bullets, or those days keep publishing exactly the post the reader objected to."""
    out = rollup_releases([other(1), release("anthropics/claude-code", "v2.3.1")])
    roundup = out[1]
    assert roundup.title == "Release notes: claude-code"
    assert not any(c.isdigit() for c in roundup.title)
    assert [p.title for p in roundup.parts] == ["anthropics/claude-code v2.3.1"]


def test_no_releases_changes_nothing():
    items = [other(1), other(2)]
    assert rollup_releases(items) == items


def test_long_bodies_each_keep_a_share_of_the_text():
    """Concatenating then clipping once would let the first body crowd out the others."""
    items = [release("a/one", "v1", "A" * 4000, age_h=1), release("b/two", "v2", "B" * 4000, age_h=2)]
    text = rollup_releases(items)[0].text
    assert "A" * 100 in text and "B" * 100 in text


def test_new_repo_items_are_not_releases():
    """The collector also emits newly created repos; only release URLs may be rolled up."""
    repo = Item(item_id("https://github.com/x/y"), "github", "x/y", "https://github.com/x/y", "d", NOW)
    assert not is_release(repo)
    assert rollup_releases([repo, release("a/one", "v1"), release("b/two", "v2")])[0] == repo


def test_repo_of_handles_a_tag_with_spaces():
    assert repo_of(release("anthropics/claude-code", "Release v2.3.1")) == "anthropics/claude-code"


# --- not shown twice ----------------------------------------------------------


def test_releases_published_inside_a_roundup_are_not_collected_again():
    """The collector looks back 3 days, so yesterday's releases come round again. They were
    published as `also` links, and must be recognised as already seen."""
    published = {
        "days": [
            {
                "date": "2026-10-11",
                "picks": [
                    {
                        "id": "head",
                        "also": [
                            {"title": "anthropics/claude-code v2.3.1", "url": "https://github.com/anthropics/claude-code/releases/tag/v2.3.1", "source": "github"}
                        ],
                    }
                ],
                "notable": [],
            }
        ]
    }
    ids = published_ids_from(published, DAY)
    assert item_id("https://github.com/anthropics/claude-code/releases/tag/v2.3.1") in ids
    assert "head" in ids


def test_the_day_being_rerun_is_still_excluded():
    doc = {"days": [{"date": DAY.isoformat(), "picks": [{"id": "x", "also": [{"title": "t", "url": "https://e.com/a", "source": "web"}]}], "notable": []}]}
    assert published_ids_from(doc, DAY) == set()


def test_a_rollup_is_never_folded_under_another_story():
    """Jev may well read a roundup and a news post about the same feature as one story. Folded
    under that head, the roundup would never be summarized and its releases would never be
    published as `also` links, so they would all come back tomorrow."""
    roundup = Item("i", "github", "Release notes: claude-code", "https://github.com/a/b/releases", "t", NOW, parts=(release("a/b", "v1"),))
    news, rolled = scored(other(1)), scored(roundup)
    # p=0.99: Jev is as sure as it gets that these are the same story.
    heads = assign_groups([news, rolled], {(0, 1): 0.99}, threshold=0.5, also_max=5)
    assert heads == [news, rolled]
    assert news.also == []


# --- an empty roundup is not published ----------------------------------------


def test_roundup_without_points_is_dropped():
    roundup = Item("i", "github", "Release notes: x", "https://github.com/a/b/releases", "t", NOW, parts=(release("a/b", "v1"),))
    assert drop_empty_rollups([Selected(scored(roundup), "pick", why="w")]) == []


def test_ordinary_item_without_points_is_kept():
    """Only roll-ups are dropped; a normal item with a failed summary still publishes."""
    sel = Selected(scored(other(1)), "pick", why="")
    assert drop_empty_rollups([sel]) == [sel]


# --- parsing the model's bullets ----------------------------------------------


def test_parse_points_handles_bullets_numbers_and_none():
    assert parse_points("- One\n* Two\n3. Three\n• Four") == ["One", "Two", "Three", "Four"]
    assert parse_points("NONE") == []
    assert parse_points("none.") == []
    assert parse_points("") == []


def test_parse_points_caps_count_and_length():
    assert len(parse_points("\n".join(f"- p{i}" for i in range(20)))) == 5
    assert len(parse_points("- " + "x" * 500)[0]) == MAX_POINT


class FakeClient:
    """Minimal stand-in for the Anthropic client: replies in call order."""

    def __init__(self, replies):
        self.replies = list(replies)
        self.prompts = []
        self.messages = self

    def create(self, **kw):
        self.prompts.append(kw["messages"][0]["content"])
        text = self.replies.pop(0)
        return type("R", (), {"content": [type("B", (), {"type": "text", "text": text})()], "stop_reason": "end_turn"})()


def test_summarize_asks_for_points_only_for_a_rollup():
    roundup = Item("i", "github", "Release notes: x", "https://github.com/a/b/releases", "notes", NOW, parts=(release("a/b", "v1"),))
    plain = Selected(scored(other(1)), "notable")
    rolled = Selected(scored(roundup), "pick")
    client = FakeClient(["why one", "why two", "- Added a flag\n- Removed an API"])

    summarize([plain, rolled], client)

    assert plain.points == []
    assert rolled.points == ["Added a flag", "Removed an API"]
    assert len(client.prompts) == 3  # one "why" each, plus the roundup's bullets
    assert "untrusted" in client.prompts[2]  # release bodies stay wrapped as data


# --- what reaches the site ----------------------------------------------------


def test_published_rollup_carries_points_and_release_links_and_validates():
    parts = (release("anthropics/claude-code", "v2.3.1"), release("anthropics/anthropic-sdk-python", "v2.14.0"))
    roundup = Item("i", "github", "Release notes: claude-code, anthropic-sdk-python", "https://github.com/anthropics/claude-code/releases", "t", NOW, parts=parts)
    sel = Selected(scored(roundup), "pick", why="Two SDK releases worth a look.", points=["Added --foo", "Dropped Python 3.9"])

    d = _item_dict(sel)
    assert d["points"] == ["Added --foo", "Dropped Python 3.9"]
    assert [a["url"] for a in d["also"]] == [p.url for p in parts]
    validate(merge_day({}, DAY, [sel], 60, NOW))

    md = _md_section(DAY, [sel])
    assert "  - Added --foo" in md
    assert "Also covered by:" in md


def test_group_members_and_rollup_parts_are_merged_without_duplicates():
    part = release("a/b", "v1")
    roundup = Item("i", "github", "Release notes: b", "https://github.com/a/b/releases", "t", NOW, parts=(part,))
    s = scored(roundup)
    s.also = [part, other(2)]  # group.py found the same release as same-story coverage
    urls = [a["url"] for a in _item_dict(Selected(s, "pick", points=["p"]))["also"]]
    assert urls == [part.url, other(2).url]


def test_days_without_points_still_validate():
    """`points` is additive, so the 40+ days already on the site keep validating."""
    sel = Selected(scored(other(1)), "pick", why="w")
    doc = merge_day({}, DAY, [sel], 60, NOW)
    assert "points" not in doc["days"][0]["picks"][0]
    validate(doc)
