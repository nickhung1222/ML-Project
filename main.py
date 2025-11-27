"""
RD-Agent 量化交易專案
Microsoft Research & Development Agent for Quantitative Trading
"""

def main():
    """
    RD-Agent 使用說明
    """
    print("""
╔══════════════════════════════════════════════════════════════╗
║           🚀 RD-Agent 量化交易自動化系統                      ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║  可用指令 (在終端機執行):                                     ║
║                                                              ║
║  1️⃣  量化因子+模型聯合優化 (推薦):                            ║
║      uv run rdagent fin_quant                                ║
║                                                              ║
║  2️⃣  自動因子挖掘:                                           ║
║      uv run rdagent fin_factor                               ║
║                                                              ║
║  3️⃣  自動模型優化:                                           ║
║      uv run rdagent fin_model                                ║
║                                                              ║
║  4️⃣  啟動監控 UI:                                            ║
║      uv run rdagent ui --port 19899                          ║
║                                                              ║
║  5️⃣  健康檢查:                                               ║
║      uv run rdagent health_check                             ║
║                                                              ║
╠══════════════════════════════════════════════════════════════╣
║  📋 環境配置 (.env 檔案):                                     ║
║     - OPENAI_API_KEY: OpenAI API 金鑰                        ║
║     - CHAT_MODEL: gpt-4o (預設)                              ║
║     - EMBEDDING_MODEL: text-embedding-3-small                ║
║                                                              ║
║  ⚠️  注意事項:                                                ║
║     - 執行會消耗 OpenAI API 額度                              ║
║     - 完整實驗約需 $10 USD                                    ║
║     - 使用 Qlib 資料 (A股/美股)                               ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
    """)


if __name__ == "__main__":
    main()


