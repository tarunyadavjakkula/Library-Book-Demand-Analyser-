# 🤖 AgentKit: General-Purpose AI Automation Framework

This project is a powerful **Agentic AI Framework** designed to perform any kind of automation task using a library of specialized tools. 

The **Library Book Demand Analyser** is a featured automation built within this framework to demonstrate its data processing and reporting capabilities.

## 🚀 Overview

This project features a **General-Purpose Agentic AI** built with **AgentKit Studio**. While currently configured for library analysis, the core engine is a **versatile tool-user** capable of performing virtually any data processing, file management, or reporting task by leveraging a library of over 90+ built-in tools.

Using the **Gemma:2b** local model, the agent can autonomously plan, reason, and execute multi-step workflows to achieve complex goals.

## ✨ Features

- **Automated Analysis**: Replaces manual data processing with a single AI-driven command.
- **Dynamic Updates**: Analyzes the latest data from `library_data.csv` every time it runs.
- **Versatile Intelligence**: The agent can be repurposed for any task (like email drafting, code generation, or PDF analysis) by providing different tools and goals.
- **Professional Reporting**: Generates a clean markdown report in the `output/` directory.
- **Localized Content**: Optimized for analyzing diverse book datasets, including international and Indian titles.

## 🛠️ Project Structure

- `agentkit.py`: The core Agent framework.
- `tools.py`: Contains the specialized `analyze_library_demand` tool.
- `library_run.py`: A standalone runner script for the automation.
- `api.py`: Backend server for the AgentKit Studio UI.
- `input/library_data.csv`: The source dataset for book records.
- `output/library_demand_report.md`: The generated output report.

## 🏃 Getting Started

### 1. Prerequisites
- [Ollama](https://ollama.com/) installed and running.
- Gemma 2B model pulled: `ollama pull gemma:2b`

### 2. Run with Script
```bash
python library_run.py
```

### 3. Run with AgentKit Studio UI
1. Start the server:
   ```bash
   python api.py
   ```
2. Open [http://127.0.0.1:8000](http://127.0.0.1:8000)
3. Select the **Library Book Demand Analyzer** automation and click **Run**.

## 📝 License

Distributed under the MIT License. See `LICENSE` for more information.

---
Built by Tarun Yadav Jakkula for the AgentKit Hackathon.