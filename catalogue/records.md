# catalogue/records

核對日期：2026-11-26

每條四段：類型、紀錄重點、處理方式、驗證與界線。原記載數字保留時點，不當現行保證。

### DR-01 版本 pin v1.1.80

- 類型：內部參數與契約。
- 紀錄重點：原記載 v1.1.80（2026-11-25），DS 最後改動在 v1.1.78，之後兩版只動 Inkling。
- 處理方式：`git clone --branch v1.1.80`，出事退 `v1.1.78`。
- 驗證與界線：歷史記載；`git describe` 與 `--version` 讀回，未本次重核。

### DR-02 公開 repo 下載

- 類型：整合案例。
- 紀錄重點：原記載 Maya-S 339.5GB，50.9GB 時 16MB/s；30MB range 帶 token 6.10MB/s、不帶 8.27MB/s。
- 處理方式：setup 內建 `curl -C -` 續傳；公開 repo 不必帶 token。
- 驗證與界線：歷史記載；以檔案數＋大小對 HF LFS，未本次重核。

### DR-03 壞 symlink

- 類型：整合案例。
- 紀錄重點：原記載 `~/.cache/huggingface → /storage/hf_cache` 目標不存在。
- 處理方式：移除連結，改建本機目錄；備份區不當執行路徑。
- 驗證與界線：當時已修；未本次重核。

### DR-04 輸出契約 84/89 → 88/89

- 類型：內部參數與契約。
- 紀錄重點：原記載無契約 84/89，有契約 88/89，唯一失敗 EXT-036；公平 harness 89/89。
- 處理方式：`frontend.py` 接 system＋run script 放契約文字；條件式，不動散文。
- 驗證與界線：歷史記載；散文 91–169 字無 fence，未本次重核。

### DR-05 多 tool_call

- 類型：整合案例。
- 紀錄重點：原記載 EXT-036 一次回 `status`＋`artifacts`，harness 只收單一。
- 處理方式：放寬 harness 允許多呼叫。
- 驗證與界線：歷史記載；非模型答錯，未本次重核。

### DR-06 Jinja 不是渲染路徑

- 類型：外部規則參考。
- 紀錄重點：原記載官方文件與 issue #299，DeepSeek 走 `serve/ds41_encoding.py`。
- 處理方式：不改 Jinja，改 `frontend.py`。
- 驗證與界線：歷史記載；引用官方說法，未本次重核。

### DR-07 嚴格 JSON 三條件

- 類型：外部規則參考。
- 紀錄重點：原記載 prompt 要有 json 字樣、`max_tokens` 要夠、失敗 content 可能空白。
- 處理方式：優先送 `response_format`，client 可重試。
- 驗證與界線：歷史記載；最小 curl 已驗，未本次重核。

### DR-08 Slot 語義

- 類型：內部參數與契約。
- 紀錄重點：原記載同 prompt 重送 53.8 秒（rewind），A→B→A 後 250K 取回 0.21 秒、60K 取回 0.07 秒。
- 處理方式：`SLOT_KEEP=1` 等加大保留；測法用換對話再回。
- 驗證與界線：歷史記載；`saved a 250141-token conversation` 日誌，未本次重核。

### DR-09 思考預算

- 類型：內部參數與契約。
- 紀錄重點：原記載 32768 → 8192 → 2048，`reasoning_effort low`，88/89 無退步。
- 處理方式：日常 2048＋low，單一 request 可調。
- 驗證與界線：歷史記載；啟動日誌有 `thinking budget`，未本次重核。

### DR-10 去審查代價

- 類型：內部參數與契約。
- 紀錄重點：原記載 ablate 前中位 73.3，後 69.9，約慢 5%。
- 處理方式：預設 on，要速度單一 request 帶 `"ablate": 0`。
- 驗證與界線：歷史記載；樣本 425 vs 108，未本次重核。

### DR-11 RAM 誤區

- 類型：內部參數與契約。
- 紀錄重點：原記載 CPU lane 9351 專家已全在 RAM，VRAM 97.0/97.9GB。
- 處理方式：RAM 拿去加大對話保留，不指望加速 decode。
- 驗證與界線：歷史記載；引擎自報成本表，未本次重核。

### DR-12 THP 不開

- 類型：外部規則參考。
- 紀錄重點：原記載本機 THP 為 `madvise`，官方說會慢好幾倍。
- 處理方式：不開 `MAYA_DS4_ARENA_THP`。
- 驗證與界線：歷史記載；未實測加速，未本次重核。

### DR-13 速度以引擎為準

- 類型：交付與驗證。
- 紀錄重點：原記載 client 首 token 法得 85–103，引擎 p50 56.1、p90 74.3。
- 處理方式：以 `timings` 與 request 行為準。
- 驗證與界線：歷史記載；`#144 56.7` 兩邊一致，未本次重核。

### DR-14 更新重套

- 類型：交付與驗證。
- 紀錄重點：原記載上游 issue #1089 會洗掉未知鍵。
- 處理方式：`reapply.sh`＋`restore-config.py`，先備份再寫回。
- 驗證與界線：歷史記載；重複執行不壞，未本次重核。

### DR-15 HF token 驗證

- 類型：整合案例。
- 紀錄重點：原記載 v1 對 fine-grained 回 Invalid，要用 whoami-v2。
- 處理方式：兩份 token 檔，權限 600，全機驗過。
- 驗證與界線：歷史記載；未本次重核。

### DR-16 oQh v2 要重啟 server

- 類型：整合案例。
- 紀錄重點：2026-12-16，oQ2.5h-ngram（oQh v2）422G 完整但載入被拒；oMLX 0.8.6rc2 本帶 v2，舊 server 行程跑 4 天（App 更新了，server 沒重啟，跑舊碼）。
- 處理方式：殺舊行程，用新版 binary 重起 server 再載；載入成功。
- 驗證與界線：本次 live 驗證（load ok）；行程年齡檢查法。

### DR-17 設定走 admin PUT

- 類型：內部參數與契約。
- 紀錄重點：2026-12-16，手改 model_settings.json 被 oMLX App 重寫蓋掉（1214 條目消失）。
- 處理方式：設定一律 admin PUT；生效後存三處（線上＋設定檔＋版本目錄範本）。
- 驗證與界線：本次 live 驗證（PUT 回顯＋v17 目錄範本）。

### DR-18 KV4 多數派

- 類型：外部規則參考＋內部參數。
- 紀錄重點：2026-12-16，oQ2.5h 上 KV 8→4（TG 32.7→38.9 oQ2e；41.3 定稿），KV4→3 只＋4%（43.0），2.5 噪聲；榜上清一色 KV4。
- 處理方式：定稿 KV4；3 的保真未驗，不採用。
- 驗證與界線：本次 v12 同條件 A/B；長文保真未驗（附註）。

### DR-19 難題打轉是裸奔通病

- 類型：內部參數與契約。
- 紀錄重點：2026-12-16，DS 裸奔 v12 66/100（turn-limit 18），v01 99/105；Q5 裸奔 65 同症。
- 處理方式：套模板解（排模板輪）；thinking budget 2048 救不了打轉。
- 驗證與界線：本次 harness 實測（results/run-20261216-ds1214-*.json）；模板輪未做。

### DR-20 原生下載自動註冊

- 類型：整合案例。
- 紀錄重點：2026-12-16，土炮 hf 下完 server 認不得新目錄（load 報 Model not found）。
- 處理方式：走原生 hf/download 任務（同目錄續傳），秒驗收＋自動註冊進 models 表。
- 驗證與界線：本次 live 驗證（421.9G 100%＋表出現）。

### DR-21 oMLX deepseek_v41 模板在 Python encoder

- 類型：內部參數與契約。
- 紀錄重點：2026-12-16，`deepseek_v41` 的 `Processor` 蓋掉 tokenizer 的 `apply_chat_template`，不吃 `chat_template.jinja`；模板本體是 App bundle 的 `patches/deepseek_v41/encoding.py`。假 Jinja marker 實驗：marker 沒進 oMLX prompt。
- 處理方式：`apply_v17_omlx_encoding.py` patch `encoding.py`（基本合約；有 tools 才加工具紀律）＋`processing.py`（一律 leading system message），腳本與 SOP 見 `v1.7/omlx/README.md`；改前備份 `*.pre-v17.bak`，重啟 server 生效。
- 驗證與界線：本次 live 驗證（prompt 層無工具／有工具兩路＋聊天／工具呼叫／JSON-only／embedding 冒煙）；oMLX App 更新會覆蓋，需重跑 apply（手動，未做自動監看）；套合約後 100 卷重跑未做。

### DR-22 v1.8 補規則與失敗子集重測

- 類型：內部參數與契約。
- 紀錄重點：2026-12-16，v1.6 合約＋7 條規則（State-tracking、Placeholder-schema、Nothing-else output、Source-shorthand、Constraint-check、Code-imports、Read-before-mutate）；15 題失敗子集重測（temp 1.0 seed 42、budget 2048）翻過 6／15（HIMG-009、HTOL-005、TOL-012、HDF-002、HTOL-010、EXT-021），仍掛 9。budget 2048→1024 對 R3L-01／R2L-05 只換成錯答案（13／7），0/2 過，還原 2048。
- 處理方式：`v1.8/contract_v18.txt`＋`tool_v18.txt`，oMLX 以 `v1.8/omlx/apply_v18_addendum.py` 附加，`check_v18_addendum.py` 七項驗收。
- 驗證與界線：單次子集重測（含 temp 1.0 隨機成分）；未跑全卷，不可當淨增益承諾；其餘仍掛題多為題目／評分器瑕疵。

## 使用限制

- 來源層幫助選擇驗證方法，不表示每條都是上游缺陷。
- 沒有重跑全部 live 流程，歷史搜尋鏈未完整保留。
- 筆數為紀錄筆數，不可直接換算成缺陷數。

## 2026-12-11 合約 v1–v1.6 戰報（Maya-S 1.2.11＋524288，temp 1.0 單跑）
- v0.1：raw ability 83 → 102/105（ability 87、code 10、speed 5）；剩 EXT-048（flaky 8-9/9）、V2-Q022（flaky）、R8T-01（已知限制：同形 tool result 无位置感）。
- v1.2：raw ability 52/84 → 翻 22 題（v1.3–v1.5 接力）；剩 12（圖片 3、格式 2、邏輯 2、tool 4、code 1/R9C-02）。
- 工具链：apply/check per-version，anchor 不变（effort 行＋render_tools 接合处），只改 COPY，live 需重启生效。

### DR-23 v1.8 四格全卷（2026-12-16）

- 類型：內部參數與契約。
- 紀錄重點：Mac Studio M3 Ultra 512G／oMLX 0.8.6rc2／DeepSeek 1214 oQ2.5h（KV4、MTP8、512K、budget 2048、temp 1.0 seed 42、pass@1 單次）。原版模板：v0.1 99/105、v1.3 70/100；v1.8 模板：v0.1 **104/105**、v1.3 **94/100**。v1.8＋v1.3 剩 HOPS-004、R3L-01、R2L-05、HMATH-010、R9I-01、R2C-02；原版＋v1.3 的 turn-limit 20、bad-args 2 在 v1.8 全消。
- 處理方式：無新動作（模板已在 v1.7＋v1.8 注入）；保留 raw JSON 於 `v1.8/results/`，報告 `reports/2026-12-16-ds1214-v18-four-grid.md`。
- 驗證與界線：單次 pass@1 實測；v1.3 題庫修 5 題瑕疵；跑完原版已還原 v1.8 encoder（check 5＋7 全綠、重載、JSON-only 冒煙）。

