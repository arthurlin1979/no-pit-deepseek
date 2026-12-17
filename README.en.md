# No-Pit: DeepSeek V4.1 Flash + Maya-DS

[中文版](README.md)

![House cat](assets/cat.jpg)

Check date: 2026-11-26

Field notes for running DeepSeek V4.1 Flash on Maya-DS: parameters, patches, and measurements on an RTX PRO 6000. No engine-switching operations included.

This repo covers version pinning, install, acceptance, output contract, cache, and speed. Numbers come from local reports and engine logs, partly organized with AI help.

## Why this repo exists

Honestly, Qwen3.8 is fast and solid for everyday work. But when the task gets complex or needs something genuinely new, it tends to get stuck going in circles. That is when a bigger model has to step in: DeepSeek.

The 2.5 class is already strong enough that benchmarks mostly pass. Small leftover errors usually get filtered out in a real agent loop, but a light repair pass keeps output stable.

What DeepSeek adds over Qwen3.8 is not scoreboard points — it is creativity and reasoning you cannot measure with benchmarks. An RTX 6000 runs it a bit slowly, and even a 5090 feels the pain, but some problems leave no alternative. With the hosted DeepSeek acting up lately, a local setup that reproduces 99% of it matters a lot.

On the technical side: DeepSeek V4.1 Flash runs on Maya-DS, but the defaults target generic setups — JSON wrapped in fences, slow long-context refetch, oversized thinking budget, updates wiping custom keys. This repo keeps the patches and settings behind an 88/89 acceptance run. Only v1.1.80 behavior is guaranteed.

## Upstream

* Engine: [mw00/project-maya](https://github.com/mw00/project-maya) (v1.1.80, commit `1d0f8c5`)
* Model: [peasantsmith/DeepSeek-V4.1-Flash-1017-Maya-GGUF](https://huggingface.co/peasantsmith/DeepSeek-V4.1-Flash-1017-Maya-GGUF) (rev `c33d87b8`)
* This repo is an independent collection, not a GitHub fork; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for the license chain.

## Start here

- [Entry for AI agents](AGENTS.md)
- [Quick Start](QUICKSTART.md)
- [Pitfall checklist](PITFALLS.md): DS-001 and up, index only
- [Records index](catalogue/INDEX.md)
- [Measured speed](catalogue/speed.md)
- [Change blocks](BLOCKS.md)
- [Sources](SOURCES.md)
- [Third-party notices](THIRD_PARTY_NOTICES.md)
- [v1.1.80 notes](v1.1.80/RELEASE.en.md)
- [v1.7 notes (1214＋oMLX addendum)](v1.7/RELEASE.md)
- [v1.7 oMLX settings template](v1.7/omlx/ds1214-oq25h-settings.example.json)

## Core table

| Item | Value (2026-11-26) |
|---|---|
| Engine | Maya v1.1.80, `maya-ds4`, `--parallel 4` |
| Model | DeepSeek-V4.1-Flash Maya-S, context 262144 |
| 89-task | 88/89 (89/89 with fair harness) |
| Decode | Median about 70 tok/s clean; lower with contention |
| 250K refetch | About 0.21s after switching conversations |

## Known limits

- Immediate resend of the same prompt does not hit slots; this is engine semantics.
- Abliteration costs about 5% decode; disable per request if needed.
- Idle RAM does not speed decode; use it for conversation slots.


## Contract v1–v1.6 (verified live 2026-12-11, 5092 Maya-S 1.2.11 + 524288)

Protocol tax found by raw 100-task runs (no-pit-llm-test-100), fixed one rule at a time, injected into `serve/ds41_encoding.py` (anchor: effort line + render_tools join), verified by check scripts:

| Version | New rules | Verified flips |
|---|---|---|
| v1 | verbatim identifiers, check-before-act, JSON-only, no-markdown, one tool call per turn | V2-Q022, EXT-026/027/028 |
| v1.1 | verbatim anti-examples, pending-list semantics | EXT-021, EXT-036; v0.1 ability 89/89 |
| v1.2 | whitespace-exact copy, recompute once, call checklist, complete code | FMT-002, R3T-02 |
| v1.3 | verbatim argument values, named repeated reads | HTOL-010 |
| v1.4 | plan-first, request wording over tool internals, explicit-repeat exception | R5T-05 (5-call chain) |
| v1.5 | answer from the task not the tool envelope, indexed repeated reads | R8T-06 |
| v1.6 | number repeated reads before picking | R8T-01 NOT fixed (model lacks positional tracking; recorded as known limitation) |

Scoreboard: v0.1 raw 83 -> 102/105 (ability 87, code 10, speed 5; remaining: flaky EXT-048, flaky V2-Q022, known-limit R8T-01). v1.2 raw 52 -> 64/100 + contract flips. Remaining: 3 image questions (vision resolution ceiling), deep tool water, R2C-01/R9C-02.

## License

MIT, see [LICENSE](LICENSE).

## Scope

- Historical record; not a live guarantee. v1.7 adds the 1214＋oMLX addendum (2026-12-16).
- Out of scope: private logs, absolute home paths; v1.7 is the first non-Maya engine admitted, by maintainer decision.

## Limits

- Sources guide verification; not every entry is an upstream bug.
- Full live flow not re-run.

## The no-pit family

Sibling "no-pit" open-source repos, cross-linked from every homepage:

| Repo | What it covers |
|---|---|
| [no-pit-llm-test-100](https://github.com/arthurlin1979/no-pit-llm-test-100) | LLM agent exam: hard v1.3 (100 items) + easy v0.1 (105 items), scorer and benchmark reports |
| [no-pit-qwen38](https://github.com/arthurlin1979/no-pit-qwen38) | Qwen3.8 output templates (chat template) |
| [no-pit-qwen4](https://github.com/arthurlin1979/no-pit-qwen4) | Qwen4-35B-A3B output-discipline contract (encoder injection + tool discipline) |
| [no-pit-glm](https://github.com/arthurlin1979/no-pit-glm) | GLM-5.3-Flash three-layer defense (output discipline + OpenAI-compatible proxy) |
| [no-pit-deepseek](https://github.com/arthurlin1979/no-pit-deepseek) (this repo) | DeepSeek V4.1 Flash / Maya-DS output contract, slots cache and reapply scripts |
| [no-pit-google-workspace](https://github.com/arthurlin1979/no-pit-google-workspace) | Google Workspace integration field guide for AI agents |
