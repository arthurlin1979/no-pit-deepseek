# v1.8（2026-12-16）：v1.6 合約＋oMLX 實戰補規則

v1.8 = v1.6 主文（`../old/v1.6/contract_v16.txt`、`tool_v16.txt`）逐字沿用，追加 7 條規則（`contract_v18.txt`、`tool_v18.txt` 已是完整版）。oMLX 上以 `v1.7` encoder patch 為底，再跑 `omlx/apply_v18_addendum.py` 附加；`check_v18_addendum.py` 應七項全 OK。

## 新增規則（為什麼）
- **State-tracking rule**（HOPS-004）：多步 toggle/換位元逐步展開再驗最終狀態。
- **Placeholder-schema rule**（HTOL-005）：題目模板的 B/S/N 佔位符要換成正確型別的值（是非題用 true/false）。
- **Nothing-else output rule**（HDF-002）：逐字輸出不得加行號／標籤／圍欄。
- **Source-shorthand rule**（EXT-021）：來源欄位只寫 S1／S2 代號。
- **Constraint-check rule**（HMATH-010）：計數題先寫限制（首位不可 0）再算並重算一次。
- **Code-imports rule**（R2C-02）：只用白名單模組 collections／heapq／bisect／math／re／itertools／functools／typing；其他一律內寫。
- **Read-before-mutate rule**（TOL-012，工具文）：動作型工具前先查庫存／餘額／ID 等未提供的輸入。

## 實測（2026-12-16，15 題失敗子集重測，temp 1.0 seed 42，v1.8＋budget 2048）
- 翻過 6／15：HIMG-009、HTOL-005、TOL-012、HDF-002、HTOL-010、EXT-021。
- 仍掛 9：HOPS-004、R3L-01、HMATH-010、R2L-05、HDF-008、R2C-01（2/6）、R2C-02（4/5）、R9C-02（0/5）、EXT-048（8/9）。
- 注意：單次重測且 temp 1.0；HIMG-009 與 HTOL-010 先前也會偶爾答對，這 6 題的「翻過」含隨機成分，未重跑全卷，不可當淨增益承諾。

## budget 1024 測試
- 把 `thinking_budget_tokens` 2048→1024 重測 R3L-01、R2L-05：兩題都從「空回覆」變成有答案但算錯（13 vs 11、7 vs 9），0/2 過；已還原 2048。維持 2048。

## 安裝（oMLX 0.8.6rc2）
1. 先跑 v1.7 的 `apply_v17_omlx_encoding.py`（若尚未套）。
2. 跑 `python3 v1.8/omlx/apply_v18_addendum.py --dry-run`，再去掉 `--dry-run`。
3. `python3 v1.8/omlx/check_v18_addendum.py`（七項 OK）＋`check_v17_omlx_encoding.py`（五項 OK）。
4. 重啟 oMLX server＋重載模型（Python 模組啟動時載入）。
5. 注意：oMLX App 更新會覆蓋 App 內 `encoding.py`，更新後重跑 v1.7＋v1.8 腳本。

## 證據邊界
- 規則對分數的影響只測了失敗子集（單次）；全卷前後對比未跑。
- 未改題庫；v1.3 題庫修正另案。

## 全卷四格（2026-12-16，Mac Studio M3 Ultra 512G）
- 簡單 v0.1（105 題）：原版模板 99/105 → v1.8 模板 **104/105**（+5）。
- 困難 v1.3（100 題，5 題瑕疵修正）：原版模板 70/100 → v1.8 模板 **94/100**（+24；原版 turn-limit 20、bad-args 2 全消）。
- v1.8＋v1.3 剩 6 題：HOPS-004、R3L-01、R2L-05、HMATH-010、R9I-01、R2C-02。
- 條件：temp 1.0、top_p 0.95、top_k 20、seed 42、reasoning_effort low、budget 2048、pass@1 單次；報告 `reports/2026-12-16-ds1214-v18-four-grid.md`；raw JSON 在 `v1.8/results/`。
