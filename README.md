# Caleb Mentzer · Applied AI Evaluation Report Card

[Illustrated case study](https://cmcalebm-blip.github.io/autonomous-swarm-playbook/) · [Missing-price rule demo](example/check_example.py) · [Reported counts (CSV)](docs/results.csv) · [Arithmetic check](verify.py)

**What happens when item C has no price?** Give an AI `A = 12, B = 7, C = missing`. If it guesses `C = 5` and totals `24`, my rule checker rejects it; if it totals `19` and flags `C` missing, it passes (`python3 example/check_example.py`).

**What this repo is (and isn't).** Despite the legacy `autonomous-swarm-playbook` URL, this is **not** a working multi-agent swarm, starter framework, or build guide. It is an honest evaluation report card on whether giving an AI a second chance works better by revising its first answer (**repair**) or starting fresh (**retry**).

**The 32-job result.** Tested across the same 32 paired cases, both methods tied at **26/32** (81.25%): **24** passed both ways, **2** won exclusively by repair, **2** won exclusively by retry, and **4** failed both. With no preset rule to pick the right method on the 4 disagreements, there was no evidence to switch—and verified intelligence improvements as of December 11, 2026 remain **0**.

**My role.** I direct a system that assigns tasks to AI agents and checks their work against preset rules. I set the goals, chose the acceptance criteria, and reviewed the results. AI agents wrote the code—including the checkers here—because I can't code unaided.

## What the counts show

Repair means revising a previous attempt. Retry means starting fresh. The project log reports 32 paired cases, 26 passes for each method and two wins exclusive to each. The table below is derived from those five counts.

| Cases | Retry passed | Retry failed | Total |
| :--- | ---: | ---: | ---: |
| Repair passed | 24 | 2 | 26 |
| Repair failed | 2 | 4 | 6 |
| **Total** | **26** | **6** | **32** |

Both methods passed 26 − 2 = 24 of the same cases. That leaves 32 − 24 − 2 − 2 = 4 where both failed. Each method scored 81.25%. A tie in this sample does not establish equal performance on future tasks.

**The tempting mistake.** Counting any case where either method passed gives 28/32. To get that score by choosing one method per case, I would have to pick the right method on all four disagreements. The experiment supplied no such selection rule. The best observed score here remains 26/32.

## Check it in a minute

Read `docs/results.csv` and subtract each exclusive count from its method’s passes. Both estimates of shared successes must match. With Python 3.8 or newer, run `python3 verify.py` from a local copy of this repository. No packages, accounts or network access are needed.

```text
Both 24 | Repair only 2 | Retry only 2 | Neither 4
Repair 26/32 | Retry 26/32 | Net wins +0
Different outcomes 4/32 | Hindsight ceiling 28/32
Arithmetic only. The original evaluation is private.
```

As a negative control, change only the repair-only count from 2 to 3 in a disposable copy. The checker should reject the inconsistent overlap.

**Evidence boundary.** These are project-reported aggregates. The checker verifies internal consistency. The tasks, outputs, scoring implementation and original run remain private. The public files cannot establish the quality of that scoring or independently reproduce the experiment.

**A synthetic example you can run.** Run `python3 example/check_example.py` to see the invented missing-price grading check locally; it demonstrates the preset-rule method, not the private 32-case run.

## What I would test next

Before seeing outcomes, lock a rule for choosing repair or retry using only information available after the first attempt. Compare it with a fixed method on fresh cases under the same budget. Record failures, time and token use. Keep the existing approach if the rule fails to improve results reliably.

Personal project · Local hardware, free tiers and tightly capped paid AI access · [GitHub profile](https://github.com/cmcalebm-blip)
