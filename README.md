<div align="center">

# 🤖 AI-Powered IT Support Agent
### Exploring OpenAI Agents SDK, Python Function Calling, Tool Orchestration & Multi-Agent Handoffs

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![OpenAI Agents SDK](https://img.shields.io/badge/OpenAI-Agents_SDK-412991?style=for-the-badge&logo=openai&logoColor=white)](https://github.com/openai/openai-agents-python)
[![Architecture](https://img.shields.io/badge/Architecture-Multi--Agent-FF6B6B?style=for-the-badge)](#%EF%B8%8F-system-architecture)
[![License](https://img.shields.io/badge/License-MIT-success?style=for-the-badge)](LICENSE)

**Building practical AI agents using Python, the OpenAI Agents SDK, and Google Antigravity IDE**

[Overview](#-overview) • [Architecture](#-system-architecture) • [Quick Start](#-step-1-environment-setup) • [Implementation](#-step-3-build-python-functions) • [Multi-Agent](#-step-7-multi-agent-orchestration) • [Roadmap](#-future-enhancements)

</div>

---

## 📌 Overview

Traditional chatbots only generate text. **Agentic AI** takes action.

This project demonstrates how to build an **AI-Powered IT Support Agent** using **Python** and the **OpenAI Agents SDK**. The agent interprets natural-language employee IT requests, identifies the required action, invokes Python functions registered as tools via `@function_tool`, processes tool outputs, and produces a clear, grounded response.

### Example Use Case
An employee submits a request such as:
> *"Check Jira issue KAN-102 and create a support ticket because it is blocked."*

The system executes a structured workflow:
1. **Understands intent** from the employee's request.
2. **Extracts parameters** such as the Jira issue ID (`KAN-102`) and reason (`blocked`).
3. **Invokes a Python tool** to check the current issue status.
4. **Evaluates the returned status** (`Blocked`).
5. **Invokes a second Python tool** to create a support ticket when requested.
6. **Returns a final response** grounded strictly in tool outputs.

> **Note:** This prototype uses simulated Jira lookup data and mock ticket creation so you can test orchestration safely without connecting to a live production Jira instance.

---

## 🎯 Project Objectives

* Understand how autonomous AI agents differ from standard prompt-response chatbots.
* Expose standard Python functions as LLM-callable tools using `@function_tool`.
* Separate pure business logic from AI orchestration for clean testing and maintainability.
* Understand the model-to-SDK execution loop across tool calls and final synthesis.
* Implement **Multi-Agent Orchestration** using **Handoffs** between specialized agents.
* Establish a clean foundation for enterprise IT automation and observability.

---

## 🛠️ Technology Stack

| Layer / Tool | Purpose |
| :--- | :--- |
| **Python 3.10+** | Core programming language and async runtime (`asyncio`) |
| **OpenAI Agents SDK** | Agent definitions, `@function_tool`, `Runner`, handoffs, and tracing |
| **OpenAI API** | Underlying language model inference and tool-call reasoning |
| **Google Antigravity IDE** | Local development and project workspace environment |
| **`python-dotenv`** | Environment variable loading from `.env` |
| **Git & GitHub** | Version control, documentation, and repository sharing |

---
