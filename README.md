# AlphaPulse

[![CI](https://github.com/SolidoAlpha/AlphaPulse/actions/workflows/ci.yml/badge.svg)](https://github.com/SolidoAlpha/AlphaPulse/actions/workflows/ci.yml)

Lightweight, zero-dependency Python CLI for monitoring **local Ollama AI endpoints** and **self-hosted HTTP services** with instant JSON or terminal output.

## Features
- **Ollama Node Probe:** Checks `/api/tags` to list installed models and measure response latency.
- **HTTP Service Checks:** Measures status code and latency across self-hosted apps.
- **Zero External Dependencies:** Runs on pure Python 3.10+ standard library.

## Quick Start
```bash
python alphapulse.py --ollama http://127.0.0.1:11434 --check http://127.0.0.1:7575
```
