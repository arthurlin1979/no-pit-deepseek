# SOURCES — 來源、版本、證據邊界

核對日期：2026-12-18（v1.7 1214＋oMLX 2026-12-16；12/17–18 事故與 loop 釐清）

## 來源種類

- 整合案例：本機 8 篇 OB 報告（去識別化後整理）。
- 本次官方佐證：[mw00/project-maya](https://github.com/mw00/project-maya) releases（v1.1.80）、docs（MEMORY／SETTINGS／SETUP）、issue #299、#763、#1089、#1206／#1207。
- 新增上游補充：Hugging Face [peasantsmith/DeepSeek-V4.1-Flash-1017-Maya-GGUF](https://huggingface.co/peasantsmith/DeepSeek-V4.1-Flash-1017-Maya-GGUF)（rev `c33d87b8`）、Unsloth Dynamic 3.1、DeepSeek 官方 JSON 提醒。
- 背景回報：zephel01 實測、Strata issue #4163、#5589（僅連結，不宣稱採用修法）。
- v1.7 新增上游：oMLX [jundot/omlx](https://github.com/jundot/omlx)（0.8.6rc2，2026-12-13）、Jundot [DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp](https://huggingface.co/Jundot/DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp)（422G；commit hash 未記，僅 repo id）、Unsloth [1214 本地文檔](https://unsloth.ai/docs/models/deepseek-v4.1-flash)（用途強度：通用補充＋安裝參考，不宣稱已測完其 GGUF）。

## 本機報告（Maya-DS 範圍內）

- `2026-11-23-5092-deepseek-maya-vs-strata-research.md`
- `2026-11-25-5092-maya-version-pick.md`
- `2026-11-25-5092-maya-s-install-and-hf-token.md`
- `2026-11-25-5092-maya-s-acceptance.md`
- `2026-11-26-5092-maya-s-params-and-contract.md`
- `2026-11-26-5092-maya-speed-and-5090-strata-crash.md`（只取 Maya 實速段）
- `2026-11-26-mac-maya-5092-client-onboarding.md`（只取 provider 命名段）

## 本機報告（v1.7 oMLX 1214 範圍內）

- `2026-12-16-ds1214-oq25h-tuning.md`（參數＋速度＋oQh v2 重啟事件）
- `2026-12-16-ds1214-100test-baseline.md`（v01 99/105、v12 66/100 裸奔基線）
- `2026-12-16-mac-1214-asr-ocr-vl.md`（Mac 模型群＋傳圖鏈路，1214 段）
- `2026-12-16-ds1214-v18-bench-v13.md`（v1.8 規則、15 題子集重測、v1.3 題庫修正與 5/5 重測）
- `2026-12-17-maya-ds1214-5094-download.md`（5094 Maya-XS／UD-IQ2_XXS 1214 下載與 pack）
- `2026-12-18-omlx-jetsam-recovery.md`（1214 oMLX jetsam 事故、熱快取修正與復原）
- `2026-12-18-omlx-deepseek-crash-prevention.md`（死當預防檢討：memory guard 與 watchdog 建議）
- 已複製到 `reports/`：`2026-12-16-ds1214-100test-baseline.md`、`2026-12-16-ds1214-v17-100test.md`、`2026-12-16-ds1214-v18-bench-v13.md`、`2026-12-16-ds1214-oq25h-tuning.md`、`2026-12-16-omlx-v17-contract-install.md`、`2026-12-16-ds1214-v18-four-grid.md`、`2026-12-16-mac-1214-client-cutover.md`、`2026-12-17-maya-ds1214-5094-download.md`、`2026-12-18-omlx-jetsam-recovery.md`、`2026-12-18-omlx-deepseek-crash-prevention.md`。

未收錄：切換至其他引擎的操作報告（依要求排除）。

## 版本

- Maya `v1.1.80`（commit `1d0f8c5`），設定範本見 `old/v1.1.80/`。
- 模型 `DeepSeek-V4.1-Flash-1017-GGUF` Maya-S。
- oMLX `0.8.6rc2`（2026-12-13），模型 `Jundot/DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp`（422G；設定範本見 `v1.7/`）。

## 證據邊界

- 歷史記載，未重跑全部流程驗證。
- 數字皆為原記載時點，不當現行保證。
- 新問題先歸類再補來源。

## 尚未核實與未收錄

- `--parallel 1` 留 250K KV（理論，未實測）。
- 其他引擎的安裝與切換（超出範圍）。
