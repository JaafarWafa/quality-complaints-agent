#!/usr/bin/env bash
# Start Ollama if it is not already running, then wait until it answers.
if ! curl -sf http://localhost:11434 >/dev/null; then
  setsid nohup ollama serve >/tmp/ollama.log 2>&1 </dev/null &
fi
for _ in $(seq 30); do
  curl -sf http://localhost:11434 >/dev/null && echo "Ollama is ready" && exit 0
  sleep 1
done
echo "Ollama did not start. See /tmp/ollama.log" >&2
exit 1
