# DeepSeek-V4.1-Flash（Maya-S）vs Qwen3.8：要不要換掉預設模型（2026-12-11）

結論先行：**不換**。Qwen 跑量＋預設，DeepSeek 當 1M 長文／重推理特種部隊。

## 自家同場（no-pit-llm-test-100，temp 1.0 單跑）
- v1.2 困難版：Maya-S 66／100（ability 52＋code 9＋speed 5，合約 v1–v1.6 後）vs basalt Qwen3.8 68／100（ability 55）。打平。
- v0.1 簡單版：Maya-S 102／105（合約後；raw 83）。Qwen 同級合約未測，不對比。
- 速度（同 RTX PRO 6000 96G）：basalt Qwen3.8 上百 tok/s；Maya-S decode 56–90 tok/s，端到端含 thinking 約 22–45 tok/s；VRAM 94G＋RAM 百G＋SSD 全吃。

## 網上實測（2026-10～12，多源交叉）
- 智力互有勝場：DeepSeek 拿 DeepSWE（77.0 vs 58.7）、Terminal-Bench 4.0（42.3 vs 25.3）、AutomationBench（68.9 vs 55.9）；Qwen 拿 SWE-bench Pro（62.5）、LiveCodeBench v6（91.9 vs 90.6）、CoWorkBench（73.9）、multilingual（81.0）。BenchLeader 綜合 66.4 vs 61.7（誤差內 neck and neck）。
- 單卡效率一面倒：同卡同引擎 Qwen 107→137 tok/s（MTP 全任务＋28～31%）；DeepSeek 23 tok/s，DSpark 只幫 JSON（＋26%）、C++ 反扣（-11%）。Qwen Q4 88G 塞得下；DeepSeek Q4 要 571G（8 卡起跳）。
- 部署口碑：single-96GB 實戰派預設全是 Qwen（27B／Flash-Next）；DeepSeek 只出現在多卡／能忍 offload／要 1M 的編制。

## 不換的三個理由
1. 智力沒贏（自家 66 vs 68，網上 neck and neck）。
2. 效率輸 2–5 倍（tokens、時間、記憶體全輸）。
3. 穩定輸一截（Maya UVM 0x60 炸卡三次，reboot 不回，要物理斷電；basalt 艦隊連續數週無事）。
- 換的條件（未滿足）：① 上游修掉 prefill-UVM 暴斃；② 同合約水準下 Qwen 也吃一遍 no-pit 且輸了。
