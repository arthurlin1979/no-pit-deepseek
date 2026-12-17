# No-Pit: DeepSeek V4.1 Flash (Maya-DS + 1214 Mac oMLX)

[中文版](README.md)

![House cat](assets/cat.jpg)

Check date: 2026-12-18 (Maya-DS history 2026-11-26; v1.7 1214＋oMLX addendum 2026-12-16; 12/17–18 incident and loop clarification)

Field notes for running DeepSeek V4.1 Flash: Maya-DS on an RTX PRO 6000, and 1214 oQ2.5h on a 512G Mac Studio with oMLX — parameters, patches, output contracts, and measurements.

This repo covers version pinning, install, acceptance, output contract, cache, and speed. Numbers come from local reports and engine logs, partly organized with AI help.

## Homepage at a glance (2026-12-18)

| Topic | Current takeaway |
|---|---|
| 1214 quality and loops | Original template on hard v1.3: 70/100 (20 turn-limit loops) → v1.8 template **94/100** (0 turn-limit); easy v0.1 99→**104/105**. Lower quants (Q1/Q2) are outside this repo's verified scope |
| 1214 speed / memory | Short-prompt TTFT about 0.06–0.27s, TG about 41 tok/s; model memory about 214GiB, hot cache cap 64GB |
| 1214 oMLX incident | Killed by macOS jetsam on 2026-12-17, recovered; `memory_guard_tier=custom 360GiB` and watchdog still pending |
| Maya-DS 1017 baseline | 88/89 on 89 tasks (89/89 with fair harness); median decode about 70 tok/s; v1.1.80 contract and patches retained |
| Latest reports | 12/16 v1.8 four-grid; 12/17 5094 Maya 1214 download; 12/18 oMLX jetsam recovery and crash-prevention review |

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
- [v1.1.80 notes](old/v1.1.80/RELEASE.en.md) (Maya-DS 1017 baseline, now under `old/`)
- [v1.7 notes (1214＋oMLX addendum)](v1.7/RELEASE.md)
- [v1.7 oMLX settings template](v1.7/omlx/ds1214-oq25h-settings.example.json)
- [v1.8 notes](v1.8/RELEASE.md): v1.6 contract + 7 oMLX field rules (15-question subset retest and budget test)
- [v1.8 contract](v1.8/contract_v18.txt) / [tool contract](v1.8/tool_v18.txt)
- [Legacy contracts v1–v1.6](old/README.md): historical versions now live under `old/` (`old/v1.6` is still the base read by v1.7/v1.8)
- [Field reports](reports/): 1214 tuning, oMLX encoder install, 100-task before/after, v1.8 four-grid full runs (raw JSON in `v1.8/results/`)
- [1214 oMLX crash and recovery](reports/2026-12-18-omlx-jetsam-recovery.md): 2026-12-17 jetsam evidence, hot cache 160GB→64GB, recovery and verification
- [1214 crash-prevention review](reports/2026-12-18-omlx-deepseek-crash-prevention.md): `memory_guard_tier=aggressive` risk, `custom 360GiB` and watchdog design (not applied yet)
- [5094 Maya 1214 download](reports/2026-12-17-maya-ds1214-5094-download.md): Maya-XS (283.3GB) and UD-IQ2_XXS (with Q6_K Engram) downloaded, not calibrated or started yet

## Core table

| Item | Value (2026-11-26) |
|---|---|
| Engine | Maya v1.1.80, `maya-ds4`, `--parallel 4` |
| Model | DeepSeek-V4.1-Flash Maya-S, context 262144 |
| 89-task | 88/89 (89/89 with fair harness) |
| Decode | Median about 70 tok/s clean; lower with contention |
| 250K refetch | About 0.21s after switching conversations |

## DeepSeek 1214 on Mac oMLX (2026-12-16 to 12-18)

| Item | Value (checked 2026-12-18) |
|---|---|
| Model | Jundot `DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp` (422G) |
| Engine | oMLX 0.8.6rc2; KV4 / MTP8 / 512K / engram SSD / thinking budget 2048 / `reasoning_effort low` |
| Four-grid (v1.3 / v0.1) | Original template 70/100, 99/105 → v1.8 template **94/100, 104/105** |
| Tool turn-limit loops | Original + v1.3 **20 questions** → v1.8 + v1.3 **0** (v0.1 1→0) |
| Speed (final config) | Short-prompt TTFT about 0.06–0.27s; decode TG about 41 tok/s; cold prefill about 900–1100 tok/s |
| Memory | Model memory about 214GiB; `hot_cache_max_size` lowered from 160GB to 64GB |
| Incident | 2026-12-17 20:34 killed by macOS jetsam (oMLX 277GB + fseventsd 66GB + Docker 48GB); recovered, memory guard and watchdog not applied yet |

### Why do some people call 1214 hard to use or say it replies in a loop?

- **The bare model really does loop in tool chains**: hard v1.3 scored 70/100 on the original template with 20 turn-limit failures; with `no-pit-deepseek v1.8` it scores 94/100 with 0 turn-limit failures. Easy v0.1 rises from 99/105 to 104/105.
- **It is not a too-small thinking budget**: 8192→2048 tests did not reduce looping, and lowering the budget to 1024 on the v1.8 set did not rescue R3L-01/R2L-05; the lever is the v1.8 template.
- **Do not mix in lower quants**: this repo verifies `oQ2.5h-ngram-mtp` (422G); 1-bit/2-bit quants have separate quality trade-offs and do not represent this configuration.
- The Mac `ds41-1214-oQ2h` deployment has v1.8 applied (`check_v17` 5 checks + `check_v18` 7 checks OK). For a reported loop, first check bare template vs low quant vs the 2048 thinking budget being exhausted by a long question.

## Known limits

- Immediate resend of the same prompt does not hit slots; this is engine semantics.
- Abliteration costs about 5% decode; disable per request if needed.
- Idle RAM does not speed decode; use it for conversation slots.
- oMLX 1214 was once killed by macOS jetsam when hot cache was capped at 160GB; the cap is now 64GB and recovered, but `memory_guard_tier=custom 360GiB` and an oMLX watchdog are still pending (see `reports/2026-12-18-omlx-deepseek-crash-prevention.md`).
- The v1.8 four-grid run is single-pass, temp 1.0, seed 42, pass@1; ±2 question variance cannot be excluded.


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

- Historical record; not a live guarantee. v1.7 adds the 1214＋oMLX addendum (2026-12-16); v1.8 and the 12/17–18 incident/loop notes were collected on 2026-12-18.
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
