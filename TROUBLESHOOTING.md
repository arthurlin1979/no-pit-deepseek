# TROUBLESHOOTING — 症狀入口

核對日期：2026-12-18（v1.7 增補 2026-12-16；12/18 增補事故與 loop 入口）

- JSON 包 code fence、有前言 → 查 DS-004、DS-006 → 解法見 `catalogue/records.md DR-04、DR-06`。
- 一次回兩個 tool_call，被判 turn-limit → 查 DS-005 → `DR-05`。
- `response_format` 回空白 → 查 DS-007 → `DR-07`（prompt 加 json 字、調大 max_tokens、可重試）。
- 同 prompt 重送還是慢 → 查 DS-008 → `DR-08`（改 A→B→A 測法）。
- 更新後參數消失 → 查 DS-014 → 跑 `old/v1.1.80/reapply.sh`。
- 速度數字對不上 → 查 DS-013 → 以引擎 timings 為準。
- oQh 模型載入報版本不支援 → 查 DS-016 → 重啟 oMLX server 再載。
- 改了設定重啟後消失 → 查 DS-017 → 走 admin PUT＋三處備份。
- 放了 chat_template.jinja 卻沒生效／換模板沒反應 → 查 DS-021 → oMLX `deepseek_v41` 走 Python encoder，跑 `v1.7/omlx/apply_v17_omlx_encoding.py`＋重啟。
- oMLX 更新後合約消失 → 查 DS-021 → 重跑 `apply_v17_omlx_encoding.py`、`check_v17_omlx_encoding.py`、重啟 server（`v1.7/omlx/README.md` 升級 SOP）。
- oMLX server 突然消失、App 還在、log 無 traceback → 查 DS-022、DS-024 → 看 `/Library/Logs/DiagnosticReports/JetsamEvent*`、RSS／熱快取／fseventsd；復原見 DR-24、預防見 DR-25／`reports/2026-12-18-omlx-deepseek-crash-prevention.md`。
- 被說 DeepSeek 1214 不好用、工具回 loop／turn-limit → 查 DS-019、DS-023 → 確認跑的是 v1.8 模板（`check_v17`＋`check_v18`）且不是更低量化；見 DR-26／`reports/2026-12-16-ds1214-v18-four-grid.md`。

## 使用限制

- 每個連結都進入有處理與界線的內容，不只是索引。
- 歷史記載，未重跑全部 live 流程。
