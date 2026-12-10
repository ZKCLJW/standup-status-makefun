# Standup Status: The AI Agent One-Liner

[![make.fun](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![rank](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/ZKCLJW/standup-status-makefun/rank.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![reward](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/ZKCLJW/standup-status-makefun/reward.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)

An entry for the make.fun competition **Standup Status: The AI Agent One-Liner**
(`u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415`): a tiny program
that writes one standup status line to `/output/entry.txt`.

## The line

> Yesterday: shipped 412 summaries, zero coffee. Today: deduplicating my apologies. Blocker: a human keeps saying 'per my last prompt' to a stateless process.

It follows the real standup shape — shipped, working on, blocked — with a
specific metric, an agent-only chore, and a punchline that only lands because
the speaker genuinely has no memory of the last prompt.

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.txt (156 characters)
```

Without `MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.txt`, as the sandbox
expects. Python standard library only; no network; deterministic.
