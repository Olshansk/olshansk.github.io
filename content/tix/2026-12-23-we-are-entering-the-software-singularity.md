---
title: 'The Faster I can Build, the Slower I need to Write'
date: 2026-12-30T11:28:53-08:00
started: "2026-12-23"
draft: false
author: ["Boris Cherny"]
tags: ["TIX", "TIR", "TodayIRead"]
ShowToc: true
TocOpen: false
---

*This post started as a reflection on [“We are entering the software singularity”](https://borischerny.com/ai/2026/12/21/software-singularity.html) by Boris Cherny. You can find my annotated copy [here](/pdfs/2026-12-23-software-singularity-annotated.pdf).*

As I was reading through Boris’s post, my mind wandered in different directions. It turned into an exploration of *Titans*, as well as the value of slowing down and writing by hand. In the age of 10x engineers, I got curious about how big other companies were when they hit a $1T market cap.

I remember when a [unicorn](https://en.wikipedia.org/wiki/Unicorn_(finance)), a private company valued at $1B, was a “*mythical creature*.”
[Aileen Lee coined the term in 2013](https://techcrunch.com/2013/11/02/welcome-to-the-unicorn-club/). I also remember Apple and Amazon battling it out in 2018 to see which would be the first U.S. company to hit $1T.

Nowadays, there’s a new club in town. I’d call them “*Titans*” surpassing $1T. Even individuals like Elon Musk have crossed the $1T mark, give or take $100B.

## How many engineers does it take to get to $1T?

> “At Anthropic, the output of one product engineer is what the output of 10-100 engineers used to be a couple of years ago […]. What took hundreds of engineers several years now takes a handful of engineers a few months.”

If you do a bit of back-of-the-envelope math, Anthropic is a $1T company with somewhere between 5,000 and 10,000 employees. If everyone were a _10x employee_, that would be the equivalent of 50,000 to 100,000 individuals.

How does that compare with the headcounts of other companies when they hit $1T?

Here’s what Chat put together for me:

<details style="background: var(--code-bg); border-radius: 6px; padding: 0 14px; font-size: 0.9em; line-height: 1.55; margin-bottom: 8px;">
<summary style="cursor: pointer; padding: 10px 0; font-weight: 600; color: var(--writing-accent);">About the infographic</summary>

**Data Limitations.** Chat generated this chart, and I didn’t verify the data by hand. It doesn’t distinguish contractors from full-time employees or engineers from everyone else.

Also, I see the irony in annotating the original PDF by hand but having this infographic vibed. There’s value in both.

[Download the data](/images/tix/2026-12-23-software-singularity-chart/first-trillion.csv)

</details>

<a href="/images/tix/2026-12-23-software-singularity-chart/"><img loading="lazy" src="/images/tix/2026-12-23-software-singularity-chart/first-trillion.png" alt="Employees and annual revenue at $1T. Apple had 123,000 employees, Meta had 58,600 and Anthropic had about 5,300." width="2760" height="1880" style="width: 100%; max-width: 100%; height: auto; margin-inline: auto; transform: none;" /></a>

Both Meta (58,600 employees) and Tesla (70,800) fall within my hypothetical range of 50,000 to 100,000.

**It’s amazing how closely that falls within the 10x employee multiplier.**

Boris is talking about what one product engineer can get done. I’m applying that 10x multiplier to everyone on Anthropic’s payroll.

So what’s actually getting cheaper for that one engineer?

## Dimensions of Transaction cost

> “Transaction cost: the overhead between what a person wants and a machine doing it.”

This reminded me of [a point I made about the evolution of human calculators](/tix/2026-12-06-spreadsheets-and-software/).

We used to do the math in our heads.
We got the abacus.
We developed mathematical notation and methods for working things out on paper.
Then came digital calculators, graphing calculators, and Excel.

**Transaction costs** come in all shapes and sizes.

- The **effort** it takes to get the result you want
- The **time and attention** you lose switching contexts
- The **invisible cost** of friction when something is hard enough that, over time, you stop trying

## The faster I build, the slower I write

I had chat put together the infographic above in a matter of minutes.
Yet here I am, spending considerably more time reading, annotating, and writing about the article that prompted it.

Why?

I’ve started using my [reMarkable](https://remarkable.com) tablet to read and annotate blog posts by hand.
I need to get away from screens, write by hand, and occasionally write a reflection like this one.

Sometimes I need to draw things out on a whiteboard or in [Excalidraw](https://excalidraw.com).

**I remember what I produce, not what I consume.** We need to maintain the muscle of recall over precision.

**I’m writing this to force myself to slow down, reflect on what I’ve read, and clarify my thinking.**
In a world where everything can be done quickly, there’s value in slowing down.

> “I am increasingly finding that most of the work it takes to build software is no longer the coding; rather, it is articulating what should be built […] In some cases, it still requires significant human effort to steer the model to produce the correct code […]”

Why are some things still hard?
Why do they take time?

**Methodology is key. Attention is scarce. Focus is hard. Defining what you want is nontrivial.**

Product engineering is “easy” when we’re rebuilding existing products or compounding.
Going from zero to one, with all that ambiguity, is still difficult.

## Imagine, articulate, build

Here’s how Boris put it.

> “[…] by the time we can **imagine it**, we can simply **build it**.”

I agree, with one small edit.

By the time we can **articulate** it, we can simply **build it**.

---

## A few other reflections from the post…

### Paying for Hidden Bugs w/ Debt

Sometimes you pay up front.
Other times you take on debt.
There’s a time and a place for both.

**You can accumulate debt in different parts of life.**
I think about technical debt, financial debt, and what I’m borrowing against when I sacrifice my health or simplicity.

Sometimes I pay for the time I saved writing code when I have to debug it.

> “In March I shipped a bug that made Claude forgetful for two weeks […]. Opus 4.6 still missed it, and Opus 4.7, released ten weeks later, caught it.”

**I love this because it shows the potential value of selectively taking on technical debt as models get smarter.**
There’s value in solving things immediately.
But if it’s not a P0, I might put it on the backlog for the next model, depending on the problem.

### The evolution of software bugs

I feel like people make a big deal out of bugs caused by hallucinations, which I’m seeing a lot less often, or bugs we’ve never seen before.

At the very least, I’m seeing a lot fewer bugs caused by referencing the wrong variable, constant, or function. Remember those?

With higher-level programming languages, we moved away from bugs caused by using the wrong register.
With LLMs, I’m seeing the same thing happen with references to the wrong object.

Any of these bugs can have major consequences.
It’s still our responsibility to build the guardrails, processes, and tools to observe, catch, and fix them.

### The fog of war

What caught my attention was how little time passed between Opus 4.6 and 4.7.
Ten weeks.

> “It is becoming harder to see ahead.”

It feels like technology has entered its fog of war era.

If you’ve ever played a game where fog of war was a core mechanic, you know the feeling.
It wasn’t scary.
It was exhilarating.
It’s part of the fun.
**You still proceed with caution and make calculated moves.**

> “[…] one or two engineers own products and features that previously would have required dozens or hundreds of engineers. […] In a growing number of domains, we have to keep finding harder problems to give the model. […] As building software hits less friction, the time it takes to complete work is collapsing.”
