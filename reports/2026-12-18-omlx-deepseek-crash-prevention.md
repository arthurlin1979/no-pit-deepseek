# Mac oMLX DeepSeek 死當原因與預防檢討（2026-12-18）

## 結論

2026-12-17 20:34:47 的 Mac oMLX（DeepSeek-V4.1-Flash-1214）死當不是程式 bug，而是 **macOS 系統級 jetsam 因記憶體／VM compressor 空間耗盡而終止 server**。當時 oMLX 佔 277.2GB、`fseventsd` 洩漏 65.8GB、Docker VM 佔 48.3GB，free pages 只剩 946，磁碟只剩約 71GB；oMLX App 本體存活，但內嵌 server 死後不會自動重啟。

目前已經用「熱快取上限 160GB→64GB」與重開機（清掉 `fseventsd` 洩漏）大幅降低風險；**但還有兩個洞未補**：oMLX 記憶體防護仍是 `aggressive`、且沒有自動恢復 watchdog。本次只做檢討與查證，**尚未變更任何設定**。

## 事發原因（既有證據整理）

- 時間：2026-12-17 20:34:47。
- `~/.omlx/logs/server.log` 最後停在 20:34:18，無 traceback／crash report，屬外部終止。
- `/Library/Logs/DiagnosticReports/JetsamEvent-2026-12-17-203500.ips`（事發當時讀取；後續系統更新清理後目前已不在目錄）：
  - free pages 僅 946，`compressorSize` 約 9.64M pages，發生 `JETSAM_REASON_MEMORY_VMCOMPRESSOR_SPACE_SHORTAGE`，一次 jettison 420 個程序。
  - 最大程序：oMLX 內嵌 `python3.11`（pid 83696）**277.2GB**；`fseventsd` **65.8GB**；Docker Desktop `com.apple.Virtualization.VirtualMachine` **48.3GB**。
- 同為重複性記憶體壓力：12/14 亦有前例（見 `2026-12-18-omlx-jetsam-recovery.md`）。
- 系統 512GB RAM；事發時磁碟約剩 71GB、swap 僅 1GB。

## 目前已改善的狀態（2026-12-18 03:33 CST 實測）

- `cache.hot_cache_max_size`：160GB → **64GB**（`~/.omlx/settings.json`，備份 `.bak-20261218-memfix`）。
- 重開機後 `fseventsd` RSS 已回到約 **0.02GiB**（原本 65.8GB）。
- 磁碟可用空間 **405GiB**（78% used；先前回報 176GiB，現已進一步回收）。
- oMLX `/health`：`healthy`、`loaded_count=1`、`default_model=DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp`、`pid=791`。
- 程序記憶體：
  - `omlx-server` RSS **202.21GiB**（health `current_model_memory` = 230,111,718,952 bytes ≈ **214.3GiB**）。
  - Docker VM RSS **46.94GiB**。
- 系統記憶體 free **58%**；`vm.swapusage` total/used/free 皆 0（目前沒有 swap 壓力）。
- 另確認 `/Library/Logs/DiagnosticReports/JetsamEvent-2026-12-18-024844.ips`（02:48）只是 3 個系統小 daemon 的 `per-process-limit`，當時 free pages 32.3M（約 492GiB），與 oMLX 無關。

## 還有什麼風險

### 1. 記憶體防護等級仍是 `aggressive`

目前 `~/.omlx/settings.json`：

- `memory.memory_guard_tier = aggressive`
- `memory.memory_guard_custom_ceiling_gb = 0.0`
- `memory.prefill_memory_guard = true`

`aggressive` 只保留約 2%（此機上限 4GiB）給系統，並允許把其他 App 最多一半的 active memory 壓入 compressor；上次死因正是 VM compressor 空間不足。它不是完全沒防護，而是對這台「512GB＋230GB 模型＋Docker」的機器太積極。

建議改為 **`custom`，上限 360GiB**：

- 目前模型約 214GiB＋熱快取 64GiB ≈ 278GiB，尚有約 82GiB headroom 才碰到 soft threshold（90% = 324GiB）。
- 360GiB 上限仍留約 152GiB 給 macOS、Docker 與其他 App。
- 此設定可透過官方 admin API 即時套用（`POST /admin/api/global-settings`），不需要重啟 server；上線前先備份 settings。

### 2. 沒有 oMLX 自動恢復 watchdog

- oMLX App 開機登入後會啟動，但內嵌 `omlx-server` 被 jetsam 殺掉後，App 不會自動把 server 拉回來。
- 建議新增 LaunchAgent（每 60 秒執行）：
  1. `GET http://127.0.0.1:8000/health` 檢查，需為 `status=healthy`。
  2. 連續兩次失敗才動作，避免瞬間誤判。
  3. 重啟前檢查系統記憶體 free 門檻（例如低於 20% 不重啟，只記錄與發出通知）。
  4. 先嘗試 `~/.omlx/bin/omlx start --no-wait --timeout 90`，必要時 `restart`。
  5. 退避機制：30 分鐘內最多嘗試 3 次，避免 OOM 重啟迴圈。
  6. 動作與結果寫入 watchdog log，異常／恢復發 macOS 通知。

### 3. 其他可選（非立即必要）

- **Docker VM 記憶體**：`MemoryMiB = 66048`（約 64.5GiB），`SwapMiB = 2048`；實際運作 RSS 約 47GiB。可考慮降到 48GiB，但需重啟 Docker，可能影響 GitLab runner／CI；建議找低峰時段再做。
- **監控告警**：可把 oMLX `/health` 與 RSS（例如 > 300GiB 告警）加入現有 `infra-alert` 每 5 分鐘巡檢。
- **磁碟／swap 餘裕**：目前磁碟 405GiB free、swap 0；仍建議保持至少數十 GiB 磁碟餘裕，避免未來需要動態 swap 時沒有空間。

## 本次未動項目

- 未改 `memory_guard_tier`、未改 Docker 設定、未新增 LaunchAgent、未動 LiteLLM。
- 以上預防措施待使用者選擇後再實施。

## 建議實施順序

1. 先把 `memory_guard_tier` 改為 `custom`／`360`（即時生效，不用重啟）。
2. 安裝 oMLX watchdog（LaunchAgent＋退避＋記憶體門檻）。
3. 視需要再加 infra-alert 告警，以及評估 Docker VM 降記憶體。

## 相關檔案

- 前次事故復原報告：`reports/2026-12-18-omlx-jetsam-recovery.md`
- 本次實測讀取的設定：`~/.omlx/settings.json`
- 設定備份：`~/.omlx/settings.json.bak-20261218-memfix`
- oMLX patch 檢查：`ops/omlx-ds1214-v17/`
