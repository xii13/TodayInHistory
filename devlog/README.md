# 開發紀錄索引

撰寫格式請依照 [TEMPLATE.md](TEMPLATE.md)。

| # | 日期 | 任務 | 異動檔案 | 狀態 |
|---|---|---|---|---|
| 01 | 2026-12-08 | [建立開發紀錄制度、還原台灣蒐集器](2026-12-08_01_devlog-setup.md) | devlog/、collect_taiwan.py、data/raw/taiwan_history.json | 已完成 |
| 02 | 2026-12-08 | [在 CLAUDE.md 寫入開發規則](2026-12-08_02_claude-md-rules.md) | CLAUDE.md | 已完成 |
| 03 | 2026-12-09 | [清除程式碼，準備重頭開發](2026-12-09_03_reset-code.md) | 全部 .py、data/raw/*.json、prompts/history_filter_prompt.txt | 已完成 |
| 04 | 2026-12-09 | [初始化 git repo](2026-12-09_04_git-init.md) | .git/ | 已完成 |
| 05 | 2026-12-09 | [第一次 git commit](2026-12-09_05_first-commit.md) | devlog/ | 已完成 |
| 06 | 2026-12-09 | [建立最簡單的 Streamlit 頁面](2026-12-09_06_app-title.md) | app.py | 已完成 |
| 07 | 2026-12-09 | [加入月份與日期下拉選單](2026-12-09_07_date-selectors.md) | app.py | 已完成 |
| 08 | 2026-12-09 | [日期預設為今天、移除「你選擇的是：」](2026-12-09_08_default-today.md) | app.py | 已完成 |
| 09 | 2026-12-09 | [加入三張內容卡片（空狀態）](2026-12-09_09_three-cards.md) | app.py | 已完成 |
| 10 | 2026-12-09 | [限制畫面為手機寬度](2026-12-09_10_phone-width.md) | style.css、app.py | 已完成 |
| 11 | 2026-12-09 | [改為手機桌面小工具版面（第一步：版面順序）](2026-12-09_11_widget-layout.md) | app.py | 已完成 |
| 12 | 2026-12-09 | [月份與日期選單並排成一列](2026-12-09_12_selectors-row.md) | app.py | 已完成 |
| 13 | 2026-12-09 | [手機螢幕外觀（第二步 2a）](2026-12-09_13_phone-screen.md) | style.css | 已完成 |
| 14 | 2026-12-09 | [加入手機狀態列、隱藏 Streamlit 選單列（第二步 2b）](2026-12-09_14_status-bar.md) | app.py、style.css | 已完成 |
| 15 | 2026-12-09 | [小工具便利貼樣式（第三步 3a）](2026-12-09_15_widget-style.md) | app.py、style.css | 已完成 |
| 16 | 2026-12-09 | [縮小狀態列上方空白、選單改為紙張色（第三步 3b-1）](2026-12-09_16_spacing-select.md) | style.css | 已完成 |
| 17 | 2026-12-09 | [段落標題改為鼠尾草綠小標籤（第三步 3b-2）](2026-12-09_17_section-tags.md) | app.py、style.css | 已完成 |
