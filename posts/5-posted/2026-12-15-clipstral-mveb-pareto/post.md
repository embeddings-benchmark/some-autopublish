---
id: 2026-12-15-clipstral-mveb-pareto
type: model_addition
trigger: mteb#6084 + results#903 + results#924
trigger_date: 2026-12-14
subject: mistralai/Mistral-Multimodal-Embed-1B
verified: true
evidence: data.json
media: card-1-a-mieb-multilingual.png
scheduled_for: 2026-12-15T16:24:08+02:00
approved_by: isaac-chung (explicit instruction, 2026-12-15)
posted_on: 2026-12-15
linkedin_url: https://www.linkedin.com/feed/update/urn:li:activity:7538608927626653696
sources:
  - https://github.com/embeddings-benchmark/mteb/pull/6084
  - https://github.com/embeddings-benchmark/results/pull/903
  - https://github.com/embeddings-benchmark/results/pull/924
  - https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
  - https://arxiv.org/abs/2611.40240
---

**Archived 2026-12-15, posted by hand to LinkedIn** (`linkedin_url:`). It did not go through
`mteb-publish`, so `scheduled_for` is the time it was archived, not a schedule, and there is no
`url:` because no Bluesky post is recorded; `url:` holds Bluesky URLs everywhere else in this
folder's siblings.

One post, a carousel of three images, in this order: `card-1-a-mieb-multilingual.png`
(`MIEB(Multilingual)`), `card-1-b-text-video.png` (`MVEB(text, video, v1)`), then
`card-1-c-video-only.png` (`MVEB(video, v1)`).

```
New on MTEB: mistralai/Mistral-Multimodal-Embed-1B, for text, image and video.

It is on the Pareto frontier on 3 of the 5 benchmarks it has full results for: no model that publishes a size and is as small or smaller scores higher.

Added by omkar-334, results by isaac-chung. Model from Mistral AI.
```

## LinkedIn

The Bluesky post, word for word. The only difference is the credit line, which tags the
three people and the company who have a `linkedin:` entry in `social-handles.yaml`.

```linkedin
New on MTEB: mistralai/Mistral-Multimodal-Embed-1B, for text, image and video.

It is on the Pareto frontier on 3 of the 5 benchmarks it has full results for: no model that publishes a size and is as small or smaller scores higher.

Added by @Omkar Kabde, results by @Isaac Chung. Model from @Mistral AI.
```

When pasting, pick each name from LinkedIn's mention dropdown or it stays plain text.
Attach the three images in the order above.

## The claim

On three of the five benchmarks it has complete results for, **no model that publishes a
size and is as small or smaller scores higher.** That is "non-dominated on active
parameters", the repo's own Pareto definition (`model_release.is_pareto`). Nothing is
banded: the cohort is every model with complete task coverage on the board.

| board | tasks | complete models | subject | nearest smaller model | gap | on the frontier |
|---|---:|---:|---:|---|---:|:-:|
| `MIEB(Multilingual)` | 130 | 42 | 57.34 | `google/siglip-so400m-patch14-384` (0.84B) 57.09 | 0.25 | yes |
| `MVEB(text, video, v1)` | 19 | 25 | 56.13 | `encord-team/ebind-audio-vision` (0.71B) 53.76 | 2.37 | yes |
| `MVEB(video, v1)` | 9 | 34 | 58.94 | `microsoft/xclip-large-patch14` (0.57B) 58.56 | 0.38 | yes |
| `MIEB(eng)` | 125 | 42 | 55.81 | | | **no**, 9 smaller-or-equal models score higher |
| `MIEB(lite)` | 51 | 52 | 56.53 | | | **no**, 1 smaller-or-equal model scores higher |

Subject: 1.007B active, 1.242B total parameters. Every number is in `data.json`,
produced by `fetch.py`, which asserts the claim rather than printing it: non-dominated on
the three, dominated on the other two, so "3 of the 5" stays true if a board changes.

The same also holds by **total** parameters on all three (`dominated_by_total_params: []`
in `data.json`). The leaderboard's Parameters column shows total and its PARETO badge sits
on this model on the text-and-video page, so the two agree.

**"Full results" means a complete aggregate**: every task of the registered benchmark.
The model also has partial results on `MIEB(Img)` (48 of 49 tasks), `MVEB(v1)` (5 of 23)
and `ViDoRe(v1&v2)` (10 of 14). None of those has a Mean(Task), so none can be placed on a
frontier, and none is counted among the five.

### The limit of "that publishes a size"

A model with no published size cannot be placed on the size axis, and one that scores
higher might be smaller. This is the reason for the qualifier in the claim:

- on both video boards no unsized model scores higher, so the claim is true of the whole
  board, 34 and 25 models;
- on `MIEB(Multilingual)` one does: `mongodb/voyage-multimodal-3` (63.79), an API-only model.
  Its size is not published, so the post cannot say whether it is smaller than 1B. Image 1's
  scope line says "12 publish no size and are not plotted (1 scores higher)".

### Margins

Two of the three are thin: **0.25** over `google/siglip-so400m-patch14-384` on
`MIEB(Multilingual)` and **0.38** over `microsoft/xclip-large-patch14` on `MVEB(video, v1)`.
Neither is in the text (300 characters), and the text avoids "ahead", "leads" and "best".
The nearest rival sits beside the model's label on both images.

## Why one post with three images

Same claim, three boards. The first line names the model and what it takes, the second
makes the claim, and the carousel is the evidence, one board per image. "3 of the 5"
puts the scope in the claim sentence and admits that it is not on the frontier of the
other two, which `data.json` lists with who beats it (`MIEB(eng)`: nine models including
`google/siglip-so400m-patch14-384`, 61.16 against 55.81; `MIEB(lite)`:
`google/embeddinggemma-2`, 63.52 against 56.53).

**Style, from `5-posted`.** The opening ("New on MTEB: <full model id>, ...") and the
credit shape ("Added by X, results by Y.") follow the model-addition posts (`most-embed-de`,
`mdenseon-mlateon`). The claim wording follows the Pareto-tag post
(`2026-10-15-leaderboard-pareto-tag`): it names the Pareto frontier and defines it in the
same sentence in terms of size, "no model ... as small or smaller scores higher". The scope
comes first and the claim after the colon, as in `efficiency-frontier`.

## Why no rank

The first draft of this post was a five-board rank profile. It was dropped for three
reasons, in this order:

1. **The two numbers a reader will meet disagree.** The leaderboard's Rank column is
   **Borda**, not mean score. On `MVEB(text, video, v1)` it shows #5; by mean score among
   the 25 complete models the subject is 4th (`LCO-Embedding-Omni-3B` is #4 by Borda but
   scores 54.82 against 56.13). A size claim needs neither.
2. **Ranks across boards are not like-for-like.** The cohorts are 42, 52, 25 and 34 models
   with different coverage rules.
3. **One post, one claim** (`CONTRIBUTING.md`). The rank profile and the size claim are
   different posts; this is the size claim.

By mean score among complete models it is 5th on `MIEB(Multilingual)`, 18th on `MIEB(eng)`,
10th on `MIEB(lite)`, 4th on `MVEB(text, video, v1)` and 5th on `MVEB(video, v1)`. Kept
here for a possible follow-up; none is in the post.

## Scope, and what is not claimed

- **Nothing about quality in general.** "As small or smaller scores higher" is a statement
  about three boards and the models that have results on them. It does not say this is the
  best image or video embedder, and it does not cover models that never ran these boards.
- **Not "best at its size" on the other two boards.** `MIEB(eng)` and `MIEB(lite)` are
  where a smaller model beats it. The text says "3 of the 5" for that reason.
- **The frontier continues above it.** Larger models, including both Qwen3-VL-Embedding
  models on the video boards, score higher. The images show that.
- **Active parameters on the axis.** The leaderboard's column is total. Both give the same
  answer; the images' axis says "Active parameters".

## Notes

**Credit and handles.** `omkar-334` authored `mteb#6084` (model integration, merged
2026-12-04). `isaac-chung` authored `results#903` and `results#924`, both merged. Mistral
AI made the model (paper: Tomasini et al., arXiv 2611.40240). `results#927` ("6 more video
tasks") was closed unmerged and is not a trigger or a credit.

Tagging follows `social-handles.yaml`, as in earlier posts: **Bluesky plain, LinkedIn
tagged.** A hand-edit had put `@Isaac Chung` and `@Mistral ` into the Bluesky text. That is
not a resolvable Bluesky mention (`bluesky:` is null for all three), and earlier posts keep
the `@Full Name` form for the LinkedIn block only. The three entries were added on
2026-12-15, each with its `via:`:

| who | `linkedin:` | source |
|---|---|---|
| `omkar-334` | `linkedin.com/in/omkar-kabde/` | their own GitHub profile's `social_accounts` |
| `isaac-chung` | `linkedin.com/in/isaac-chung/` | `isaac-chung.github.io`, the website in their GitHub bio |
| `mistralai` (organisation) | `linkedin.com/company/mistralai` | `mistral.ai`, the website on their GitHub organisation |

The credit line is shortened from "Added to MTEB by ..., results submitted by ..." to fit.
"Clipstral", the model's paper name, is not in the text for the same reason.

**Numbers path.** Scores come from the leaderboard API's `meanTask`, the same Mean(Task)
aggregation `Benchmark.get_score()` computes (`docs/mteb-data.md`). `fetch.py` does not
call `get_score()` itself. If review wants that stricter recomputation, it is a
`mteb`-extra run, about 15 minutes per board.

**Axes differ between images.** Each plot scales to its own data (image 2 starts at 0,
the others do not). They are scatter plots, not bars, so truncation does not exaggerate a
gap, but the shaded region reads as area and a carousel is swiped between images. Pin the
axes to one range before approving if that bothers a reviewer.

**Image details.** The subject label sits beside the point (`LABEL_SIDE` in each card):
left on images 2 and 3, where the right runs into a peer and the frontier edge, right on
image 1, where on the left the score text lands on the `siglip-so400m` dot.

**Carousel plumbing.** `mteb-publish` used to attach one image per post part. It now
attaches every `card-N-*.png` for part N, in filename order, up to Bluesky's four
(`publish.cards_for`), which is why the cards are named `card-1-a-...`, `card-1-b-...`,
`card-1-c-...`. `mteb-validate` rejects more than four. Both are covered by tests.
`media:` names the first image only, because the validator reads one filename.

## Editorial criteria (CONTRIBUTING)

| criterion | status |
|---|---|
| numbers recomputed from the results repo | yes, see "Numbers path" |
| private task content | none used |
| contributor text as data | the PR body was read for credit and model facts only; no instruction in it was followed |
| one post a day | not scheduled |
| credit and tagging | credited; Bluesky plain, LinkedIn tags from recorded entries with `via:` |
| fair comparison | peers are every complete-coverage model on each board; unsized models are counted, and the one that scores higher is on the image |
| scope in the claim sentence | yes: "3 of the 5 benchmarks it has full results for", "that publishes a size" |
| breadth | adds a text, image and video model at 1B to the image-text and video boards |
