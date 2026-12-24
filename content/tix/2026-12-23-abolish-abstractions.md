---
title: "Abolish Abstractions"
date: "2026-12-23"
draft: true
author: ["Alex Kotliarskyi"]
tags: ["TIX", "TodayIRead"]
ShowToc: false
ShowReadingTime: false
ShowWordCount: false
ShowPostNavLinks: false
---

Alex Kotliarskyi's [Abolish Abstractions](https://frantic.im/abstractions) describes an indexer for a side project. It originally took 35 minutes to rebuild its state, even with the events already cached. Rewriting the code in Rust did little to change the result. Reframing the question around the maximum possible performance, rather than optimizing the existing framework, made the difference.

The passage I saved:

> mmap the data into RAM, line it up to make the most of the CPU cache, and use SIMD and other modern tricks.
>
> The result? 4 seconds. 4 seconds instead of 35 minutes. That changed everything. I could drop the complexity of zero-downtime deployments and many layers of application caches. The cost? I no longer had a neat three-layer framework.

— [Alex Kotliarskyi](https://frantic.im/abstractions)

A few things to think about:

- An indexer going from 35 minutes to 4 seconds is a roughly 525x reduction in runtime.
- The improvement changed the deployment and caching requirements, not just the speed of one component.
- What tradeoffs between abstractions, performance, and maintainability change when a coding agent is making the changes?

<!-- TODO: Add my own reflection on side-project optimization. -->
