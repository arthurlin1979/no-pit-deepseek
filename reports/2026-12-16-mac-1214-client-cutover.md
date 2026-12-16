# Mac DeepSeek 1214 客戶端切換（opencodex／opencode／openclaw）（2026-12-16）

## 目標
把三個客戶端原本指向 Mac DeepSeek 1017（oQ2.5e）的設定，換成 Mac DeepSeek 1214（oQ2.5h-ngram）；驗證三邊實際可呼叫。

## 模型與服務端
- oMLX 模型：DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp（422 GB；oMLX 模型 id／alias `ds41-1214-oQ2h`；max_model_len 524288）。
- 設定：512K context、KV 4-bit、MTP depth 8、Engram SSD offload、thinking budget 2048、別名 `ds41-1214-oQ2h`。
- 合約：oMLX `deepseek_v41` encoder 現行 v1.7＋v1.8（check_v17 5 項、check_v18 7 項全綠）。

## 各客戶端變更

### 1) opencodex（proxy :10100）
- 檔案：`~/.opencodex/config.json`（備份 `config.json.bak-20261216-mac1214`）。
- `providers.mac.modelAliases`：移除 `ds4-oQ2.5e → mac-ds4.1-oQ2.5e`；新增 `ds41-1214-oQ2h → mac-ds4.1-oQ2h`。
- 重啟：`ocx restart`（proxy PID 18425 新啟動）。
- 驗證：`POST http://127.0.0.1:10100/v1/chat/completions`，model=`mac-ds4.1-oQ2h` → HTTP 200，回「測試成功」；原始 id `mac/ds41-1214-oQ2h` 也 200。

### 2) opencode（CLI／serve :3000）
- 檔案：`~/.config/opencode/opencode.json`（備份 `opencode.json.bak-20261216-mac1214`）。
- `provider.mac.models`：移除 `mac-ds4.1-oQ2.5e`；新增 `mac-ds4.1-oQ2h`，name 同名、attachment true、reasoning true、modalities text/image、limit context 524288／output 32768。
- 驗證：`opencode models | grep mac` 列出 `mac/mac-ds4.1-oQ2h`；`opencode run -m mac/mac-ds4.1-oQ2h "只回四個字：測試成功"` → RC=0，回「測試成功」。

### 3) openclaw（gateway）
- 檔案：`~/.openclaw/openclaw.json`（備份 `openclaw.json.bak-20261216-mac1214`）。
- `models.providers.omlx.models`：舊條目 id `ds4-oQ2.5e`／name `mac-ds4.1-oQ2.5e`／contextWindow 262144 → id `ds41-1214-oQ2h`／name `mac-ds4.1-oQ2h`／contextWindow 524288（maxTokens 32768、text＋image、params 不變）。
- `agents.defaults.models` key：`omlx/ds4-oQ2.5e` → `omlx/ds41-1214-oQ2h`（alias `ds41-mac` 不變）。
- `agents.defaults.modelPolicy.allow` 與 `agents.entries.main.modelPolicy.allow`：舊 id → `omlx/ds41-1214-oQ2h`。
- 重啟：`openclaw daemon restart`（LaunchAgent gui/501/ai.openclaw.gateway；connectivity check ok，listening 127.0.0.1:18789）。
- 驗證：`openclaw models list` 顯示 `omlx/ds41-1214-oQ2h  text+image 524k  yes yes  configured,alias:ds41-mac`。

## 名稱對照
| 客戶端 | 使用的模型名 |
|---|---|
| opencodex 別名路由 | `mac-ds4.1-oQ2h`（上游 id `ds41-1214-oQ2h`） |
| opencode | `mac/mac-ds4.1-oQ2h`（provider key `mac`、model key `mac-ds4.1-oQ2h`） |
| openclaw | `omlx/ds41-1214-oQ2h`（display name `mac-ds4.1-oQ2h`；alias `ds41-mac`） |

- 舊名 `mac-ds4.1-oQ2.5e`（及 `ds4-oQ2.5e`）已從三個設定移除；舊 session／快捷需改選新名。OpenChamber 或 UI 若仍顯示舊清單，重開客戶端一次即可。
- opencodex config 內其他舊歷史紀錄（`models.removed` 等）不影響路由，未動。

## 證據與邊界
- 全部驗證於 2026-12-16（約 21:44–21:46）在本機執行；測試 prompt「只回四個字：測試成功」實際回覆「測試成功」。
- 三份設定均有 `.bak-20261216-mac1214` 備份可回滾；改動只涉及模型條目，未動其他 provider。
- 本機 live oMLX 合約維持 v1.8（check 5＋7 全綠），未因本次切換改動。

## 實測速度（2026-12-16，切換後驗證）
- 直連 oMLX（1,535 prompt tokens、首發冷啟動）：TTFT 5.15 秒（prefill 約 298 tok/s）、decode 37.5 tok/s。
- 走 opencodex 別名 `mac-ds4.1-oQ2h`（1,559 prompt tokens、部分快取）：TTFT 0.84 秒、decode 42.2 tok/s。
- 長文冷 prefill（今日稍早、零快取、引擎自報）：61K tokens／57 秒 ≈ 1,072 tok/s；111K／125 秒 ≈ 887 tok/s。
- 上下文上限 524,288；以上為本機實測，非跨機保證。
