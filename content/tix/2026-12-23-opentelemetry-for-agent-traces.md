---
title: "Can I Use OpenTelemetry for Agent Traces?"
date: "2026-12-23"
draft: true
author: ["Daniel Olshansky"]
tags: ["TIX", "TodayILearned"]
ShowToc: false
ShowReadingTime: false
ShowWordCount: false
ShowPostNavLinks: false
---

I came across Simon Willison's [Using OpenTelemetry Traces in Datasette to fix slow SQL](https://simonwillison.net/2026/Dec/22/opentelemetry-traces/). Alex Garcia demonstrates how to find a slow SQL query on a dataset of seven million flights and fix it with indexes.

It made me wonder: **can I use OpenTelemetry for agent traces?**

The answer appears to be yes. OpenTelemetry has [GenAI semantic conventions](https://opentelemetry.io/docs/specs/semconv/registry/attributes/gen-ai/) and an [agent observability guide](https://opentelemetry.io/blog/2025/ai-agent-observability/). The conventions are evolving, but they give us a way to instrument agents across systems rather than tying the trace format to one specific framework.

Things to experiment with:

- Represent an end-to-end agent run as a trace, with model calls and tool executions as child spans.
- Track the duration, status, and token usage where available.
- Export the structured traces to an OpenTelemetry-compatible backend and use them to investigate latency and failures.
- Distinguish observability from evaluation: a trace tells us what happened during the run, but not necessarily whether the requested outcome was achieved.
- Keep sensitive prompts, tool arguments, and outputs out of telemetry by default.

<!-- TODO: Try this with an actual agent trace and add what I learn. -->

References: [Inside the LLM Call: GenAI Observability with OpenTelemetry](https://opentelemetry.io/blog/2026/genai-observability/) and [Agent observability demo](https://opentelemetry.io/docs/demo/services/agent/).
