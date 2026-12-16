# v1.7（2026-12-16）：1214＋oMLX 增補

- 新增：Jundot oQ2.5h-ngram-mtp（422G，Trellis oQh＋FP8 engram 189G 放 SSD＋n-gram 表），oMLX 0.8.6rc2，Mac Studio 512G。
- 驗證：裸奔 v01 99/105（語義 5、打轉 1）、v12 66/100（打轉 18、語義 12）；沿用 v1.6 合約思路，oMLX 上 OpenAI tool_calls 單發已驗（get_weather 一次一名一參）。
- 教訓：oQh v2 要重啟 server 才認（舊行程跑 4 天，App 更新了 server 沒重啟）；手改 model_settings.json 會被 App 蓋掉，走 admin PUT＋三處備份。
- 速度（2026-12-16 實測）：TG 41.3、TTFT 0.06–0.27 秒、12.2 萬 token prefill 25.4K tok/s（KV4／MTP depth 8／512K）。KV3 只快 4%（43.0），保真未驗，退回 KV4。
- 完整基線見 `catalogue/records.md DR-16–DR-20`；本目錄只收增補檔，v1.6（Maya-DS）原封不動。
