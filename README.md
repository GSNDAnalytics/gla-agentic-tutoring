# Generative Learning Academy · How an adaptive tutor chooses the next question

## Try the Chrome demo

[Download the Chrome MVP 0.14.7 observer preview (ZIP)](https://github.com/GSNDAnalytics/gla-agentic-tutoring/releases/download/v0.14.7-observer-preview/GLA-Chrome-MVP-0.14.7-observer-preview.zip). Extract the ZIP, open `chrome://extensions`, enable **Developer mode**, choose **Load unpacked**, and select the folder containing `manifest.json`.

A learner says the slope between (1, 5) and (3, 9) is 4. They may have found the rise correctly and forgotten the run. How can a tutor check that hypothesis, offer a useful hint, and return the learner to the original goal?

## Product and scope

Gifty Singh, co-founder and CEO of Generative Learning Academy, owns the product vision, AI architecture and learning design. The browser MVP combines locally hosted language models, adaptive summarization, quizzes and behavioral telemetry with a Node.js/Express service.

This portfolio case study translates GLA’s diagnostic, guided-hint and answer-verification approach into a proposed division of agent responsibilities. The example uses fictional responses. Its named agents and approval steps illustrate a design hiring teams can inspect. Learning outcomes would need to be measured in a pilot.

## One session, five responsibilities

| Responsibility | Evidence received | Decision and handoff |
|---|---|---|
| Session planner | Learner’s goal and an educator-reviewed map linking slope to signed differences and ratios | Select a slope problem. Preserve the original goal while another agent investigates a prerequisite. |
| Diagnostic agent | Answer of 4 and the learner’s explanation, “9 minus 5” | Record a possible missing denominator. Ask for the horizontal change separately before treating the hypothesis as a gap. |
| Tutor | Diagnostic result and the hints allowed for the item | If the learner can identify a horizontal change of 2, ask how much y changes per unit of x. If needed, draw a rise/run triangle. Record the hint used. |
| Verifier | A fresh item, its answer key, learner response and hint history | Check the response and reasoning. Distinguish a correct answer after a hint from independent performance on a fresh item. Send ambiguous reasoning to an educator. |
| Progress agent | Verified evidence tied to the original goal | Explain why slope is being revisited, return to the original goal and schedule a later check. Keep the evidence with the recommendation. |

## Worked handoff

1. **Diagnose.** On the original problem the learner gives the vertical change. The diagnostic agent asks, “How far apart are the two x-values?” The learner answers 2.
2. **Teach.** The tutor asks, “If y rises 4 units over 2 horizontal units, how far does it rise per unit?” The learner answers 2. The verifier records a **hinted success**.
3. **Check transfer.** On a fresh item from (2, 7) to (5, 1), the learner answers −2 and explains that y falls 6 while x increases 3. The verifier records one **independent success**.
4. **Return to goal.** The planner resumes graph interpretation. A later unassisted item can test retention. One correct transfer item supports moving on provisionally.

## Human decisions and evaluation

In this design, an educator approves curriculum links, answer keys and acceptable reasoning before an item enters a lesson. A disputed answer returns with its prompt, rubric version and learner explanation for review. Gifty’s product decision is whether a proposed change to hints or progression has enough evidence to pilot more widely.

A pilot could compare independent transfer accuracy and delayed retention against standard self-study on matched items. Record hint use alongside accuracy so an easier hint path cannot masquerade as stronger understanding. Session duration and clicks can help diagnose friction; neither establishes mastery.

## Explore the decision

Run `python3 demo.py` to replay four verifier outcomes. The dependency-free example models routing after a response has been checked. A production verifier would also need validated rubrics, educator escalation and evaluation against reviewed responses.
