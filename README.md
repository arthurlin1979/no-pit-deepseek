# 不踩坑：DeepSeek V4.1 Flash（Maya-DS ＋ 1214 Mac oMLX）

[English version](README.en.md)

![鎮站之貓](assets/cat.jpg)

核對日期：2026-12-18（Maya-DS 歷史段 2026-11-26；v1.7 1214＋oMLX 增補 2026-12-16；12/17–18 事故與 loop 釐清）

給 AI agents 與開發者用的 DeepSeek V4.1 Flash 實戰紀錄：Maya-DS 在 RTX PRO 6000、1214 oQ2.5h 在 Mac Studio 512G＋oMLX 的參數、補丁、輸出契約與量測。

本專案整理版本選擇、安裝、驗收、輸出契約、快取與速度量測。數字來自 OB 報告與引擎日誌，部分由 AI 協助整理，不宣稱所有方法皆為原創。

## 首頁速覽（2026-12-18）

| 主題 | 目前結論 |
|---|---|
| 1214 品質與 loop | 原版模板困難 v1.3 70/100（turn-limit 20）→ v1.8 模板 **94/100**（turn-limit 0）；簡單 v0.1 99→**104/105**。低量化 Q1／Q2 不在本專案驗證範圍 |
| 1214 速度／記憶體 | 短 prompt TTFT 約 0.06–0.27 秒、TG 約 41 tok/s；模型記憶體約 214GiB、熱快取上限 64GB |
| 1214 oMLX 事故 | 2026-12-17 被 macOS jetsam 終止，已復原；`memory_guard_tier=custom 360GiB` 與 watchdog 仍待實施 |
| Maya-DS 1017 基線 | 89 題 88/89（公平 harness 89/89）；decode 中位約 70 tok/s；v1.1.80 契約與補丁保留 |
| 最新報告 | 12/16 v1.8 四格全卷；12/17 5094 Maya 1214 下載；12/18 oMLX jetsam 復原與死當預防檢討 |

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
- [v1.1.80 版自述](old/v1.1.80/RELEASE.md)：Maya-DS 1017 基線的故事（已移至 `old/`）。
- [範例設定](old/v1.1.80/maya-ds4.example.json)：去識別化的設定範本。
- [補丁](old/v1.1.80/patches/)：輸出契約與 run script 補丁。
- [重套工具](old/v1.1.80/reapply.sh)：更新後一鍵重套。
- [v1.7 版自述](v1.7/RELEASE.md)：1214＋oMLX 增補的故事。
- [v1.7 oMLX 設定範本](v1.7/omlx/ds1214-oq25h-settings.example.json)：去識別化的設定範本（無密鑰）。
- [v1.7 oMLX 工具](v1.7/omlx/)：套用與檢查腳本＋QUICKSTART（含合約 encoder patch `apply_v17_omlx_encoding.py`）。
- [v1.7 oMLX 維護手冊](v1.7/omlx/README.md)：首次安裝、升級後重套 SOP、回滾與驗收清單。
- [v1.8 版自述](v1.8/RELEASE.md)：v1.6 合約＋7 條 oMLX 實戰補規則（含 15 題重測與 budget 測試）。
- [v1.8 完整契約](v1.8/contract_v18.txt)／[工具契約](v1.8/tool_v18.txt)：oMLX encoder 現行注入的文字。
- [v1.8 補丁腳本](v1.8/omlx/)：`apply_v18_addendum.py`、`check_v18_addendum.py`。
- [舊版合約 v1–v1.6](old/README.md)：歷史版本集中放在 `old/`（`old/v1.6` 仍是 v1.7／v1.8 的底本）。
- [實戰報告](reports/)：1214 上線與調參、oMLX encoder 安裝、100 題前後對比、v1.8 四格全卷（raw JSON 在 `v1.8/results/`）。
- [1214 oMLX 死當事故與復原](reports/2026-12-18-omlx-jetsam-recovery.md)：2026-12-17 Mac oMLX 被 macOS jetsam 終止的證據、熱快取 160GB→64GB、復原與驗證。
- [1214 死當預防檢討](reports/2026-12-18-omlx-deepseek-crash-prevention.md)：`memory_guard_tier=aggressive` 風險、`custom 360GiB` 與 watchdog 設計（尚未實施）。
- [5094 Maya 1214 下載](reports/2026-12-17-maya-ds1214-5094-download.md)：Maya-XS（283.3GB）與 UD-IQ2_XXS（含 Q6_K Engram）下載完成，尚未啟動校準。

## 最小操作方式

1. 取 `old/v1.1.80/maya-ds4.example.json`，改模型路徑與 port，存成 `maya-ds4.json`。
2. 套補丁：`git apply old/v1.1.80/patches/*.patch`，或跑 `old/v1.1.80/reapply.sh`。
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

## DeepSeek 1214 在 Mac oMLX（2026-12-16～12-18）

| 項目 | 值（核對日期 2026-12-18） |
|---|---|
| 模型 | Jundot `DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp`（422G） |
| 引擎 | oMLX 0.8.6rc2；KV4／MTP8／512K／engram SSD／thinking budget 2048／`reasoning_effort low` |
| 四格全卷（v1.3／v0.1） | 原版模板 70/100、99/105 → v1.8 模板 **94/100、104/105** |
| 工具打轉（turn-limit） | 原版＋v1.3 **20 題** → v1.8＋v1.3 **0 題**（v0.1 1→0） |
| 速度（定稿設定） | 短 prompt TTFT 約 0.06–0.27 秒；解碼 TG 約 41 tok/s；冷 prefill 約 900–1100 tok/s |
| 記憶體 | 模型記憶體約 214GiB；`hot_cache_max_size` 已由 160GB 降為 64GB |
| 事故 | 2026-12-17 20:34 被 macOS jetsam 終止（oMLX 277GB＋fseventsd 66GB＋Docker 48GB）；已復原，記憶體防護與 watchdog 尚未實施 |

### 為什麼有人說 1214 不好用、會回 loop？

- **裸模型真的會打轉**：困難卷 v1.3 原版只有 70/100，其中 turn-limit（工具迴圈）20 題；但套 `no-pit-deepseek v1.8` 後是 94/100、turn-limit 0。簡單卷也從 99/105 升到 104/105。
- **不是 thinking budget 太小**：8192→2048 的測試對打轉沒有改善，把 v1.8 題目上的 budget 降到 1024 也救不了 R3L-01／R2L-05；槓桿是 v1.8 模板。
- **低量化不要混談**：本專案驗證的是 `oQ2.5h-ngram-mtp`（422G）；1-bit／2-bit 這類更低量化的品質另當別論，不能拿來代表這個配置。
- 目前 Mac 的 `ds41-1214-oQ2h` 已套 v1.8（`check_v17` 5 項＋`check_v18` 7 項全 OK）；若遇到 loop，先確認是裸模板、低量化，還是 thinking 2048 被長題吃光。

## 已知限制

- 250K 同 prompt 立即重送不會命中 slot，這是引擎語義，不是故障。
- abliteration 會讓 decode 慢約 5%，要速度可在單一 request 關掉。
- 閒置 RAM 幫不了 decode（專家已全在 RAM），只能拿去加大對話保留。
- `chat_template.jinja` 不是 DeepSeek 渲染路徑，改它沒用。
- oMLX 1214 曾在熱快取上限 160GB 時被 macOS jetsam 終止；現已降為 64GB 並復原，但 `memory_guard_tier=custom 360GiB` 與 oMLX watchdog 仍待實施（見 `reports/2026-12-18-omlx-deepseek-crash-prevention.md`）。
- v1.8 四格全卷是單次 temp 1.0 seed 42、pass@1；±2 題波動不可排除。

## 授權

MIT，見 [LICENSE](LICENSE)。第三方內容見 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

## 範圍與維護

- 歷史記載，未重跑全部流程驗證；僅保證 v1.1.80 在當時環境的行為，v1.7 保證 2026-12-16 Mac Studio 512G＋oMLX 0.8.6rc2 的記載行為；v1.8 與 12/17–18 事故／loop 段為 2026-12-18 整理。
- 不屬於本包的東西：私人對話紀錄、家目錄絕對路徑；v1.7 起含 oMLX 1214 增補（Maya-DS 以外第一個收錄的引擎，由維護者決定放寬）。

## 使用限制

- 來源層幫助選擇驗證方法，不表示每條都是上游缺陷。
- 沒有重跑全部 live 流程，歷史搜尋鏈未完整保留。
- 新問題先歸類再補來源；不要因相似錯誤碼套用過去根因。

## no-pit-deepseek 合約 v1–v1.6（歷史版本，現位於 `old/`；2026-12-11 上線驗證，5092 Maya-S 1.2.11＋524288）

針對 100 題（no-pit-llm-test-100）raw 測出的協議稅，逐版加規則，用 apply 腳本注入 `serve/ds41_encoding.py`（anchor：effort 行＋render_tools 接合處），check 腳本四項驗收。各版檔案在 [`old/`](old/README.md)，v1.7／v1.8 仍讀 [`old/v1.6/`](old/v1.6/)：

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
