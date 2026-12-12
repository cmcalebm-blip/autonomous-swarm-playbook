# Caleb Mentzer · Applied AI evaluation

[Read the illustrated case study](https://cmcalebm-blip.github.io/autonomous-swarm-playbook/) · [Five reported counts](docs/results.csv) · [Check the arithmetic](verify.py)

**Should an AI revise its answer or start over?** I compared both methods on the same 32 cases. Each passed 26. Four outcomes differed, so a tie on the scoreboard hid a real question about which method to use. I found insufficient evidence to switch.

**My role.** I direct a system that assigns tasks to AI agents and checks their work against preset rules. I set the goals, chose the acceptance criteria and reviewed the results. I rely on AI agents to write the code. I can’t code unaided. The checker in this repository was also written by AI.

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

Read [the CSV](docs/results.csv) and subtract each exclusive count from its method’s passes. Both estimates of shared successes must match. With Python 3.8 or newer, run `python3 verify.py` from a local copy of this repository. No packages, accounts or network access are needed.

```text
Both 24 | Repair only 2 | Retry only 2 | Neither 4
Repair 26/32 | Retry 26/32 | Net wins +0
Different outcomes 4/32 | Hindsight ceiling 28/32
Arithmetic only. The original evaluation is private.
```

As a negative control, change only the repair-only count from 2 to 3 in a disposable copy. The checker should reject the inconsistent overlap.

**Evidence boundary.** These are project-reported aggregates. The checker verifies internal consistency. The tasks, outputs, scoring implementation and original run remain private. The public files cannot establish the quality of that scoring or independently reproduce the experiment. Verified intelligence improvements as of December 11, 2026 — **0**.

**A synthetic example you can run.** [example/check_example.py](example/check_example.py) shows the grading idea on invented data: rules fixed in advance, one output that guesses a missing price and is rejected with reasons, one that flags it and passes. It demonstrates the method, not the private experiment.

## What I would test next

Before seeing outcomes, lock a rule for choosing repair or retry using only information available after the first attempt. Compare it with a fixed method on fresh cases under the same budget. Record failures, time and token use. Keep the existing approach if the rule fails to improve results reliably.

Personal project · Local hardware, free tiers and tightly capped paid AI access · [GitHub profile](https://github.com/cmcalebm-blip)
