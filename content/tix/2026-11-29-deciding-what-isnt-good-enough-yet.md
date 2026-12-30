---
title: "Deciding What Isn’t Good Enough Yet"
date: "2026-12-13T15:05:11-08:00"
started: "2026-11-29"
draft: false
tags: ["TIX", "TIQ", "TodayIQuoted"]
ShowToc: false
ShowReadingTime: false
ShowWordCount: false
ShowPostNavLinks: false
author: ["Graham Dumpleton"]
---

Simon Willison shared this quote from Graham Dumpleton, the creator of mod_wsgi, and it resonated with me.

> The AI may be doing a lot of the work on the surface, **but deciding what isn't good enough yet is still down to me**, and twenty years of getting things wrong with mod_wsgi turns out to be useful for that. I am prepared to put in the hard work to keep polishing Muru until it is something I would trust, and something you would too.

— Graham Dumpleton, [AI as a lifestyle choice](https://grahamdumpleton.me/posts/2026/11/ai-as-a-lifestyle-choice/), via [Simon Willison’s Muru post](https://simonwillison.net/2026/Nov/21/muru/)

## Ten takeaways from Dumpleton’s archive

Maintaining an open-source project like mod_wsgi is the definition of a public good. He's been doing it for decades and has started using AI in his development work. I asked Codex to pull together takeaways from his archive, and I wasn't disappointed.

- **Own the quality bar.** AI can produce an implementation quickly. Experience helps you spot what still falls short, and ownership means you’ll be the one fixing it later. [AI as a lifestyle choice](https://grahamdumpleton.me/posts/2026/11/ai-as-a-lifestyle-choice/)
- **Budget time to understand generated code.** When you write code yourself, you build a mental model as you go. When an AI writes it, you have to reconstruct that model during review. Faster generation can make that work pile up. [AI slop is the new TLDR](https://grahamdumpleton.me/posts/2026/10/ai-slop-is-the-new-tldr/)
- **Give coding agents evidence from the running system.** A stack trace, release-specific logs, and worker state help an agent investigate a failure. Start with read-only access and grant specific operations when the job calls for them. [Muru: working with coding agents](https://grahamdumpleton.me/posts/2026/11/muru-working-with-coding-agents/)
- **Keep releases reversible and test them on real traffic.** Start the new release alongside the old one, keep the old one available, and send the candidate a small share of requests. A readiness check can pass even when real requests fail. [Muru: releases, not restarts](https://grahamdumpleton.me/posts/2026/11/muru-releases-not-restarts/) and [Muru: canaries without a service mesh](https://grahamdumpleton.me/posts/2026/11/muru-canaries-without-a-service-mesh/)
- **Measure real requests by route.** A site-wide average can hide a slow handler. Break production measurements down by URL or handler so you can see where users are waiting. [Performance monitoring of real WSGI application traffic](https://grahamdumpleton.me/posts/2015/05/performance-monitoring-of-real-wsgi/)
- **Check where an optimization moves the cost.** In a pre-fork server, importing a library before forking can share its memory across workers. Deferring the import can move the delay to the first request in every worker. Measure both before choosing. [Muru: when lazy imports help](https://grahamdumpleton.me/posts/2026/11/muru-when-lazy-imports-help/)
- **Reproduce the browser behavior that matters in development.** Local HTTPS lets you test secure cookies, redirects, and HTTP/2 in the browser before deploying. A convenient local setup should make those differences easier to test. [Muru: HTTPS in development](https://grahamdumpleton.me/posts/2026/11/muru-https-in-development/) and [Building a better user experience for deploying Python web applications](https://grahamdumpleton.me/posts/2016/02/building-better-user-experience-for/)
- **Treat shutdown as a request-handling problem.** Verify that termination signals reach the server, that load balancers have time to stop sending it traffic, and that requests already in flight can finish. [Issues with running as PID 1 in a Docker container](https://grahamdumpleton.me/posts/2015/12/issues-with-running-as-pid-1-in-docker/) and [Muru: working with Kubernetes, not around it](https://grahamdumpleton.me/posts/2026/11/muru-working-with-kubernetes-not-around-it/)
- **Carry the full contract through every wrapper.** WSGI middleware can forward every byte and still break its caller if it drops the response iterable’s `close()` obligation. Check what has to happen during cleanup as carefully as what happens on the happy path. [Obligations for calling close() on the iterable returned by a WSGI application](https://grahamdumpleton.me/posts/2012/10/obligations-for-calling-close-on/)

This last one is my favorite.

- **Design learning around what people do.** An AI can tailor a walkthrough to someone’s environment. A workshop earns its place when it gives the learner something meaningful to try, a way to check the result, and feedback when they get stuck. [Hands-on learning in the age of AI](https://grahamdumpleton.me/posts/2026/09/hands-on-learning-in-the-age-of-ai/)
