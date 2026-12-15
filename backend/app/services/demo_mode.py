"""Demo Mode / Zen Mode: scope every content-bearing endpoint by one category.

Zen Mode is the inverse of Demo Mode: it hides the "AI and Software" category and
shows everything else. The two are mutually exclusive (Demo wins if both headers
arrive). Everywhere below, `demo` is the active mode: "demo", "zen" or None, so
existing truthiness checks mean "some scope is active".

Demo Mode is a per-browser toggle in the frontend's settings menu. While it's
on, the frontend's fetch wrapper sends `X-Demo-Mode: 1` on every API call, and
each router that reads content items takes the `DemoMode` dependency and ANDs
`demo_filters()` into its query, so the whole site (timeline, search, predictions,
topic flow, embeddings, subscriptions, analytics) only ever shows the work-safe
"AI and Software" category (content_classifier.DEMO_CATEGORY_SLUG).

No Video Mode (`X-No-Video: 1`) is independent of the two and combines with
either: it hides every `type: "video"` item (YouTube and Corridor). The frontend
turns it on by default on phones and tablets. A combined mode is encoded in the
same string, e.g. "demo+novideo" or just "novideo", so `demo` stays hashable for
cache keys and truthy whenever any scope is active.

It's a presentation filter, not access control: the header is trivially
settable, and the perimeter is nginx basic-auth as for the rest of the API.
"""

from collections import Counter
from typing import Annotated, Any

from fastapi import Depends, Header

from backend.app.services.content_classifier import demo_category_label


NO_VIDEO = "novideo"


def _demo_mode(
    x_demo_mode: Annotated[str | None, Header()] = None,
    x_zen_mode: Annotated[str | None, Header()] = None,
    x_no_video: Annotated[str | None, Header()] = None,
) -> str | None:
    parts = []
    if x_demo_mode == "1":
        parts.append("demo")
    elif x_zen_mode == "1":
        parts.append("zen")
    if x_no_video == "1":
        parts.append(NO_VIDEO)
    return "+".join(parts) or None


DemoMode = Annotated[str | None, Depends(_demo_mode)]


def _modes(demo: str | None) -> set[str]:
    return set(demo.split("+")) if demo else set()


async def demo_filters(demo: str | None) -> list[dict[str, Any]]:
    """The ES filter clauses for the active scope, for splatting into a bool
    `filter` array; empty when no scope is on."""
    modes = _modes(demo)
    clauses: list[dict[str, Any]] = []
    if "demo" in modes or "zen" in modes:
        clause = {"term": {"category": await demo_category_label()}}
        clauses.append({"bool": {"must_not": [clause]}} if "zen" in modes else clause)
    if NO_VIDEO in modes:
        clauses.append({"bool": {"must_not": [{"term": {"type": "video"}}]}})
    return clauses


# A clustering run spans the whole corpus, and a cluster's label (top terms) describes
# all of its members. A cluster that is mostly out of scope would leak an off-topic
# label through a few stray in-scope items, so under Demo Mode a cluster is kept
# only if at least this share of its members are in scope; the rest of its in-scope
# points are shown as unclustered.
DEMO_CLUSTER_MIN_SHARE = 0.5


def demo_cluster_sizes(run_clusters: list[dict[str, Any]], in_scope: dict[str, int]) -> dict[str, int]:
    """Demo Mode: {cluster_id: in-scope size} for the clusters to keep, given the
    run's cluster docs and the in-scope item count per cluster_id."""
    full_size = {c["id"]: int(c.get("size", 0)) for c in run_clusters}
    return {
        cid: n for cid, n in in_scope.items()
        if n >= DEMO_CLUSTER_MIN_SHARE * max(full_size.get(cid, n), 1)
    }


def count_by_cluster(cluster_ids: list[str | None]) -> dict[str, int]:
    return dict(Counter(cid for cid in cluster_ids if cid))


async def in_demo_scope(demo: str | None, source: dict[str, Any]) -> bool:
    """Whether an already-fetched content item may be shown under the active scope."""
    modes = _modes(demo)
    if NO_VIDEO in modes and source.get("type") == "video":
        return False
    if "demo" in modes or "zen" in modes:
        is_demo_category = source.get("category") == await demo_category_label()
        return is_demo_category if "demo" in modes else not is_demo_category
    return True
