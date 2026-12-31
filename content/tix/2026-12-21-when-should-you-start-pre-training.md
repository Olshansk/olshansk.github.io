---
title: "When Should You Start Pre-Training?"
date: 2026-12-21
draft: true
author: "Daniel Olshansky"
tags: ["TIX", "TodayIHeard"]
---

I don’t remember where I heard this, but someone gave me a rule of thumb based on how much you spend on inference each year:

- **Under $1M:** Keep using frontier models and go.
- **$1M to $10M:** Start building evals.
- **$10M to $100M:** Start looking at open-source models.
- **Over $100M:** Post-train your own models.

The part that stuck with me: even at $100M a year, the advice was to post-train, not pre-train from scratch.
