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

## Future improvements

- **Power redundancy.** The laptop battery can ride through a short outage. I want an uninterruptible power supply (UPS) for the modem or fiber terminal and the router so the Mac stays reachable. If I switch to a Mac mini, I'd put the Mac on the UPS too.
- **Network redundancy.** I'd like the home router to fail over to a second internet connection, such as LTE or 5G, when the primary ISP drops. The test is to disconnect the primary connection and see if I can reconnect to the Mac from my phone.
