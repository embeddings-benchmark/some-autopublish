#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["mtebpost"]
#
# [tool.uv.sources]
# mtebpost = { path = "../../..", editable = true }
# ///
"""Evidence for the mistralai/Mistral-Multimodal-Embed-1B ("Clipstral") post. Run from
the repo root:

    uv run posts/5-posted/2026-12-15-clipstral-mveb-pareto/fetch.py

mteb#6084 registers the model (text, image, video); results#903 and results#924 submit
its MIEB and MVEB results. It has complete results on five registered benchmarks. The
post's claim is about three of them:

    on MIEB(Multilingual), MVEB(text, video, v1) and MVEB(video, v1), no model of the
    subject's size or smaller scores higher, among models that publish a size.

That is "non-dominated on active parameters", the repo's own Pareto definition
(`model_release.is_pareto`), with nothing banded: the cohort is every model with complete
task coverage on the board. Three boards, three cards (a carousel), one claim.

It is NOT on the frontier on the other two, MIEB(eng) and MIEB(lite). The post says "3 of
the 5", so those two are checked here too (`NOT_PARETO_BOARDS`) and recorded in data.json
with who beats it, rather than being left out of the evidence.

What this file checks rather than prints (asserts, so a changed board fails loudly):

- the subject has a complete aggregate on each of the three boards;
- it is non-dominated on each, by active parameters;
- it is dominated on the two it is not claimed for, so "3 of the 5" stays true.

What it records without asserting:

- peers with no published size cannot be placed on a size axis, and one that scores
  *higher* than the subject might be smaller. On the two video boards none does. On
  MIEB(Multilingual) one does (`mongodb/voyage-multimodal-3`, an API-only model), which is
  why the claim says "among models that publish a size" and the card says so;
- whether the same holds by total parameters. The leaderboard's Parameters column shows
  total, and its PARETO badge may use it;
- the ranking by mean score. The post states no rank: the leaderboard's Rank column is
  Borda, which orders MVEB(text, video, v1) differently from the mean (5th there, 4th by
  mean).
"""

import json
import pathlib
from datetime import date

from mtebpost.cards import write_card_data
from mtebpost.model_release import cohort, is_pareto, pareto_card_data, pareto_frontier

SUBJECT = "mistralai/Mistral-Multimodal-Embed-1B"
# Carousel order is filename order: the image-text board first, then the two video boards.
BOARDS = {
    "card-1-a-mieb-multilingual.html": "MIEB(Multilingual)",
    "card-1-b-text-video.html": "MVEB(text, video, v1)",
    "card-1-c-video-only.html": "MVEB(video, v1)",
}
# Complete-coverage boards the model is NOT on the frontier of. Recorded, not hidden: the
# post says "3 of the 5 benchmarks it has complete results for", so the other two are part
# of the claim and have to be checked here rather than assumed.
NOT_PARETO_BOARDS = ["MIEB(eng)", "MIEB(lite)"]
HERE = pathlib.Path(__file__).parent


def total_dominators(subject, peers):
    return [
        p for p in peers
        if p.total_params is not None and subject.total_params is not None
        and p.total_params <= subject.total_params and p.score > subject.score
    ]


def main() -> None:
    evidence: dict = {"generated": date.today().isoformat(), "subject": SUBJECT, "boards": {}}

    for card, bench in BOARDS.items():
        # text_only=False: these are video boards and several entrants declare no text
        # modality. The text filter exists to keep English-only models off a multilingual
        # text board; here it would remove genuine competition.
        coh = cohort([SUBJECT], bench, text_only=False)
        s = coh.subjects[0]
        assert s.complete, f"{bench}: {s.n_tasks}/{s.n_benchmark_tasks} tasks run"

        peers = coh.peers
        sized = [p for p in peers if p.active_params is not None]
        unsized = [p for p in peers if p.active_params is None]
        by_mean = sorted(peers + [s], key=lambda e: e.score, reverse=True)

        assert is_pareto(s, peers), f"{bench}: no longer non-dominated"
        # A model with no published size cannot be placed on the size axis, and one that
        # scores *higher* than the subject might be smaller (an API-only model has no
        # size to publish). That does not break the claim "none that publishes a size and
        # is as small or smaller scores higher", but it is the limit of it, so it is
        # counted and put on the card instead of being assumed away.
        unsized_above = [p for p in unsized if p.score >= s.score]

        smaller = [p for p in sized if p.active_params < s.active_params]
        nearest = max(smaller, key=lambda p: p.score) if smaller else None
        frontier = pareto_frontier([s] + sized)
        by_total = total_dominators(s, peers)

        print(f"\n{bench}: {len(peers) + 1} models with complete {coh.n_benchmark_tasks}-task coverage")
        print(f"  subject {s.score} at {s.active_params / 1e9:.3f}B active / "
              f"{(s.total_params or 0) / 1e9:.3f}B total; rank by mean {by_mean.index(s) + 1}")
        print(f"  placed on size axis: {len(sized) + 1}; no published size: {len(unsized)}"
              f"; of those, scoring higher: {[(p.model, p.score) for p in unsized_above] or 'none'}")
        print(f"  nearest smaller model: {nearest.model} {nearest.score} "
              f"({nearest.active_params / 1e9:.3f}B), gap {s.score - nearest.score:.2f}")
        print("  frontier:", " > ".join(f"{e.model.split('/')[-1]} {e.score}" for e in frontier))
        print(f"  by TOTAL params, dominated by: "
              f"{[(p.model, p.score) for p in by_total] or 'nothing'}")

        data = pareto_card_data(coh)
        # Scope the card must be able to state without hand-typed numbers.
        data["n_board"] = len(peers) + 1
        data["n_unplaced"] = len(unsized)
        data["n_unplaced_above"] = len(unsized_above)
        write_card_data(HERE / card, data)

        evidence["boards"][bench] = {
            "n_tasks": coh.n_benchmark_tasks,
            "n_complete": len(peers) + 1,
            "n_placed_on_size_axis": len(sized) + 1,
            "n_no_published_size": len(unsized),
            "no_published_size_scoring_higher": [
                {"model": p.model, "score": p.score} for p in unsized_above],
            "subject_score": s.score,
            "subject_active_params": s.active_params,
            "subject_total_params": s.total_params,
            "subject_rank_by_mean": by_mean.index(s) + 1,
            "non_dominated_by_active_params": True,
            "dominated_by_total_params": [p.model for p in by_total],
            "nearest_smaller": (
                {"model": nearest.model, "score": nearest.score,
                 "active_params": nearest.active_params,
                 "gap": round(s.score - nearest.score, 2)} if nearest else None
            ),
            "frontier": [e.model for e in frontier],
            "per_task": dict(sorted(coh.per_task[SUBJECT].items())),
            "cohort": [e.as_dict() for e in by_mean],
        }

    # The boards it is not on the frontier of, with who beats it, so "3 of the 5" is
    # checkable from the folder.
    evidence["not_on_frontier"] = {}
    for bench in NOT_PARETO_BOARDS:
        coh = cohort([SUBJECT], bench, text_only=False)
        s = coh.subjects[0]
        assert s.complete and not is_pareto(s, coh.peers), f"{bench}: status changed"
        evidence["not_on_frontier"][bench] = {
            "subject_score": s.score,
            "dominated_by": [
                {"model": p.model, "score": p.score, "active_params": p.active_params}
                for p in coh.peers
                if p.active_params is not None and p.active_params <= s.active_params
                and p.score > s.score
            ],
        }
        print(f"\n{bench}: NOT on the frontier ({len(evidence['not_on_frontier'][bench]['dominated_by'])} "
              "smaller-or-equal models score higher)")

    (HERE / "data.json").write_text(json.dumps(evidence, indent=2) + "\n")
    print("\nwrote data.json and each card's #card-data")


if __name__ == "__main__":
    main()
