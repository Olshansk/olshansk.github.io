---
title: "Precision and Recall in Human and Agents"
date: "2026-12-29"
draft: false
author: "Daniel Olshansky"
tags: ["TIX", "TodayIIdeated"]
---

I've been thinking about precision and recall through the lens of how humans and agents work.

- **Human recall.** We're not particularly good at recalling everything we've read, heard, or done. This can be especially frustrating for people with ADHD. There is an important distinction between not remembering something and never encoding it in the first place. A [meta-analysis of long-term memory in adults with ADHD](https://pubmed.ncbi.nlm.nih.gov/24232170/) found that difficulties acquiring verbal information explained much of the difference, rather than a separate retrieval deficit.
- **Agent recall.** An agent can have an effectively perfect record of its past if we persist the underlying information. This is not the same as perfect recall from an ML perspective: an agent can miss relevant evidence, retrieve irrelevant context, or fail to use what it retrieves. [LongMemEval](https://arxiv.org/abs/2410.10813) explicitly tests these limitations, including whether an assistant knows when to abstain.
- **Precision.** Recall asks how much of the relevant information we found. Precision asks how much of what we returned was actually relevant or correct. A false negative is something we should have found but missed. A false positive is something we confidently return that we shouldn't have. I'm increasingly concerned about the latter.
- **False positives and confidence.** A human can hesitate and say, "I don't remember" or "I'm not sure." Agents can also abstain, but they often sound just as confident when they're wrong as when they're right. Humans aren't immune to overconfidence either. OpenAI's [Why language models hallucinate](https://openai.com/index/why-language-models-hallucinate/) explores how conventional training and evaluations can incentivize guessing instead of acknowledging uncertainty.
- **Has the bottleneck shifted?** Was recall the harder problem in the past, when access to information was limited? Is precision becoming harder now that we can retrieve and generate so much information? The [2011 Google effects on memory study](https://pubmed.ncbi.nlm.nih.gov/21764755/) suggests access to external information can change what people remember. I haven't found a direct historical comparison establishing the proposed shift from recall to precision, but it's a hypothesis worth exploring.
- **The jagged frontier.** The [Jagged Technological Frontier study](https://aiinstitute.hbs.edu/navigating-the-jagged-technological-frontier/) shows that AI assistance can improve performance on some tasks and make it worse on others. I wonder how much of navigating that frontier is actually a battle against false positives: not just getting agents to answer more questions, but getting them to recognize when an answer is unreliable.

## TODOs

- [ ] Add my own examples of false negatives in human memory versus false positives in agent workflows.
- [ ] Find studies comparing human and machine precision, recall, calibration, and willingness to abstain.
- [ ] Explore how the cost of a false positive versus a false negative changes across use cases, and what this means for evals.
