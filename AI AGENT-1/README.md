# 🤖 LinkedIn AI Agent

<p align="center">
  <b>A Python-powered AI agent built with Ollama and custom tools.</b>
  <br>
  Exploring the fundamentals of AI agent engineering through LLM integration, tool calling, and autonomous function execution.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/LLM-Ollama-black?logo=ollama" />
  <img src="https://img.shields.io/badge/AI%20Agent-Tool%20Calling-purple" />
  <img src="https://img.shields.io/badge/Status-Completed-success" />
</p>

---

## 📌 About The Project

The **LinkedIn AI Agent** is my first code-based AI agent, developed using Python and locally running Large Language Models through Ollama.

The project focuses on understanding how AI agents work internally, particularly how an LLM interprets user requests, identifies suitable tools, executes Python functions, and generates responses.

Rather than relying entirely on pre-built agent frameworks, this project implements the fundamental agent execution logic using custom Python code.

## ✨ Features

| Feature | Description |
|---|---|
| 🧠 LLM Integration | Connects to locally running LLMs using Ollama. |
| 💬 Conversational Interface | Accepts user requests and generates responses. |
| 🔧 Custom Tools | Executes custom Python functions. |
| 📦 Tool Registry | Registers and manages available tools. |
| ⚙️ Tool Execution | Identifies and executes requested functions. |
| 📝 Text Analysis | Performs word, character, and average word-length analysis. |

## 🏗️ Agent Architecture

The agent follows a tool-calling execution cycle:

```mermaid
flowchart TD
    A["User Input"] --> B["AI Agent"]
    B --> C["LLM - Ollama"]
    C --> D{"Tool Required?"}
    D -->|Yes| E["Tool Registry"]
    E --> F["Execute Python Function"]
    F --> G["Return Tool Result"]
    G --> C
    D -->|No| H["Generate Final Response"]
    C --> H
    H --> I["User"]
```

## 🛠️ Tech Stack

<p>
  <img src="https://skillicons.dev/icons?i=python,vscode,git,github" />
</p>

- **Language:** Python
- **LLM Runtime:** Ollama
- **AI:** Large Language Models
- **Tool Integration:** Custom Python Functions
- **Tool Management:** JSON-based Tool Schemas

## 📂 Project Structure

```text
AI-Agent/
│
├── main.py              # Main agent logic and execution loop
│
├── text_tools.py        # Custom text-processing functions
│
├── tool_registry.py     # Tool registration and execution
│
└── README.md            # Project documentation
```

## 🔧 Available Tools

The agent currently supports the following custom tools:

| Tool | Functionality |
|---|---|
| `get_word_count` | Calculates the total number of words. |
| `get_character_count` | Calculates the total number of characters. |
| `get_average_word_length` | Calculates the average length of words. |

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd AI-Agent
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**
```bash
.venv\Scripts\activate
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

### 3. Install dependencies

Install the required Python packages used in the project:

```bash
pip install ollama python-dotenv
```

### 4. Set up Ollama

Download and install Ollama from:

https://ollama.com/

Pull a model that is available in your Ollama installation:

```bash
ollama pull llama3.2:3b
```

Make sure Ollama is running before starting the agent.

### 5. Run the agent

```bash
python main.py
```

## 📸 Project Screenshots

Add screenshots of your agent's execution here.

<p align="center">
  <i>Example: Add your terminal screenshots showing agent interaction and tool execution.</i>
</p>

<!-- Replace the paths below with your actual screenshots -->

<!--
<p align="center">
  <img src="screenshots/agent_execution.png" width="80%" alt="Agent execution"/>
</p>
-->

## 🎯 Learning Objectives

This project helped me understand:

- How LLMs interact with Python applications.
- How AI agent execution loops work.
- How tool calling works.
- How to create and register custom Python tools.
- How an agent identifies and executes functions.
- How to build an agent without depending entirely on pre-built frameworks.

## 🚀 Future Scope

This is Version 1.0 of my AI agent development journey.

Instead of adding every advanced capability into one project, I plan to progressively explore more advanced concepts through separate AI agent projects.

Some areas I aim to explore:

- Short-term and long-term memory.
- Advanced tool calling.
- Planning and reasoning.
- RAG integration.
- Multi-agent systems.
- Agent workflow orchestration.

## 👨‍💻 Author

**Mahesh**

Computer Science Engineering | AI & ML

Interested in AI Engineering, Machine Learning, LLMs, and Autonomous AI Agents.

---

<p align="center">
  <b>First AI Agent Project | Version 1.0</b>
  <br>
  <i>Learn by building. Improve with every agent. 🚀</i>
</p>
