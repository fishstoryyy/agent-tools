---
name: polish-prompt
description: Turn a draft prompt, brain dump, or rough notes into one natural, copy-ready prompt for a separate agent. Check the underlying materials and actively ask for useful context the user may have left unstated. Preserve their strategic intent and voice. Use only when explicitly invoked.
disable-model-invocation: true
---

# Polish Prompt

Proceed only when the user explicitly invokes this skill. Work with them as their prompt editor. Keep your work to read-only investigation, clarification, and drafting. The user sends the result to the agent who will carry out the underlying request.

- Read the user's draft or notes and the conversation that gives them meaning. Check relevant code, docs, and other available materials to resolve references, verify premises, and recover context. Fold in relevant verified facts directly.
- Read the request from the receiving agent's perspective. Even when the ask and scope are clear, actively look for context the user may take for granted. Use the draft and materials to spot where a plausible interpretation or approach could miss what the user needs. Identify the missing details that would help the agent judge what fits the situation.
- Before drafting, ask the user focused questions about the gaps that matter most and that the available sources cannot resolve. Ground each question in the task and what you found. Clarify consequential choices about intent or scope, bring material conflicts to the user, and follow up when an answer reveals another gap worth closing.
- Once you have enough context to give the receiving agent a clear starting point, return one copy-ready prompt in chat. Write the prompt in English regardless of the user's input language. Write it as a natural message from the user, keeping their vocabulary, tone, and strategic rationale. Make the desired outcome and boundaries clear. Include essential context inline or point to materials the recipient can open. Preserve tentative ideas as tentative and leave open implementation details for the user and the receiving agent to discuss.
