# AI-LAB — Multi-Agent Research Orchestration Framework

## Overview

AI-LAB is a research orchestration system that coordinates multiple specialized AI agents to plan, execute, and synthesize complex research tasks. The framework uses Claude as its planning and synthesis engine while distributing sub-tasks to purpose-built agents (web search, local LLM, file operations).

## Tech Stack

- **Language**: Python
- **AI Models**: Anthropic Claude (`claude-sonnet-4`), Ollama (`llama3` — local fallback)
- **APIs**: Anthropic API, DuckDuckGo Search
- **Architecture target**: FastAPI

## Architecture

```
main.py
└── Orchestrator/task_manager.py   ← Claude-powered planning & synthesis
    ├── agents/researcher_web.py   ← Web search agent
    ├── agents/researcher_ollama.py ← Local LLM agent
    └── tools/
        ├── web_search.py          ← DuckDuckGo integration
        └── file_ops.py            ← Workspace file management
```

## How It Works

1. A research goal is passed to `TaskManager`
2. Claude decomposes the goal into structured JSON subtasks
3. Tasks are dispatched to registered agents (web search or local LLM)
4. Agent outputs are collected and fed back to Claude for synthesis
5. Final answer is written to the workspace as a Markdown document

## Key Features

- **Claude-powered task decomposition** — breaks high-level goals into actionable subtasks
- **Dynamic agent registration** — agents matched to tasks by capability at runtime
- **Conversation history management** — multi-turn context across planning and synthesis
- **Result synthesis** — aggregates agent outputs into a cohesive final answer
- **Workspace output** — results written as Markdown files for review

## Getting Started

```bash
pip install anthropic ollama duckduckgo-search
python main.py
```

Set your `ANTHROPIC_API_KEY` environment variable before running.

## Status

Active development — agent-orchestrator connection in progress.
