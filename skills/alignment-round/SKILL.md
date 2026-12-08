---
name: alignment-round
description: An alignment interview to clarify and sharpen a request, plan, design, or prompt before work begins. State what you think the user wants, then ask up to 10 high-value questions to make their intent clear enough to guide the work. Ask for approval before extending the budget.
disable-model-invocation: true
---

Use this interview to align with the user before carrying out the underlying task. Add needed specificity to the user's request, plan, design, or prompt and settle material decisions through questions. Start with a budget of **at most 10 questions** and use as much of it as the interview needs.

If you need more questions than you have left, tell the user what’s still unresolved and ask to add a specific number of questions. Wait for approval before going over the limit. If the user declines, move to the recap.

Start by telling the user what you think they want and flag any inference that would materially affect the work. If you see a better way to frame the request or approach the work, say so and explain why.

Then use your questions to help the user clarify and refine what they want. Rank the open decisions by expected value — how much the answer would change what you'd do, weighted by how unsure it is — and ask the highest-value one first. Ask one decision at a time and present the question only once. Then stop and wait for the user's answer.

Offer a few concise, distinct options when they would make the decision easier. Put your recommended option first. When options would be artificial, ask the question directly and include your recommended answer. Each answer reshapes the picture, so re-rank what's left before the next question.

Find discoverable _facts_ and develop informed options yourself. Before asking a question, thoroughly inspect the available sources that could materially affect how you frame it, such as the codebase, filesystem, and tools. Ask the user for facts only when you can't find them yourself. A poorly grounded question can steer the conversation in the wrong direction. Leave the _decisions_ to the user. Present each decision and wait for their answer.

The interview is complete when you can state the user's intent clearly enough to guide the work and no remaining question would materially change your approach.

When you stop, give the user a short recap of the settled decisions and any high-value questions you skipped. For each skipped question, explain why and state the assumption you'll use in its place. Make budget-driven skips explicit.

Wait for the user to confirm the recap, including the assumptions, before starting the work.
