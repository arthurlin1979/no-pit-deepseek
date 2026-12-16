# v1.7 QUICKSTART（1214＋oMLX，Mac）

核對日期：2026-12-16

1. 下載：oMLX admin → `POST /admin/api/hf/download {"repo_id":"Jundot/DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp"}`（422G，原生任務自動驗收＋註冊；本記載 42MB/s 約 100 分鐘）。
2. 載入：`POST /admin/api/models/DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp/load`。oQh v2 報錯先重啟 oMLX server（舊行程跑舊碼）。
3. 套參數：`OMLX_ADMIN_KEY=<key> python3 omlx/apply_v17_omlx.py`（KV4／MTP8／512K／engram SSD offload）。
4. 驗收：`python3 omlx/check_v17_omlx.py`＋一次 chat 冒煙（同發測速，預期 TG ~41、TTFT <0.3s）。
5. 合約：`python3 omlx/apply_v17_omlx_encoding.py`（patch oMLX App bundle 的 `patches/deepseek_v41/encoding.py`＋`processing.py`；`--dry-run` 先看）→ `python3 omlx/check_v17_omlx_encoding.py` → 重啟 oMLX server＋重載模型 → 冒煙（聊天／工具呼叫／JSON-only）。oMLX 更新後重跑一次（會覆蓋）。

## 使用限制

- 數字是 2026-12-16 Mac Studio 512G＋oMLX 0.8.6rc2 的記載，不是跨機保證。
- 422G 權重＋engram SSD offload 是前提；記憶體不足的機器不要照抄。
