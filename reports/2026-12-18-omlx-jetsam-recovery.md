# Mac oMLX 停止服務事故與復原（2026-12-17～2026-12-18）

## 結論

Mac oMLX 的內嵌推論 server（port 8000）於 **2026-12-17 20:34:47** 被 macOS 系統級 jetsam（記憶體耗盡保護）終止，不是程式 bug 或模型損毀。oMLX App 本身仍存活，但 App 不會自動要把 server 拉回來。12/18 00:27–00:29 已重啟 App/server、載入 DeepSeek 1214 模型並驗證 HTTP 200 可回答；同時把 oMLX 熱快取上限從 160GB 降到 64GB，避免在系統仍有其他大戶時再次撞牆。

## 事發原因（證據）

- `~/.omlx/logs/server.log` 最後一行停在 2026-12-17 20:34:18（整天只有 `GET /v1/models → 401` 探測紀錄，沒有 Python traceback 或 crash report）。
- `/Library/Logs/DiagnosticReports/JetsamEvent-2026-12-17-203500.ips`：
  - memoryStatus 顯示 free pages 只剩 946、`compressorSize` 約 9.64M pages；系統發生 `JETSAM_REASON_MEMORY_VMCOMPRESSOR_SPACE_SHORTAGE`，一次 jettison 420 個程序、56 個 compressor-space-shortage。
  - 最大程序是 oMLX 的內嵌 `python3.11`（pid 83696）：**277.2GB**；其次是 `fseventsd`（pid 102）**65.8GB** 與 Docker Desktop 的 `com.apple.Virtualization.VirtualMachine`（pid 45026）**48.3GB**。
  - 20:34:48 unified log 顯示 pid 83696 的 XPC 連線失效退出。
- 同一天 20:33–20:34 之前 oMLX 仍在服務 DeepSeek 1214 請求（`~/.omlx/usage.sqlite3` 最後條目為 `DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp`，20:00 小時桶 61 requests）。
- 這不是首次：`/Library/Logs/DiagnosticReports/` 另有 `JetsamEvent-2026-12-14-204921.ips`，屬重複性記憶體壓力。
- 實體 RAM 512GB（`hw.memsize` 549,755,813,888）；事發時磁碟只剩約 71GB、swap 僅 1GB。

## 本次處理

1. 備份 `~/.omlx/settings.json` 為 `settings.json.bak-20261218-memfix`。
2. 將 `cache.hot_cache_max_size` 從 `160GB` 下調為 `64GB`（其餘設定未動）。
3. 結束卡住的 oMLX App（PID 79399；AppleScript quit 被取消，送 SIGTERM 後退出），移除 stale `control.sock`。
4. 以 `~/.omlx/bin/omlx start --no-wait --timeout 90` 重新啟動 App 與 managed server；新 PID：App 89565、`omlx-server` 89566。
5. 直接呼叫 `/v1/chat/completions`（model `ds41-1214-oQ2h`，帶 `settings.json` 的 auth key）觸發模型載入：
   - 首次載入耗時 51.7 秒，HTTP 200，完成載入（`loaded_count=1`）。
   - 以 `max_tokens=200` 再測，HTTP 200、`finish_reason=stop`、content = `pong`。
6. v1.7／v1.8 oMLX patch 檢查通過（`check_v17_omlx_encoding.py`、`check_v18_addendum.py` 全 OK）。

## 復原後狀態（2026-12-18 00:31 CST）

- `http://127.0.0.1:8000/health`：`status=healthy`、`default_model=DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp`、`loaded_count=1`、`current_model_memory≈230GB`、`pid=89566`。
- 以 auth key 呼 `GET /v1/models` 回 8 個模型（含 `ds41-1214-oQ2h`、`mac-qwen3.8`、`mac-qwen4` 等）。
- 程序記憶體：`omlx-server` 213GB RSS；`Virtualization.VirtualMachine` 67.2GB；`fseventsd` 56.0GB；free pages 約 780 萬（系統記憶體壓力已解除）。
- LiteLLM liveliness 200；LiteLLM `litellm-proxy` 未重啟。
- oMLX log 重啟後不再有模型錯誤；仍有每 30 秒一次的 `GET /v1/models → 401`，lsof 追到來源是 **OpenCode 程序 PID 31011**（本地），不是先前猜測的 OpenClaw；屬無害探測噪音，未改 OpenCode 設定。

## 尚未處理／待決

- **`fseventsd` 55.6GB RSS 未回收**：root 程序，非 sudo 無法重啟；需要找時間重開 Mac（或由有權限者處理）。重開後即可把這 55GB 還給系統。
- **Docker Desktop VM 67GB**：目前有 GitLab runner build containers 在跑，未重啟 Docker 以免中斷 CI；可日後評估縮小 VM 記憶體上限。
- **磁碟 97%（剩 72GB）**、swap 1GB：未變更。
- 未加自動 watchdog；事故期間 oMLX App 存活但有 server 起不來，建議之後再評估 watchdog（需避免 OOM 迴圈）。
- `~/.omlx/proxy.py`（8001，舊 launchd proxy）仍存活；它只管舊 JSON-extraction 流程，LiteLLM 直接用 8000，不影響本次復原。

## 備份

- `~/.omlx/settings.json.bak-20261218-memfix`
