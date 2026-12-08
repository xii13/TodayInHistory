# 開發紀錄 #05：第一次 git commit

- 日期：2026-12-09
- 對應 PRD 章節：無（版本控制）
- 開發階段：Day 1 環境設定（補強）
- 任務狀態：已完成

## 1. 任務目標

把目前的專案檔案做第一次 commit，建立第一個可以回復的版本。

## 2. 檔案異動總覽

| 檔案 | 動作 | 摘要 |
|---|---|---|
| `devlog/2026-12-09_05_first-commit.md` | 新增 | 本次紀錄 |
| `devlog/README.md` | 修改 | 新增 #05 索引列 |
| `devlog/2026-12-09_04_git-init.md` | 修改 | 待辦「第一次 commit」打勾 |

本次 commit 納入的檔案：`.gitignore`、`CLAUDE.md`、`TodayInHistory_PRD.md`、`devlog/`（含本紀錄）、`requirements.txt`、`style.css`。

## 3. 各檔案修改內容

### `devlog/2026-12-09_04_git-init.md`（修改）

- 做了什麼：第 7 節待辦「第一次 commit」改為已完成。
- 為什麼這樣做：本次任務完成了該待辦。

## 4. 執行與測試紀錄

| 指令 | 結果 |
|---|---|
| `git config user.name`／`user.email` | 已設定（由使用者自行設定，紀錄不寫出內容） |
| `git add .` | 將上述檔案加入暫存區 |
| `git commit` | 見 `git log`，commit 訊息為「初始化專案：PRD、開發規則與開發紀錄」 |

- 實際觀察：commit 前紀錄先寫好，所以本紀錄也包含在第一次 commit 裡。
- 未通過或未測試的項目：無。

## 5. 重要發現與決策

- 發現：電腦原本沒有設定 git 作者資料，使用者已自行用 `git config --global` 設定。
- 決策：進行第一次 commit。（使用者確認）

## 6. 與 PRD 的差異

無。

## 7. 已知問題與待辦

- [ ] 開始第一個開發小任務（建議：`app.py` 最簡單的 Streamlit 頁面）

## 8. 產出檔案

無。
