---
title: "How do I Agent?"
date: "2026-12-05"
draft: false
author: "Daniel Olshansky"
tags: ["TIX", "TodayIThought"]
---

- Dot (Codex) & Muse
- Action button points to iPhone
- Chrome Remote Desktop
- Vibe Tunnel
- Jump Desktop app
- Meta glasses + phone call

One of my favorite references: [An Introduction to Hackpacking](https://davidbieber.com/snippets/2026-10-19-intro-to-hackpacking/) by David Bieber.

## Checking on Dot from my phone

Bieber uses the iPhone Action Button to send voice notes to a persistent Claude Code session on a cloud VM. I use a Mac I can reach from my phone. A Mac mini works for this, and so does an old MacBook that can run the tools. I like that I can pick up the laptop, open the lid, and do things manually whenever I need to. The native VibeTunnel app requires Apple silicon. Intel Macs can use the [standalone npm server](https://github.com/amantus-ai/vibetunnel#installation-options).

- [VibeTunnel](https://github.com/amantus-ai/vibetunnel) gives me a browser view of a terminal session on my Mac. I can start one with `vt` and check it from the local dashboard at `localhost:4020`. I use `~/workspace` for repository discovery so it starts where my projects live. Terminal Automation and Accessibility are for having VibeTunnel open and type into iTerm2.
- [Tailscale](https://tailscale.com/) gives my phone a private route to the Mac. Both apps are set to open when I log in. Tailscale's own checkbox failed, so I added the app under **System Settings → General → Login Items & Extensions**. With **Private (Tailnet only)** selected, [Tailscale Serve](https://tailscale.com/docs/features/tailscale-serve) gives me an HTTPS dashboard at the Mac's Tailscale hostname. VibeTunnel still displays the direct HTTP link on port `4020`, so I bookmark the HTTPS link without the port. My phone said **Connected** under a different account, which put it on a different tailnet. The dashboard worked on my phone once I switched to the same GitHub-backed Tailscale account as the Mac.
- My MacBook is set to stay awake on wall power (`pmset -g custom` shows `sleep 0` under AC Power). I can leave it plugged in with the lid open and the screen locked. For a closed lid, I need it docked with an external display, keyboard, and mouse. If it reboots, FileVault and the login items mean I still need to unlock it and sign in.

## From conversations to workflows

- **Provisioning infrastructure through MCP.** [Stripe's MCP provisioning guide](https://docs.stripe.com/provisioning/mcp) is a good example of an agent handling the infrastructure setup, not just writing code. We checked account eligibility, I completed the required setup in Stripe, and the agent verified eligibility and discovered five supported providers: Stripe, Vercel, Supabase, Neon and Squarespace. No resources were provisioned yet. The hosted MCP workflow can reference credentials without exposing raw API keys to the agent. [Stripe Projects](https://projects.dev/) also has a CLI for local development.
- **Capture now, write later.** I dictate rough notes from my phone and turn them into separate draft PRs on GitHub. Each post gets its own branch. I can pick them up from another computer, review them, and publish only when I'm happy with them.
- **Read less, but better.** My RSS-to-email workflow gathers the links; the agent reviews them nightly and surfaces articles that are worth my attention even when their headlines don't look interesting. When I want to read an article, I can have it sent to my reMarkable as a standalone PDF. I keep the backlog, read and reviewed material separate.
- **Keep one source of truth for tasks.** The agent organizes my Todoist backlog and groups related tasks underneath one parent. Only the parent gets a date. The idea is to reduce the number of decisions competing for my attention, not to create more tasks to manage.
- **Human approval is part of the workflow.** I use 1Password and browser handoffs for sign-ins, and step in for approvals that actually need me. After I return control, the agent verifies the outcome instead of treating an attempted action as a successful one.

## Future improvements

- **Power redundancy.** The laptop battery can ride through a short outage. I want an uninterruptible power supply (UPS) for the modem or fiber terminal and the router so the Mac stays reachable. If I switch to a Mac mini, I'd put the Mac on the UPS too.
- **Network redundancy.** I'd like the home router to fail over to a second internet connection, such as LTE or 5G, when the primary ISP drops. The test is to disconnect the primary connection and see if I can reconnect to the Mac from my phone.
