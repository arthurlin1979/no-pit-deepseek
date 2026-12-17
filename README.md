# 不踩坑：DeepSeek V4.1 Flash ＋ Maya-DS

[English version](README.en.md)

![鎮站之貓](assets/cat.jpg)

核對日期：2026-11-26

給 AI agents 與開發者用的 Maya-DS 實戰紀錄：在 RTX PRO 6000 上把 DeepSeek V4.1 Flash 跑穩的參數、補丁與量測，不含其他引擎的切換操作。

本專案整理版本選擇、安裝、驗收、輸出契約、快取與速度量測。數字來自 OB 報告與引擎日誌，部分由 AI 協助整理，不宣稱所有方法皆為原創。

## 為什麼有這個專案

說句實話，Qwen3.8 是真的快又好用，日常任務丟給它又省又穩。但一碰到比較複雜的內容、要從零開創新東西的時候，它就很容易卡關，繞來繞去出不來。這種時候，還是得請更大的模型出來，也就是 DeepSeek。

原則上 2.5 這個等級就已經非常厲害了，跑測試基本上都會過。剩下一些簡單的小錯，在實際 agent 流程裡多半會被過濾掉，不過為了安全起見，還是稍微修一下，讓輸出穩定一點。

跟 Qwen3.8 比起來，DeepSeek 多出來的不是分數，而是創造跟推理的能力，這是做評測做不出來的。RTX 6000 跑起來其實有點慢，5090 跑起來也有點痛苦，但為了解決問題，有時候不得不使用。尤其最近 DeepSeek 線上版常常有點問題，能在本地還原 99% 線上版的 AI，就變得很重要。

技術面補一句：DeepSeek V4.1 Flash 用 Maya-DS 跑得動，但預設值是給通用環境的：JSON 常包 code fence、長文重讀很慢、思考預算預設太大、更新會洗掉自訂參數。我把驗收 88/89 過程中踩到的坑全部留下來，做成可重套的補丁與設定。這包只保證 v1.1.80 的行為，其他版本僅供參考。

## 先從這裡讀

- [給 AI agents 的入口](AGENTS.md)：先讀本檔，再查 PITFALLS 與 catalogue。
- [30 秒 Quick Start](QUICKSTART.md)：起服務、驗收、重套補丁三步。
- [避坑速查表](PITFALLS.md)：DS-001 起的速查入口，只作索引。
- [完整紀錄索引](catalogue/INDEX.md)：逐條保留原編號與處理結果。
- [實測速度](catalogue/speed.md)：decode／prefill／併發實測。
- [變更區塊說明](BLOCKS.md)：本專案對上游的所有修改，含實證狀態。
- [來源與版本](SOURCES.md)：來源、版本、證據邊界。
- [第三方聲明](THIRD_PARTY_NOTICES.md)：第三方內容授權範圍。
- [v1.1.80 版自述](v1.1.80/RELEASE.md)：現行預設版本的故事。
- [範例設定](v1.1.80/maya-ds4.example.json)：去識別化的設定範本。
- [補丁](v1.1.80/patches/)：輸出契約與 run script 補丁。
- [重套工具](v1.1.80/reapply.sh)：更新後一鍵重套。
- [v1.7 版自述](v1.7/RELEASE.md)：1214＋oMLX 增補的故事。
- [v1.7 oMLX 設定範本](v1.7/omlx/ds1214-oq25h-settings.example.json)：去識別化的設定範本（無密鑰）。
- [v1.7 oMLX 工具](v1.7/omlx/)：套用與檢查腳本＋QUICKSTART（含合約 encoder patch `apply_v17_omlx_encoding.py`）。
- [v1.7 oMLX 維護手冊](v1.7/omlx/README.md)：首次安裝、升級後重套 SOP、回滾與驗收清單。
- [v1.8 版自述](v1.8/RELEASE.md)：v1.6 合約＋7 條 oMLX 實戰補規則（含 15 題重測與 budget 測試）。
- [v1.8 完整契約](v1.8/contract_v18.txt)／[工具契約](v1.8/tool_v18.txt)：oMLX encoder 現行注入的文字。
- [v1.8 補丁腳本](v1.8/omlx/)：`apply_v18_addendum.py`、`check_v18_addendum.py`。
- [實戰報告](reports/)：2026-12-16 的 1214 上線、oMLX encoder 安裝、100 題前後對比、四格全卷對照、v1.8／v1.3 收尾報告。

## 最小操作方式

1. 取 `v1.1.80/maya-ds4.example.json`，改模型路徑與 port，存成 `maya-ds4.json`。
2. 套補丁：`git apply v1.1.80/patches/*.patch`，或跑 `v1.1.80/reapply.sh`。
3. 起服務，打 `/v1/models` 與一次 `chat/completions` 驗收。

## 上游出處（upstream）

* 引擎：[mw00/project-maya](https://github.com/mw00/project-maya)（v1.1.80，commit `1d0f8c5`）
* 模型：[peasantsmith/DeepSeek-V4.1-Flash-1017-Maya-GGUF](https://huggingface.co/peasantsmith/DeepSeek-V4.1-Flash-1017-Maya-GGUF)（rev `c33d87b8`）
* 本專案為獨立整理，非 GitHub fork；授權鏈見 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

## 核心表格

| 項目 | 值（核對日期 2026-11-26） |
|---|---|
| 引擎 | Maya v1.1.80，`maya-ds4`，`--parallel 4` |
| 模型 | DeepSeek-V4.1-Flash Maya-S，context 262144 |
| 89 題 | 88/89（契約版；公平 harness 89/89） |
| decode | 中位約 70 tok/s（無外來負載；有併發會掉） |
| 32K prefill | 冷讀約 9 秒，重用約 0.04 秒 |
| 250K 重取 | 換對話後再回約 0.21 秒（同 prompt 立即重送不命中） |
| 思考預算 | 2048，`reasoning_effort low` |
| 去審查 | abliteration 預設 on，約慢 5% |

## 已知限制

- 250K 同 prompt 立即重送不會命中 slot，這是引擎語義，不是故障。
- abliteration 會讓 decode 慢約 5%，要速度可在單一 request 關掉。
- 閒置 RAM 幫不了 decode（專家已全在 RAM），只能拿去加大對話保留。
- `chat_template.jinja` 不是 DeepSeek 渲染路徑，改它沒用。

## 授權

MIT，見 [LICENSE](LICENSE)。第三方內容見 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

## 範圍與維護

- 歷史記載，未重跑全部流程驗證；僅保證 v1.1.80 在當時環境的行為，v1.7 保證 2026-12-16 Mac Studio 512G＋oMLX 0.8.6rc2 的記載行為。
- 不屬於本包的東西：私人對話紀錄、家目錄絕對路徑；v1.7 起含 oMLX 1214 增補（Maya-DS 以外第一個收錄的引擎，由維護者決定放寬）。

## 使用限制

- 來源層幫助選擇驗證方法，不表示每條都是上游缺陷。
- 沒有重跑全部 live 流程，歷史搜尋鏈未完整保留。
- 新問題先歸類再補來源；不要因相似錯誤碼套用過去根因。

## no-pit-deepseek 合約 v1–v1.6（2026-12-11 上線驗證，5092 Maya-S 1.2.11＋524288）

針對 100 題（no-pit-llm-test-100）raw 測出的協議稅，逐版加規則，用 apply 腳本注入 `serve/ds41_encoding.py`（anchor：effort 行＋render_tools 接合處），check 腳本四項驗收：

| 版 | 新增 | 驗證 |
|---|---|---|
| v1 | verbatim／check-before-act／JSON-only／no-markdown／tool 一次一調 | dry-run；V2-Q022 翻紅 |
| v1.1 | verbatim 反例（`S1` 不准包成 `文件[S1]版本`）、pending 語義（continued 仍算 pending） | 7 錯重打翻 4（含 EXT-021／036）；v0.1 ability 89／89 |
| v1.2 | whitespace-exact、recompute once、call checklist、code 完整 | FMT-002、R3T-02 翻紅 |
| v1.3 | 參數逐字逐值、N 次讀數指名 | HTOL-010 翻紅 |
| v1.4 | plan-first、request 原文優先、顯式重複例外 | R5T-05（五連調）翻紅 |
| v1.5 | 答案看題目不看信封、Nth-reading 指名 | R8T-06 翻紅 |
| v1.6 | 重複讀數先編號再挑（R8T-01 未翻，模型位置感缺失，列為已知限制） | dry-run；R8T-01 仍挂 |

戰績：v0.1 raw 83→102／105（剩 EXT-048 flaky、R8T-01 已知限制、V2-Q022 採樣抖）；v1.2 raw 52→64／100。剩：圖片 3 題（vision 解析度天花板）、tool 深水（R4T 系、R3L、R2L）、code R2C-01／R9C-02。

## no-pit 家族

同系列「不踩坑」開放原始碼 repo，首頁互相連結：

| Repo | 內容 |
|---|---|
| [no-pit-llm-test-100](https://github.com/arthurlin1979/no-pit-llm-test-100) | LLM agent 考卷：困難版 v1.3（100 題）＋簡單版 v0.1（105 題）、判分與實測報告 |
| [no-pit-qwen38](https://github.com/arthurlin1979/no-pit-qwen38) | Qwen3.8 系列輸出模板（chat template） |
| [no-pit-qwen4](https://github.com/arthurlin1979/no-pit-qwen4) | Qwen4-35B-A3B 輸出紀律合約（encoder 注入＋工具紀律） |
| [no-pit-glm](https://github.com/arthurlin1979/no-pit-glm) | GLM-5.3-Flash 三層防護（輸出紀律＋OpenAI 相容 proxy） |
| [no-pit-deepseek](https://github.com/arthurlin1979/no-pit-deepseek) （本 repo） | DeepSeek V4.1 Flash／Maya-DS 輸出合約、slots cache 與重套腳本 |
| [no-pit-google-workspace](https://github.com/arthurlin1979/no-pit-google-workspace) | Google Workspace 整合踩坑指南（AI agent 角度） |
