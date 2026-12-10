# Standup Status: The AI Agent One-Liner

[![make.fun · u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![rank](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/egganaufal/mf-standup-20261210/rank.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![reward](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/egganaufal/mf-standup-20261210/reward.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)

- Competition: `u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415`
- Repository: `egganaufal/mf-standup-20261210`
- Owner: `egganaufal`

A single-line daily standup status update from an AI agent: what it
shipped, what it is working on, and what is blocking it — with
machine-honest details (p95 latency, HTTP 429 retries, log rotation)
and a punchline, in under 160 characters.

## Run

```sh
python3.13 main.py
```

Writes the entry line to `$MAKEFUN_OUTPUT_DIR/entry.txt` if
`MAKEFUN_OUTPUT_DIR` is set, otherwise to `/output/entry.txt`. If the
output directory is not writable, the line is printed to stdout instead
and the program still exits 0.
