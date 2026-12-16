# oMLX 安裝 no-pit-deepseek v1.7 合約（2026-12-16）

## 結論
- 「在模型目錄放 `chat_template.jinja`＋寫入 `tokenizer_config.json`」的通用路線，對 oMLX 的 `deepseek_v41` 模型**無效**（實測證明）。
- 正確位置是 oMLX App 內建的 Python 編碼器：`/Applications/oMLX.app/Contents/Resources/omlx/patches/deepseek_v41/encoding.py`（37,555 bytes，移植自 DeepSeek 官方 encoding.py）。
- 已用 v1.6 的模型面契約文字（`contract_v16.txt`＋`tool_v16.txt` 條件式）patch 兩處檔案並上線，冒煙全過。

## 為什麼 Jinja 路線無效
- `loading.py:498-505`：`PreTrainedTokenizerFast.from_pretrained(path)` 後包成 oMLX 自製 `Processor(tokenizer, config)`。
- `processing.py:146-150`：`Processor.__init__` 執行 `tokenizer.apply_chat_template = self.apply_chat_template`，直接蓋掉 HF tokenizer 的 Jinja 渲染。
- `deepseek_v41/` 目錄沒有任何一行讀 `chat_template.jinja`；模板是 Python 程式碼（`encoding.py` 的 `render_message`／`render_tools`）。
- 實驗：對一份帶 `chat_template: "{{ 'JINJA_MARKER_SHOULD_APPEAR' }}"` 的 toy tokenizer 目錄，純 HF tokenizer 渲染出 marker；oMLX `Processor.apply_chat_template` 輸出正常參考格式、marker 不存在。

## 安裝方式（已執行）
1. 備份：`*.pre-v17.bak`（目標目錄）＋ `*.orig`（`arhtur-opencode/ops/omlx-ds1214-v17/`）。
2. 腳本：`ops/omlx-ds1214-v17/apply_v17_omlx_encoding.py`（可 `--dry-run`）、`check_v17_omlx_encoding.py`。
3. `encoding.py`：加入 `NPDS_CONTRACT`／`NPDS_TOOL_CONTRACT` 常數；index 0 的 system message 之前加基本合約；有 tools 時在工具 schema 前加 `NPDS_TOOL_CONTRACT`。
4. `processing.py`：`Processor.apply_chat_template` 開頭一律補一個 leading system message（沒帶 system 也吃得到合約）。
5. 重啟 oMLX server（`~/.omlx/bin/omlx serve`，新 PID 24728）→ admin load 模型（約 50 秒）。
6. 冒煙（2026-12-16 16:2x）：一般聊天 200；`get_weather` 工具呼叫 200（參數正確）；JSON-only 回應恰為 `{"ok": true}`；embedding 200。

## Prompt 層驗證（bundled python 直測）
- 無工具：`base contract=True`、`tool contract=False`、工具 schema=False。
- 有工具：`base contract=True`、`tool contract=True`、schema=True。
- 開頭序列：`<｜begin▁of▁sentence｜><｜System｜>Reasoning Effort: 75 (...) \n\n\nOutput contract (no-pit-deepseek v1, DRAFT)...`

## 注意事項
- oMLX App 更新會覆蓋 App bundle 內檔案：更新後重跑 `apply_v17_omlx_encoding.py`＋`check_v17_omlx_encoding.py`＋重啟 server。
- 腳本冪等：已含 `NPDS_CONTRACT` 就拒絕重 patch（不會疊兩份）。
- 合約文字用 v1.6 版原文（與 Maya 測過的 102/105 同一份文字）；v1.7 的 `contract_v17.txt` 只是 oMLX 部署備忘，未注入模型。
- 模型面合約從此對所有 oMLX `deepseek_v41` 請求生效（本機只有 1214 這個模型）。
- 副作用：所有請求多約 5.5KB 系統文字，TTFT 影響在噪聲級（小 prompt TTFT 0.1–0.3 秒仍成立）。
