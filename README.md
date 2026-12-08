# SparsePrimingRepresentations

Sparse Priming Representations (SPR) is a research project focused on developing and sharing techniques
for efficiently representing complex ideas, memories, or concepts using a minimal set of keywords, phrases,
or statements. This enables language models or subject matter experts to quickly reconstruct the original
idea with minimal context. SPR aims to mimic the natural human process of recalling and recombining sparse
memory representations, thus facilitating efficient knowledge storage and retrieval.

This repository is a fork of daveshap/SparsePrimingRepresentations (the `upstream` remote; MIT licensed,
Copyright (c) 2023 David Shapiro, see `LICENSE`). On top of the upstream prompts and examples it carries
`sprtool.py`, a Python parser, validator and renderer for SPR documents, with a unittest suite in
`tests/`, a handwritten-artifact ledger in `HANDWRITTEN.md`, and catalogue notes under `docs/jira/`.
There is no build system and no package manifest (`pyproject.toml`, `setup.py`, `requirements.txt` are
all absent at HEAD); `sprtool.py` uses only the Python standard library.

## What is in the tree

| Path | What it is |
|---|---|
| `README.md` | This file. |
| `system.md` | The SPR writer (generator) system prompt, as a standalone file. |
| `unpack.md` | The SPR decompressor system prompt, as a standalone file. |
| `examples/SPR.md` | SPR describing SPR itself (8 statements). |
| `examples/HMCS.md` | SPR for the Hierarchical Memory Consolidation System (11 statements). |
| `examples/implied_cognition.md` | SPR on emergent cognitive abilities in LLMs. |
| `examples/systems_thinking.md` | SPR generated from the author's Systems Thinking book. |
| `examples/ChatGPT_convo_SPR_HMCS.md` | SPR summarising the chat conversation that produced HMCS. |
| `examples/notebooks/Gpt4SprExample.ipynb` | Example notebook showing GPT-4 producing an SPR. |
| `sprtool.py` | SPR parser, validator and renderer (rules S1-S4, see below). |
| `tests/test_sprtool.py` | unittest suite for `sprtool.py` (16 test cases). |
| `HANDWRITTEN.md` | Ledger of hand-written artifacts admitted under the DfCM contract. |
| `docs/jira/` | Survey, PR-review, migration-plan and code-alignment receipts (v26.9.19 to v26.11.17). |
| `LICENSE` | MIT License, Copyright (c) 2023 David Shapiro. |
| `__pycache__/`, `tests/__pycache__/` | Compiled bytecode that is tracked at HEAD; nothing imports it by path. |

Counts in the table come from `git ls-tree -r --name-only HEAD` (19 tracked files, 13 of them `.md`) and
`git show HEAD:tests/test_sprtool.py | grep -c 'def test_'` (16).

## sprtool: parse, validate, render

`sprtool.py` models an SPR document as markdown bullet lines (`- ` or `* `). Non-bullet lines are carried
as context and are not part of the SPR payload. The validation rules and their bounds (from the module
docstring) are:

| Rule | Meaning | Bound |
|---|---|---|
| S1 | Minimum number of bullet statements | `MIN_STATEMENTS = 3` |
| S2 | Every statement is non-empty and has enough words | `MIN_WORDS = 2` |
| S3 | Succinctness: no statement is too long | `MAX_WORDS = 20` |
| S4 | No duplicate statements (case-insensitive, whitespace-normalised) | |

The docstring notes the example corpus in `examples/` spans 8 to 54 statements and 4 to 12 words per
statement; the fences above are a generous envelope around that evidence. Exit code 0 means valid or
success, 1 means invalid or error, with diagnostics on stderr.

Commands (verified against the main() dispatcher in sprtool.py; the test runner is the one named in the
docstring of tests/test_sprtool.py):

```bash
python3 sprtool.py validate examples/SPR.md examples/HMCS.md   # one or more files
python3 sprtool.py render examples/HMCS.md                      # canonical "- " bullets to stdout
python3 sprtool.py json examples/SPR.md                         # {"statements": [...], "violations": [...]}
python3 -m unittest discover -s tests                           # run the suite
```

`tests/test_sprtool.py` asserts that the four core examples (`SPR.md`, `HMCS.md`, `implied_cognition.md`,
`systems_thinking.md`) validate clean, and covers the S1-S4 negatives, render round-trip stability and
the CLI exit codes. One test writes and removes a temporary `tests/_invalid_spr.md` while it runs.
`HANDWRITTEN.md` records `sprtool.py` and its tests as hand-written artifacts whose rule constants are
meant to be extracted into a generated "spr-format" family; until that happens they stay hand-written.

## Theory and reasoning

Sparse Priming Representation (SPR) is a memory organization technique that aims to mimic the natural
structure and recall patterns observed in human memory. The fundamental idea behind SPR is to distill
complex ideas, concepts, or knowledge into a concise, context-driven list of statements that allows
subject matter experts (SMEs) or large language models (LLMs) to reconstruct the full idea efficiently.

Human memory is known for its efficiency in storing and recalling information in a highly compressed and
contextually relevant manner. Our brains often store memories as sparse, interconnected representations
that can be quickly combined, modified, and recalled when needed. This enables us to make associations,
draw inferences, and synthesize new ideas with minimal cognitive effort.

SPR leverages this insight by focusing on reducing information to its most essential elements while
retaining the context required for accurate reconstruction. By using short, complete sentences to convey
the core aspects of an idea, SPR enables faster understanding and recall, mirroring the way our brains
handle information.

In addition to its efficiency, SPR has practical applications in various domains, such as artificial
intelligence, information management, and education. It can be utilized to improve the performance of
LLMs in handling large data volumes and optimizing memory organization. Furthermore, it can help
students and professionals alike to better understand, retain, and communicate complex concepts.

In summary, Sparse Priming Representation offers a human-like approach to memory organization and
retrieval, focusing on the most critical aspects of information while preserving the context needed for
accurate understanding and recall. By implementing SPR, we can improve the efficiency of memory systems
and create more effective learning and communication tools.

## Why SPR (the upstream author's argument)

There are only a handful of ways to "teach" LLMs, and all have limitations and strengths.

1. Initial bulk training: Ludicrously expensive
2. Finetuning: Not necessarily useful for knowledge retrieval (maybe changes in the future, doubtful)
3. Online Learning: Not sure if this is going to pan out or become commercially viable
4. In-context Learning: Presently, the only viable solution

Because of this, RAG (retrieval augmented generation) is all the rage right now. Tools like vector
databases and KGs are being used, but of course, you quickly fill up the context window with
"dumb retrieval." One of the most common questions I get is "Dave, how do you overcome context window
limitations???" The short answer is: YOU DON'T STOP WASTING YOUR TIME.

There is one asterisk there, though.

Most of the techniques out there do not make use of the best superpower that LLMs have: LATENT SPACE.
No one else seems to understand that there is one huge way that LLMs work similarly to human minds:
_associative learning_. Here's the story: I realized a long time ago that, with just a few words, you
could "prime" LLMs to think in a certain way. I did a bunch of experiments and found that you can
"prime" models to even understand complex, novel ideas that were outside its training distribution. For
instance, I "taught" the models some of my concepts, like Heuristic Imperatives, ACE Framework,
Terminal Race Condition, and a bunch of other stuff that I made up outside the training data.

These SPRs are the most token-efficient way to convey complex concepts to models for in-context learning.
What you do is compress huge blocks of information, be it company data, chat logs, specific events, or
whatever, into SPRs, and then you store the SPR in the metadata of your KG node or whatever. The SPR is
what you feed to the LLM at inference, not the raw human-readable data.

## The two prompts

Both prompts share the same MISSION framing (an SPR is a way of using language for advanced NLP, NLU and
NLG work with LLMs) and the same THEORY section (LLMs have a latent space that the right series of words
can activate, the way shorthand cues prime a human mind, and like human minds they are associative).
They differ in METHODOLOGY:

- Generator: `system.md`, "You will be given information by the USER which you are to render as an
  SPR." Its methodology is to render the input as a distilled list of succinct statements, assertions,
  associations, concepts, analogies and metaphors, capturing as much as possible with as few words as
  possible, written for a model audience rather than a human.
- Decompressor: `unpack.md`, "You will be given an SPR and your job is to fully unpack it." Its
  methodology is to talk through every aspect, impute what is missing, and use inference and reasoning
  to output the original article, document or material.

Until this rewrite the README also carried inline copies of both prompts; the inline generator copy
ended with one extra sentence, "Use complete sentences.", that `system.md` does not have. The files are
now the single copy. Use them as system prompts: paste the file contents, then supply the text to
compress (or the SPR to unpack) as the user message.

## Other resources

If you'd like a bit more on information theory, check out this video and Medium article by the upstream
author:

- Beyond Vector Search: Knowledge Management with Generative AI: https://youtu.be/YjdmYCd6y0M
- Medium: https://medium.com/@dave-shap/beyond-vector-search-knowledge-management-with-generative-ai-6c2d10b481a0

## Repository status

| Field | Value |
|---|---|
| As-of commit | `e9f174a` (`git rev-parse --short HEAD`; full `e9f174a92f0eb3bc366929cc13f1ad4474932803`) |
| Branch | `main` (tracks `origin/main`); local `exp/spr-validator` was merged in `4283aab` |
| Primary language | Python, the only source family: 315 of 315 non-excluded source lines |
| Active source lines | 315: `git ls-files '*.py' \| xargs wc -l` gives `sprtool.py` 171 + `tests/test_sprtool.py` 144 |
| Last commit date | 2026-12-05T23:03:31-08:00 (`git log -1 --format=%cI`) |
| Status word | active |
| Evidence | `e9f174a` "chore: preserve in-flight work (sweep 2026-12-05)" is three calendar days before 2026-12-08 |

History: 27 commits (`git log --format=%h | wc -l`). The upstream README was last changed in `5d3d19e`
(2023-11-07); `sprtool.py` and its tests landed in `2185f1d` and `4283aab` (2026-09-16), and
`docs/jira/v26.11.16/migration-plan.md` was committed in `39f78b7` (2026-11-16). Between 2023-11-07 and
this rewrite `README.md` was unchanged, so it did not mention `sprtool.py`, the tests or the fork.
