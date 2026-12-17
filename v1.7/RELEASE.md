# v1.7（2026-12-16）：1214＋oMLX 增補

- 新增：Jundot oQ2.5h-ngram-mtp（422G，Trellis oQh＋FP8 engram 189G 放 SSD＋n-gram 表），oMLX 0.8.6rc2，Mac Studio 512G。
- 驗證：裸奔 v01 99/105（語義 5、打轉 1）、v12 66/100（打轉 18、語義 12）；沿用 v1.6 合約思路，oMLX 上 OpenAI tool_calls 單發已驗（get_weather 一次一名一參）。
- 教訓：oQh v2 要重啟 server 才認（舊行程跑 4 天，App 更新了 server 沒重啟）；手改 model_settings.json 會被 App 蓋掉，走 admin PUT＋三處備份。
- 速度（2026-12-16 實測）：TG 41.3、TTFT 0.06–0.27 秒、12.2 萬 token prefill 25.4K tok/s（KV4／MTP depth 8／512K）。KV3 只快 4%（43.0），保真未驗，退回 KV4。
- 完整基線見 `catalogue/records.md DR-16–DR-20`；本目錄只收增補檔，v1.6（Maya-DS）原封不動放在 `old/v1.6/`。
- 合約套用（oMLX）：`deepseek_v41` 模型 oMLX 不讀 Jinja（`Processor.apply_chat_template` 直接蓋掉 tokenizer 的模板方法，走 Python `patches/deepseek_v41/encoding.py`）。裝法＝patch App 內 `encoding.py`＋`processing.py`，注入 `old/v1.6/contract_v16.txt`＋`tool_v16.txt`（有 tools 才加）；腳本 `omlx/apply_v17_omlx_encoding.py`（可 `--dry-run`，已含合約就拒絕重 patch）、`omlx/check_v17_omlx_encoding.py`；備份 `*.pre-v17.bak`。改完重啟 oMLX server 重載模型。2026-12-16 冒煙：聊天 200、`get_weather` 工具呼叫正確、JSON-only 恰回 `{"ok": true}`、embedding 200；prompt 層無工具→只帶基本合約、有工具→再加工具紀律。App 更新會覆蓋，更新後重跑腳本。
