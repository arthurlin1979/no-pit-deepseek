# 舊版合約與基線（v1–v1.6、v1.1.80）

歷史版本集中放在 `old/`，內容原封不動保留；現行版本仍在根目錄：

- 現行 1214 oMLX 合約：`v1.7/`（encoder patch）＋`v1.8/`（增補規則與完整版契約）。
- Maya-DS 1017 基線：`old/v1.1.80/`（設定、補丁與重套腳本）。
- v1.7／v1.8 仍會讀 `old/v1.6/contract_v16.txt`、`old/v1.6/tool_v16.txt`，請勿刪除。

| 版本 | 目錄 | 說明 |
|---|---|---|
| v1 | [`old/v1/`](./v1/) | 第一版輸出契約（verbatim／check-before-act／JSON-only） |
| v1.1 | [`old/v1.1/`](./v1.1/) | verbatim 反例、pending 語義 |
| v1.2 | [`old/v1.2/`](./v1.2/) | whitespace-exact、recompute once、call checklist |
| v1.3 | [`old/v1.3/`](./v1.3/) | 參數逐字逐值、N 次讀數指名 |
| v1.4 | [`old/v1.4/`](./v1.4/) | plan-first、request 原文優先、顯式重複例外 |
| v1.5 | [`old/v1.5/`](./v1.5/) | 答案看題目不看信封、Nth-reading 指名 |
| v1.6 | [`old/v1.6/`](./v1.6/) | 重複讀數先編號再挑；v1.7／v1.8 的沿用底本 |
| v1.1.80 | [`old/v1.1.80/`](./v1.1.80/) | Maya-DS 1017 基線：去識別化設定範本、輸出契約補丁、`reapply.sh` 與 `restore-config.py` |

歷史驗證紀錄見根目錄 `README.md`、`catalogue/INDEX.md` 與 `catalogue/records.md`。
