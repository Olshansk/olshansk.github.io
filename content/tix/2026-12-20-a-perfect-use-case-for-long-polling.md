---
title: "A Perfect Use Case for Long Polling"
date: "2026-12-20"
draft: true
author: "Daniel Olshansky"
tags: ["TIX", "TodayILearned"]
---

I was looking at [OpenAI’s Secure MCP Tunnel](https://developers.openai.com/api/docs/guides/secure-mcp-tunnels) and thought: this is the perfect use case for long polling.

The MCP server is private. Instead of opening an inbound port, a client on the same network opens an outbound HTTPS request and waits for work. When a request arrives, the tunnel service hands it back on that waiting connection. The client forwards it to the local server, posts the result, and polls again.

The neat part: the private side starts every connection, but it can still pick up work as soon as it arrives.

![Diagram showing the tunnel client long-polling OpenAI, forwarding a request to the private MCP server, and returning the result.](/images/thoughts/2026-12-20-long-polling-secure-mcp-tunnel.jpg)

*Diagram: [OpenAI’s Secure MCP Tunnel documentation](https://developers.openai.com/api/docs/guides/secure-mcp-tunnels).*
