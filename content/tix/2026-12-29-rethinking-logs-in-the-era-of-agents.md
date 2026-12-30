---
title: "Rethinking Logs in the Era of Agents"
date: "2026-12-29"
draft: false
author: "Daniel Olshansky"
tags: ["TIX", "TodayIIdeated"]
---

- We used to spend a lot of time reading individual log lines, searching for errors, correlating timestamps and trying to understand what went wrong.
- Today, I can give all those logs to an agent and ask it to figure out what happened. The underlying logs are still important, but I don't necessarily need to read every line myself.
- Now we're moving into a world where we might spend a lot more time looking at agent traces: what the agent saw, which tools it called, what came back, which actions it took and where things went wrong. We're debugging not only deterministic software but also the decisions made by an agent.
- I recently read [Loglines and the notational interface](https://thesephist.com/posts/loglines/) by [Linus Lee (thesephist)](https://thesephist.com/), who previously worked at Notion. He explores interfaces that let us move between a broad overview of events over time and the details of individual events. I wonder if a similar approach could help us navigate agent traces without sacrificing our understanding of what actually happened. [Interactive prototype](https://linus.zone/loglines).
- The interesting question isn't whether logs go away. It's what the right abstraction and interface for understanding an agent's behavior should look like.

## TODO

- [ ] Add my own examples of debugging traditional logs versus debugging agent traces.
- [ ] Add examples of agent trace interfaces I've used and what I wish they showed.
- [ ] Think through how we move between a high-level summary, a single tool call and the underlying application logs.
- [ ] Add my own thoughts on what should be logged, traced or evaluated, and why.
