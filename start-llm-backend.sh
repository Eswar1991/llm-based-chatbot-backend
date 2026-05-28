#!/usr/bin/env bash

set -e

cd "$(dirname "$0")"

if [ ! -d ".venv" ]; then
  echo "❌ .venv not found in llm-based-chatbot-backend"
  echo "Create it first with: python -m venv .venv"
  exit 1
fi

source .venv/bin/activate

echo "🔎 Checking Ollama..."
if ! curl -s http://localhost:11434/api/tags >/dev/null 2>&1; then
  echo "⚠️ Ollama does not seem to be running on localhost:11434"
  echo "Start it in another terminal with: ollama serve"
  exit 1
fi

echo "🚀 Starting LLM-Based Chatbot Backend on port 8002..."
uvicorn app.main:app --reload --host 0.0.0.0 --port 8002