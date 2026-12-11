# DeepSeek-V4.1-Flash (Maya-S) vs Qwen3.8: should it replace the default? (2026-12-11)

Verdict: **no**. Qwen serves volume + default; DeepSeek is the 1M-long-context / heavy-reasoning specialist.

## House head-to-head (no-pit-llm-test-100, temp 1.0 single runs)
- Hard v1.2: Maya-S 66/100 (ability 52 + code 9 + speed 5, with contracts v1–v1.6) vs basalt Qwen3.8 68/100 (ability 55). Tie.
- Easy v0.1: Maya-S 102/105 (with contracts). Qwen has no same-level contract yet; no comparison claimed.
- Speed (same RTX PRO 6000 96G): basalt Qwen3.8 100+ tok/s; Maya-S decode 56–90 tok/s, end-to-end with thinking ~22–45 tok/s; 94G VRAM + ~100G RAM + SSD fully occupied.

## Community measurements (Oct–Dec 2026, cross-checked)
- Intelligence splits both ways: DeepSeek takes DeepSWE (77.0 vs 58.7), Terminal-Bench 4.0 (42.3 vs 25.3), AutomationBench (68.9 vs 55.9); Qwen takes SWE-bench Pro (62.5), LiveCodeBench v6 (91.9 vs 90.6), CoWorkBench (73.9), multilingual (81.0). BenchLeader composite 66.4 vs 61.7 (within margin: neck and neck).
- Single-card efficiency is one-sided: same card + engine, Qwen 107 -> 137 tok/s (MTP +28-31% on all prompts); DeepSeek 23 tok/s, DSpark helps only JSON (+26%) and hurts C++ (-11%). Qwen Q4 fits in 88G; DeepSeek Q4 needs 571G (8 GPUs minimum).
- Deployment consensus: single-96G practitioners default to Qwen (27B / Flash-Next); DeepSeek appears only in multi-GPU, offload-tolerant, or 1M-context setups.

## Why not (3 reasons)
1. No intelligence win (house 66 vs 68; community neck-and-neck).
2. 2–5x efficiency loss (tokens, time, memory all lose).
3. Worse stability (Maya UVM 0x60 bricked the card 3x, reboot doesn't recover, needs physical power cycle; basalt fleet clean for weeks).
- Switch conditions (not met): (1) upstream fixes the prefill-UVM crash; (2) Qwen eats the same no-pit contract and loses.
