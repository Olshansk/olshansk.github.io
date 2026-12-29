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
- **Precision.** Recall asks how much of the relevant information we found. Precision asks how much of what we returned was actually relevant or correct. A false negative is something we should have found but missed. A false positive is something incorrect or irrelevant that we return, whether confidently or not. I'm increasingly concerned about the latter.
- **False positives and confidence.** A human can hesitate and say, "I don't remember" or "I'm not sure." Agents can also abstain, but they often sound just as confident when they're wrong as when they're right. Humans aren't immune to overconfidence either. OpenAI's [Why language models hallucinate](https://openai.com/index/why-language-models-hallucinate/) explores how conventional training and evaluations can incentivize guessing instead of acknowledging uncertainty.
- **Has the bottleneck shifted?** Was recall the harder problem in the past, when access to information was limited? Is precision becoming harder now that we can retrieve and generate so much information? The [2011 Google effects on memory study](https://pubmed.ncbi.nlm.nih.gov/21764755/) suggests access to external information can change what people remember. I haven't found a direct historical comparison establishing the proposed shift from recall to precision, but it's a hypothesis worth exploring.
- **The jagged frontier.** The [Jagged Technological Frontier study](https://aiinstitute.hbs.edu/navigating-the-jagged-technological-frontier/) shows that AI assistance can improve performance on some tasks and make it worse on others. I wonder how much of navigating that frontier is actually a battle against false positives: not just getting agents to answer more questions, but getting them to recognize when an answer is unreliable.

## Where false positives show up

<img src="/images/thoughts/2026-12-29-precision-and-recall-in-human-and-agents-precision-recall.svg" alt="Illustrative precision and recall plot. A conservative system has 45% recall and 90% precision; a broad system has 90% recall and 60% precision (60 false positives); a better system has 90% recall and 90% precision (10 false positives)." width="1000" height="630" style="max-width: 100%; height: auto; margin-inline: auto; transform: none;" />

*This is a sketch of the tradeoff, not measurements of human or agent performance.*

- **Recall (x-axis):** TP / (TP + FN). How much of what was relevant did we find?
- **Precision (y-axis):** TP / (TP + FP). Of everything we returned, how much was correct or relevant?
- **False-positive-heavy region:** Low precision means that a large share of returned items is wrong. A system retrieving 90 of 100 relevant facts with 60 irrelevant facts has 90% recall but only 60% precision. At the same recall, another system retrieving only 10 irrelevant facts achieves 90% precision.
- Moving right by accepting more candidates can reduce false negatives, but doesn't necessarily improve the answer. Better retrieval, verification, and calibrated abstention can help move toward the upper-right corner instead of simply lowering the threshold.

One distinction: 1 − precision is the share of returned items that are false positives, not the false-positive rate among all actual negatives. Confidence calibration is another axis of evaluation: if a system claims 90% confidence across many comparable predictions, roughly 90% should be correct. A false positive does not have to be confident to count.

## Papers to read

| Paper | What it contributes |
| --- | --- |
| [Creating False Memories (Roediger & McDermott, 1995)](https://psychnet.wustl.edu/memory/wp-content/uploads/2018/04/Roediger-McDermott-1995_JEPLMC.pdf) | In a word-list experiment, people often confidently recalled related words that were never presented. Humans have false positives, too. |
| [False Memories in LLMs: Gist-Based Recognition Despite Verbatim Context (Orthey et al., 2026)](https://aclanthology.org/2026.luhme-1.7/) | Adapts the same human false-memory paradigm to four LLMs. The models show a tendency toward plausible but absent words despite access to the original text; overt errors vary by model. This is especially relevant to the distinction between storage and retrieval. |
| [Assessing Episodic Memory in LLMs with Sequence Order Recall Tasks (Pink et al., 2024, preprint)](https://arxiv.org/abs/2410.08133) | Tests temporal order memory in 155 people and LLMs. Models performed well with the relevant text supplied in context, but struggled when the book was seen only during training. |
| [Quantifying uncert-AI-nty (Cash et al., 2026)](https://pubmed.ncbi.nlm.nih.gov/40694202/) | Directly compares human and LLM confidence across five tasks. Confidence accuracy was broadly similar in their experiments; models often failed to adjust confidence after past performance, unlike humans. |
| [Large Language Models are Overconfident and Amplify Human Bias (Sun et al., 2025, preprint)](https://arxiv.org/abs/2505.02151) | Finds greater model overconfidence than humans on controlled reasoning problems, especially under uncertainty. Shows why we should test calibration rather than assume confidence tracks correctness. |
| [Relying on the Unreliable (Zhou et al., ACL 2024)](https://aclanthology.org/2024.acl-long.198/) | Finds that models seldom spontaneously express doubt and that users can rely on answers even when uncertainty is signaled. Human preference for confident wording may contribute to the problem. |
| [LongMemEval (Wu et al., ICLR 2025)](https://proceedings.iclr.cc/paper_files/paper/2025/hash/d813d324dbf0598bbdc9c8e79740ed01-Abstract-Conference.html) | Benchmarks extraction, reasoning, knowledge updates and abstention in sustained agent conversations; having a saved record does not guarantee access to the right memory. |
| [Strategic Navigation or Stochastic Search? How Agents and Humans Reason Over Document Collections (Borchmann et al., ICML 2026)](https://proceedings.mlr.press/v306/borchmann26a.html) | MADQA directly compares people and agents using the same document-search tool. It evaluates answer accuracy and the precision and recall of cited evidence separately. |
| [The Precision-Recall Plot Is More Informative than the ROC Plot on Imbalanced Datasets (Saito & Rehmsmeier, 2015)](https://doi.org/10.1371/journal.pone.0118432) | Explains why precision–recall is useful when relevant items are scarce relative to irrelevant ones. |

**A matched human–agent comparison worth digging into:** In [MADQA's human-agent analysis](https://arxiv.org/html/2603.12180v1#S5.SS2), humans and Gemini 3 Pro both reached roughly 82% answer accuracy. Yet, among 107 questions where only one succeeded, humans solved 54 and the agent solved 53. Humans answered about 50% correctly on their initial search, versus 12% for Gemini 3 Pro; the agent closed much of the gap through additional search. Those are answer-accuracy measurements, not precision–recall coordinates. The authors separately [define evidence precision, recall, and F1](https://arxiv.org/html/2603.12180v1#A6.SS2). Their keyword-matching experiment also illustrates the cost of false positives: individual-word matching found 99% of the relevant pages at just 0.03% precision. This is a concrete document-retrieval example, not evidence of an across-the-board historical shift in human or agent memory.

The studies suggest a more nuanced hypothesis than humans are bad at recall and agents are bad at precision: both make false-memory errors, but their memory architecture, confidence behavior, and access to external evidence differ. The claimed historical shift and the connection to the jagged frontier are still questions to investigate, not proven universal rankings.

## TODOs

- [ ] Add my own examples of false negatives in human memory versus false positives in agent workflows.
- [ ] Read the comparative studies above in detail, especially MADQA. Explore matched human–agent evaluation of retrieval precision/recall, answer correctness, and effort.
- [ ] Explore how the cost of a false positive versus a false negative changes across use cases, and what this means for evals.
