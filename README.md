# CineMind — AI 電影分析與視覺文化探索平台

## 專案介紹

CineMind 是一個結合生成式 AI 與電影研究的互動式平台，使用者可以透過 AI 探索電影的故事、文化背景、歷史脈絡與視覺風格。

## 核心功能

1. **單部電影分析**：分析電影的故事、主題、文化與歷史背景。
2. **電影比較**：比較兩部電影的敘事方式、視覺風格與文化意涵。
3. **AI 電影推薦**：根據使用者的觀影偏好推薦電影。

## 使用技術

- Python
- Streamlit
- Ollama
- Qwen 3 8B

## 專案特色

本專案使用本機 AI 模型進行文字生成，不需要依賴付費 API。透過電影分析與比較功能，讓生成式 AI 成為探索電影文化與影像知識的輔助工具。

## 執行方式

安裝所需套件：

```bash
pip install -r requirements.txt
```

確認已安裝並啟動 Ollama，且已下載 `qwen3:8b` 模型。

啟動網頁：

```bash
streamlit run app.py
```

## 開發者

CineMind Project