# v1.7 oMLX 1214：安裝、升級重套與交接

核對日期：2026-12-16

本目錄是 oMLX（Apple Silicon）上跑 DeepSeek V4.1 Flash 1214 的設定、合約套用與驗收腳本。跟著這份做就能從一台乾淨的 Mac 走到線上，也能在 oMLX 更新後把合約補回去。

## 目錄裡有什麼

| 檔案 | 用途 |
|---|---|
| `ds1214-oq25h-settings.example.json` | 模型設定範本（KV4／MTP depth 8／512K／engram SSD offload；無金鑰） |
| `apply_v17_omlx.py` | 把上面的設定走 oMLX admin PUT 寫進模型（需環境變數 `OMLX_ADMIN_KEY`） |
| `check_v17_omlx.py` | 唯讀確認模型已註冊／已載入 |
| `apply_v17_omlx_encoding.py` | 把 v1.6 合約注入 oMLX 的 DeepSeek V4.1 Python 編碼器（`--dry-run` 可先看） |
| `check_v17_omlx_encoding.py` | 唯讀確認五個注入點全在 |

## 為什麼合約要改 App 內檔案（不是模型目錄的 Jinja）

- 1214 的 `config.json` `model_type` 是 `deepseek_v41`。oMLX 走 `omlx/patches/deepseek_v41/loading.py`：`PreTrainedTokenizerFast.from_pretrained(path)` 後包成 oMLX 自製 `Processor`。
- `processing.py` 的 `Processor.__init__` 執行 `tokenizer.apply_chat_template = self.apply_chat_template`，直接蓋掉 Hugging Face tokenizer 的 Jinja 渲染；整個 `deepseek_v41/` 目錄沒有任何一行讀 `chat_template.jinja`。模板本體是 Python 的 `encoding.py`（移植自 DeepSeek 官方 `encoding/encoding.py`）。
- 實測（toy tokenizer 目錄塞 `chat_template: "{{ 'JINJA_MARKER_SHOULD_APPEAR' }}"`）：純 HF tokenizer 渲染出 marker；oMLX `Processor.apply_chat_template` 的輸出正常、marker 不存在。所以把 `chat_template.jinja` 放進模型目錄在 `deepseek_v41` 上是白工。
- 因此 `apply_v17_omlx_encoding.py` 改兩個檔案（預設 `--app /Applications/oMLX.app`）：
  1. `patches/deepseek_v41/encoding.py`：加入 `NPDS_CONTRACT`／`NPDS_TOOL_CONTRACT` 常數；index 0 的 system message 前加基本合約；有 tools 時在工具 schema 前加工具紀律。契約文字直接讀 `../v1.6/contract_v16.txt`＋`tool_v16.txt`（與 Maya 測過的同一份文字）。
  2. `patches/deepseek_v41/processing.py`：`Processor.apply_chat_template` 開頭一律補一個 leading system message（呼叫端沒給 system 也吃得到合約）。
- 安全性：腳本先 `--dry-run`；已含 `NPDS_CONTRACT` 就拒絕重複 patch；改前在目標旁留 `*.pre-v17.bak` 備份。

## 首次安裝（乾淨的 Mac）

1. 下載模型：oMLX admin `POST /admin/api/hf/download {"repo_id":"Jundot/DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp"}`（422G）。
2. 載入：`POST /admin/api/models/DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp/load`（oQh v2 報錯先重啟 oMLX server，見 DS-016）。
3. 套設定：`OMLX_ADMIN_KEY=<key> python3 omlx/apply_v17_omlx.py` → `python3 omlx/check_v17_omlx.py`。
4. 套合約：`python3 omlx/apply_v17_omlx_encoding.py --dry-run` → 無 `--dry-run` 執行 → `python3 omlx/check_v17_omlx_encoding.py`（五項 OK）。
5. 重啟 oMLX server＋重載模型（Python 模組是啟動時載入的，不重啟不生效）。
6. 冒煙：一般聊天、帶 tools 的呼叫（確認 `tool_calls` 正常）、JSON-only（應恰好回 `{"ok": true}`）、embedding。

## 升級 oMLX 之後（手動重套 SOP）

oMLX App 更新會換掉整個 App bundle，`encoding.py`／`processing.py` 的改動會被覆蓋；合約就沒了。處理方式：

1. 跑 `python3 apply_v17_omlx_encoding.py`（它會自動讀 repo 的 `old/v1.6` 契約文字、留新的 `*.pre-v17.bak`）。
2. 跑 `python3 check_v17_omlx_encoding.py`，五項全 OK。
3. 重啟 oMLX server（`~/.omlx/bin/omlx serve`；本機 App 控制 socket 常不可用，直接 kill `omlx-server` 再以 `nohup ~/.omlx/bin/omlx serve > /tmp/omlx-serve.log 2>&1 &` 起）→ admin load 模型 → 冒煙三步（聊天／工具呼叫／JSON-only）。
4. 若 `apply` 說 anchor not found／count != 1：新版 oMLX 改了 `encoding.py` 結構，先停手，比對新舊檔再改腳本（不要硬套）。

回滾：把目標旁的 `encoding.py.pre-v17.bak`、`processing.py.pre-v17.bak` 蓋回去、重啟 server，就回到原版 oMLX。

## 驗收清單（本次實測）

- Prompt 層（bundled python 直測 `Processor.apply_chat_template`）：無 tools → 基本合約在、工具紀律不在；有 tools → 兩者在、工具 schema 在；輸出開頭為 `<｜begin▁of▁sentence｜><｜System｜>Reasoning Effort: 75 (...) \n\n\nOutput contract (no-pit-deepseek v1, DRAFT)...`。
- 線上冒煙（2026-12-16）：聊天 200；`get_weather` 工具呼叫回 `{"city": "台北"}` 正確；JSON-only 恰回 `{"ok": true}`；embedding 200。
- 未驗／待做：套合約後的 100 卷 v12 重跑（模板輪，看 turn-limit 18 掉多少）尚未做；長文保真度未另測。

## 範圍與維護

- 僅涵蓋 oMLX `deepseek_v41` 模型在 macOS 的路徑；其他引擎（Maya-DS、llama.cpp、vLLM）用各自主的契約／模板機制，不適用本目錄的 encoder patch。
- 此為 2026-12-16，oMLX 0.8.6rc2、Mac Studio 512G 的記載，不是跨版本保證；oMLX 更新後依上面 SOP 重套並重新冒煙。
- 不記錄私人路徑與金鑰；`OMLX_ADMIN_KEY` 走環境變數。

## 使用限制

- 來源層幫助選擇驗證方法，不表示每個條目都是上游缺陷。
- 沒有重跑全部 live 流程，歷史搜尋鏈未完整保留。
- 新問題先歸類再補來源；不要因相似錯誤碼套用過去根因。
