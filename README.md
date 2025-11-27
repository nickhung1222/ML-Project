# 🚀 RD-Agent 量化交易專案

使用 Microsoft RD-Agent 進行自動化量化因子挖掘與模型優化。

## 📋 環境需求

- Python 3.12+
- Docker
- OpenAI API Key

## 🛠️ 安裝

```bash
# 安裝依賴
uv sync

# 健康檢查
uv run rdagent health_check
```

## ⚙️ 設定

在 `.env` 檔案中設定：

```env
OPENAI_API_KEY=your_openai_api_key
CHAT_MODEL=gpt-4o
EMBEDDING_MODEL=text-embedding-3-small
```

## 🎯 使用方式

### 1. 量化因子+模型聯合優化 (推薦)
```bash
uv run rdagent fin_quant
```

### 2. 自動因子挖掘
```bash
uv run rdagent fin_factor
```

### 3. 自動模型優化
```bash
uv run rdagent fin_model
```

### 4. 啟動監控 UI
```bash
uv run rdagent ui --port 19899
```

## 📊 RD-Agent 功能

| 功能 | 說明 |
|------|------|
| `fin_quant` | 因子與模型聯合優化 |
| `fin_factor` | 自動發現有效因子 |
| `fin_model` | 自動優化模型架構 |
| `ui` | 視覺化監控介面 |

## ⚠️ 注意事項

- 執行會消耗 OpenAI API 額度（約 $10 USD/實驗）
- 使用 Qlib 資料（A股/美股為主）
- 需要 Docker 執行環境

## 📚 參考資料

- [RD-Agent GitHub](https://github.com/microsoft/RD-Agent)
- [RD-Agent 文件](https://rdagent.readthedocs.io/)
- [Qlib 量化平台](https://github.com/microsoft/qlib)
