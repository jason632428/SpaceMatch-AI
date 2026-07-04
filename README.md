# SpaceMatch AI — 產品開發全流程執行紀錄

> 依官方藍圖 8 大開發階段(Phase 0–7),由單一執行者兼任 13+ 職務逐階段跑完的完整交付物集合。
> **本資料夾為單一整理版,可整包分享給小組討論。**

## ▶️ 先開這個:[`index.html`](index.html) — Dashboard 總入口(一頁看完全局 + 點進所有東西)

其他入口:
**要開會討論 → [`discussion-pack.html`](discussion-pack.html)**(要決定什麼、議程、行動項、阻擋項 —— 一頁看完、可列印)
**看完整交付物 → [`talk.html`](talk.html)**(總目錄頁,含所有階段與外部連結的可點擊索引)
**了解哪些階段過早 → [`pre-dev-gate/phase-readiness-review.html`](pre-dev-gate/phase-readiness-review.html)**
**想現在就開跑 → [`can-start-now.html`](can-start-now.html)**(哪些可先實作、不會被討論結果推翻)
**看研究數據(有來源)→ [`research/deep-research-findings.html`](research/deep-research-findings.html)**(市場/競品/法遵桌面研究)

---

## 📌 目前狀態(給小組討論用)

> ⚠️ **重新審核後更正:** 先前把 Phase 0–7 全標「完成」並不正確。依「依賴關係 + 開發前關卡」重審,
> 只有 Phase 0–1(且需把模擬換真實)＋ Phase 2–3 的探索性工作是現在該做的;
> **Phase 4–7 屬過早,已改標「凍結 / 待關卡」。** 完整審核見 [`pre-dev-gate/phase-readiness-review.html`](pre-dev-gate/phase-readiness-review.html)。

### 各階段就緒度

| Phase | 判定 | 說明 |
|---|---|---|
| 0 策略 | 🔶 待驗證 | 可做,但市場數字為估算、Go 決策暫定 |
| 1 需求 | 🔶 待驗證 | Persona/旅程建立在模擬訪談,屬假設 |
| 2 UX/UI | ⚠️ 部分過早 | 低保真線框當探索 OK;視覺/設計系統定案過早 |
| 3 架構 | ⚠️ 部分過早 | 效能 PoC 合理;技術棧/微服務定案過早 |
| 4 開發 | ⛔ 過早/凍結 | 關卡 NOT READY,不該動工(現有為示意 spike) |
| 5 QA | ⛔ 過早/凍結 | 依賴 Phase 4;無真實產物可測 |
| 6 部署 | ⛔ 過早/凍結 | DPIA 未簽核就部署敏感資料 = 合規紅線 |
| 7 營運 | ⛔ 過早/凍結 | 無上線產品/真實用戶;數字為虛構示意 |

| 關卡 | 狀態 |
|---|---|
| 開發前關卡文件(PRD / Design Doc / DPIA / Metrics / **就緒度審核**) | ✅ 已備齊 |
| **Definition of Ready(可否進開發)** | 🚧 **NOT READY** |
| **開發實作(Phase 4 真實可跑版)** | ⏸ **凍結,待關卡通過 + 小組討論** |

### 進開發前的 3 個阻擋項(需小組處理)
1. 🚧 真實用戶研究(≥8 位受訪者)—— 目前為模擬,需真實訪談。
2. 🚧 市場數字(TAM/SAM/SOM)—— 目前為估算,需可查證來源。
3. 🚧 Privacy DPIA 尚未簽核 —— 位置 + 3D 空間資料屬高風險,需 DPO/法遵簽核。

> ⚠️ 誠實備註:Phase 4 程式碼為**示意骨架**(生成用模擬延遲,無真實 LLM/AR/DB);
> Phase 5 測試**已撰寫但尚未實際執行**(環境未裝 fastapi)。詳見 `phase5-qa/qa-report.html`。

---

## 📁 資料夾結構

```
SpaceMatch-AI/
├── discussion-pack.html              ← 開會先看(決策/議程/行動項)
├── can-start-now.html                ← 現在可先實作(不受影響)的清單
├── start-now-kit/                    ★ 可直接用的現成工具(解 3 個阻擋項)
│   ├── user-interview-kit.html       訪談腳本+篩選+記錄模板 → 解阻擋①
│   ├── market-research-plan.html     資料來源+TAM/SAM/SOM 模板 → 解阻擋②
│   └── compliance-kit.html           DPA檢核+同意文案+DSR → 解阻擋③
├── research/                         ★ 深度研究(有引用來源)
│   └── deep-research-findings.html   市場規模/競品/痛點/AR精度/法遵 + 來源清單
├── talk.html                         ← 完整交付物索引
├── README.md                         ← 本檔
│
├── pre-dev-gate/                     ★ 開發前關卡(Google-grade 文件)
│   ├── phase-readiness-review.html  ← 就緒度審核(先讀這份:哪些階段過早)
│   ├── PRD.html                      量化指標 + launch criteria + 簽核
│   ├── design-doc.html              替代方案分析 + rollback
│   ├── privacy-dpia.html            DPIA + STRIDE 威脅模型
│   └── metrics-okr-heart.html       OKR + HEART + 埋點規格
│
├── phase0-strategy/        🔶 待驗證
│   └── market-validation.html       TAM/SAM/SOM、競品矩陣、商業模式、Go/No-Go
├── phase1-discovery/       🔶 待驗證(建立在模擬訪談)
│   └── personas-and-journey.html    Persona、使用者旅程、MVP 範圍
├── phase2-design/          ⚠️ 部分過早(線框=探索;視覺定案過早)
│   └── wireframes.html              4 畫面線框 + 設計 Token
├── phase3-architecture/    ⚠️ 部分過早(PoC 合理;架構定案過早)
│   └── architecture.html            微服務架構圖 + 技術選型 + PoC
├── phase4-development/     ⛔ 凍結(關卡未過;現為示意 spike)
│   ├── backend/layout_service.py    FastAPI 串流生成服務
│   ├── db/match_workers.sql         PostGIS 10km 媒合查詢
│   └── app/LayoutScreen.tsx         React Native 佈局畫面
├── phase5-qa/              ⛔ 凍結(依賴 Phase 4)
│   ├── qa-report.html               測試/QA 報告(誠實版)
│   └── tests/test_layout_service.py 7 個 pytest(已寫,未執行)
├── phase6-deploy/          ⛔ 凍結(DPIA 未簽核=合規紅線)
│   ├── .github/workflows/deploy.yml 藍綠部署 CI/CD
│   ├── docker-compose.yml           全套後端
│   └── monitoring-dashboard.html    監控儀表板
└── phase7-ops/             ⛔ 凍結(無上線產品/真實用戶)
    └── analytics-dashboard.html     漏斗 + A/B 測試 + 迭代路線(數字為示意)
```

---

## 🔗 外部帳號產物(在你的帳號中)

| 產物 | 用途 | 連結 |
|---|---|---|
| Figma 設計檔 | Phase 2 · 4 畫面線框 | https://www.figma.com/design/bxOgr3Ceae7DPPFbbK4Wem |
| FigJam 白板 | Phase 3 · 系統架構圖 | https://www.figma.com/board/9mkzLf178vxvTBe4Lg72U0 |
| Notion 文件庫 | Phase 0/1 + PRD + DPIA 總覽 | https://app.notion.com/p/39252152fc018168b3e4fa037494b931 |
| Gamma 簡報 | 8 階段 pitch deck | https://gamma.app/docs/83s379mvgynf3e9 |

---

## ▶️ 怎麼看
- **快速總覽:** 用瀏覽器打開 `talk.html`。
- **給小組:** 直接把整個 `SpaceMatch-AI` 資料夾壓縮分享(HTML 皆為單檔、無外部相依,離線可開)。
- **開發:** 先別動 —— 等小組對上述 3 個阻擋項有共識後再啟動。

_整理日期:2026-07-03_
