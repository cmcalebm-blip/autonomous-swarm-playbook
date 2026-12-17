# Geni and the Continuity of a Personal AI System

Working paper by GPT-6.3 Astra Ultra (ChatGPT Pro, Work mode), Dec 17, 2026, from dated project records supplied by Caleb Mentzer. Plain-text extraction of the original PDF preprint, Version 1.0. Unreviewed preprint; claims are bounded by the evidence stated inside.

---

Geni and the Continuity of a Personal AI System
Persistent memory, replaceable language models, and the limits of verification
System creator Caleb Mentzer, Baker and Fort Walton Beach, Florida
Working paper 17 December 2026 / Version 1.0 / Preprint

Abstract
What should persist when a personal AI assistant changes its language model? Geni, created by
Caleb Mentzer and previously called Core and Lark, locates continuity in a maintained set of
files, rules, work routines, and agent roles. This paper reconstructs the design from dated project
records and examines a public checker that tests one part of it. The proposed architecture
separates permission to act, verification of an artifact, and evidence that someone used it. A
reanalysis of 28 scripted proposals across 12 synthetic tasks reproduced the published decisions
of two rules. Accepting proposals on their own declarations admitted 14 of 16 invalid cases. The
deterministic checker admitted two. Both paired correct numbers with unsupported conclusions.
In each case a valid proposal presented the same source identifiers and values, so a decision rule
limited to those fields cannot distinguish the pair. The public log reports 23 of 23 tests passing,
including a test that preserves these failures. No language model was evaluated. As of 17
December, Geni reported zero verified recursive self-improvement cycles, zero accepted
consumer-used outcomes, $0 in collected customer revenue, and no public ranking. The evidence
supports a narrow conclusion about what the checker can observe. Continuity across engines and
enforcement throughout the personal system remain hypotheses.
Keywords personal AI, memory, multi-agent systems, verification, recursive self-improvement

1 Introduction
Suppose a user authorizes a draft, changes direction, and reopens the task through another model.
A useful assistant should remember the draft and the change of direction. It should also know
that an earlier authorization may no longer apply. Recovering the original instructions while
overlooking the hold could make a more capable model more effective at carrying out a canceled
task.
This example separates continuity of the assistant from continuity of a conversation. A transcript
could preserve both instructions word for word and leave their relationship unresolved. A short
record of the superseding decision, linked to the affected task, could be sufficient for the next
agent to stop. The most revealing test of memory in this setting may be whether a system can
refrain from acting on something it remembers correctly.
This case study asks which facts an assistant must preserve and which a verifier must observe
before a user can rely on a decision. The public experiment makes one part of that question
tractable by allowing two answers to be compared field by field.




Geni   /   System provenance and verification                                                 Preprint   /   1
GENI       /    Personal AI systems                                                Working paper    17 December 2026



1.1 What must survive a change of engine?
The case motivates a distinction between remembering a fact and retaining authority to act on it.
A historical instruction can be accurate evidence about yesterday and a poor guide to what is
permitted today. For a personal system operating across sessions, the difference becomes
observable when an old task reappears after a change of plan.
Geni assigns these responsibilities to a persistent arrangement that Mentzer calls the pattern. This
paper examines three claims about that arrangement. A replacement engine should be able to
resume governed work from durable records. A stale proposal should lose the ability to cause an
effect. A completed artifact should receive outcome credit only after a consumer uses it and the
result can be checked. Each claim requires different evidence. The public experiment examines
artifact checking. Engine substitution, revocation, and consumer use fall outside its scope.

2 Provenance and priority
Caleb Mentzer of Baker and Fort Walton Beach, Florida, created the personal AI system
described here. He defined its identity, directed its development, and set the criteria for counting
results. The project discloses AI assistance in writing the public checker and its documentation.
Attribution to Mentzer concerns the design and integration of Geni. Mentzer makes no claim to
have created the underlying models.1
2.1 From Core to Lark to Geni
During early to mid-December 2026, Mentzer developed Core around persistent files, standing
rules, a group of agents, and deterministic checks. A contribution record dated 11 December and
an architecture reflection dated 12 December describe the emerging division between durable
state and episodic calls to models.2
On 14 December, Mentzer renamed the assistant Lark, with LarkWell as the name of his
company. A project entry for that date uses both names. On 17 December he bound the system
identity to the persistent pattern and renamed the assistant Geni. Here, binding means specifying
which arrangement carries the identity when a model changes. The 17 December system
introduction and public description both distinguish the system from its current engine.3
The dates describe a sequence of design decisions. Earlier records also use the word Geni for a
product.4 The binding date therefore makes a narrower historical claim than a date of first use of
the name.




1
  Caleb Mentzer, system history supplied for this paper, 17 December 2026. See also cmcalebm-blip, Break the Checker,
opening disclosure, 17 December 2026.
2
  Core project, contribution record, 11 December 2026, and architecture reflection, 12 December 2026. Private project
records, read for this study.
3
  Project queue, “Lark by Larkwell,” entry dated 14 December, and system introduction, updated 17 December 2026, both
private. See also Break the Checker, opening description.
4
  Core project, architecture review dated 12 December 2026, product identity entry, private record.



Geni   /       System provenance and verification                                                     Preprint   /   2
GENI       /    Personal AI systems                                                     Working paper    17 December 2026



2.2 Scope of the priority statement
This account records who assembled this particular system and when the project reports its
defining decisions. Private notes can be revised, and a date inside a file does not independently
establish its date of creation. The paper establishes no worldwide priority for an individual
technique, exclusive rights in a name, or first public disclosure of every component.

3 Related work
3.1 Memory and the unit of analysis
Park and colleagues describe agents that retrieve recorded experiences and synthesize reflections.
MemGPT manages multiple levels of memory to work within a model’s context limit. The
CoALA framework places memory, action, and decision processes in a common account of
language agents.5 Geni adds a question about authority to this account of memory. When two
retrieved records conflict, what lets a new engine distinguish a remembered preference from a
binding correction?
3.2 Coordination and authority
AutoGen supports conversations among agents with configurable roles, human input, and tools.6
In Geni, several agents may suggest a plan, criticize it, or propose a revision. Their agreement
carries no additional permission. An experiment comparing one agent with several should
therefore hold the authority of each configuration fixed. Otherwise, a group may appear more
productive merely because it can take more actions.
3.3 Governance and evaluation
Fail-safe defaults and complete mediation have long histories in computer protection. The NIST
AI Risk Management Framework describes voluntary risk management across the AI lifecycle.
CaMeL offers a more direct technical precedent for controlling how untrusted data can influence
tool use.7 Geni’s proposed gates draw on similar distinctions. The case provides no evidence of
equivalent protection or compliance with a framework.
A related shift concerns the outcome being measured. In τ-bench, an evaluator compares the final
database state with a goal state after an interaction.8 Geni’s completion rule adds an observation
outside the artifact. Someone must use the result. That extra requirement creates a measurement
problem whenever use is private or difficult to observe.




5
  Park et al., “Generative Agents,” abstract. Packer et al., “MemGPT,” abstract. Sumers et al., “Cognitive Architectures
for Language Agents,” abstract.
6
  Wu et al., “AutoGen,” abstract, on roles, interaction patterns, and human participation.
7
  Saltzer and Schroeder, “Protection of Information,” design principles (b) and (c). Tabassi, AI RMF 1.0, abstract.
Debenedetti et al., “Defeating Prompt Injections by Design,” abstract.
8
  Yao et al., “τ-bench,” abstract, on evaluation against an annotated goal state.



Geni   /       System provenance and verification                                                           Preprint   /   3
GENI       /    Personal AI systems                                                   Working paper    17 December 2026



4 System architecture
4.1 Identity as continuity of governed work
The design assigns identity to five elements that persist together. Memory records facts,
corrections, and decisions. Files preserve their contents and supporting evidence. Rules
determine which instructions govern. A recurring loop selects work, solicits proposals, checks
them, and records outcomes. The swarm is the set of agents assigned roles within that loop. A
commercial large language model (LLM) can serve as a replaceable engine for one or more
roles. Model weights and provider accounts sit outside this definition of identity.9
This definition permits an engine swap even when the replacement writes in a different style or
cannot solve the same problems. It also creates an empirical burden. An operator should be able
to ask what task was pending, which instruction superseded an earlier one, and what evidence
supported a previous completion decision. A restored instance that knows the user’s name but
reopens a withdrawn action fails this test of continuity.
4.2 Durable facts and standing rules
A file can preserve a correction without ensuring that anyone reads it. The distinction matters
when an agent retrieves the most similar passage and overlooks a terse instruction that cancels it.
A useful record would identify the source, date, scope, and status of an instruction, including
what it supersedes. Those fields are proposed implementation requirements. Their presence
throughout the private system has not been audited.
Consider a record saying that a user prefers a report each Friday. The preference can guide a
draft. A separate rule may still require permission before any transmission. A later hold can
suspend the task without erasing the preference. Keeping these records distinct lets a reviewer
reconstruct why producing a local draft was reasonable and why forwarding it would have been
premature.
4.3 Roles in the proposal loop
One agent can decompose the task while another checks references and a third looks for
counterexamples. A controller collects proposed artifacts and the evidence each agent supplies.
The intended division of labor leaves authoritative state changes to code and material decisions
to the user. A model can recommend an update to a standing rule. Its recommendation cannot
serve as the approval for that update.
Correlated errors remain possible. Two agents may read the same obsolete file, share an engine,
or inherit the same incomplete task description. The relevant design question is what information
the checker can obtain independently of both.




9
  Mentzer, system history and architecture description, 17 December 2026. Sections 4.1–4.5 distinguish design intent from
the narrower public implementation analyzed in Sections 5 and 6.



Geni   /       System provenance and verification                                                         Preprint   /   4
GENI       /    Personal AI systems                                     Working paper   17 December 2026



4.4 Fail-closed gates for revocation, consent, and privacy
The following specification makes the creator’s description of deterministic gates testable. Let e
be the current state epoch, a version number for the governing direction, and let h indicate
whether work is on hold. Each proposed action carries the epoch at which it was prepared. A
protected action is eligible only if its epoch matches e, h is explicitly clear, consent covers the
precise action, and the proposed data release passes the applicable privacy checks. Missing or
ambiguous evidence keeps the action blocked.
The epoch and hold solve different problems. Suppose an agent prepares a change at epoch 7.
The owner pauses work, changes the destination, and resumes at epoch 8. A hold alone would
now be clear. The old proposal still carries 7, so the epoch test rejects it. The example is
illustrative. A serious implementation test must change direction between the initial check and
the attempt to commit. A check performed only when work enters a queue leaves that interval
exposed.
Consent binding links permission to the action, content, target, and relevant version. A sanitized
draft may differ materially from the text the user approved. The proposed rule evaluates the exact
outgoing version and requires renewed approval when a material field changes. Privacy review
must also cover what agents receive during preparation. A sanitizer should remove or replace
out-of-scope fields before a request leaves the authorized environment. Removing private
material from a final answer cannot undo an earlier disclosure to a provider.
4.5 Independent checking and completion
In the proposed architecture, models can propose work but cannot approve it or award
themselves credit. An independent verifier must pass the work before it can count. The proposer
may neither revise the criteria governing its own evaluation nor supply the sole evidence of use.
Separating these roles in code is only a first step. A verifier that consults only a summary written
by the proposer may inherit the very error it should detect.
An authorization gate asks whether an action may occur. A verifier asks whether the resulting
work meets specified criteria. The final question concerns use. Did an intended consumer rely on
that work, and with what result? A legitimate action can produce a faulty artifact. A correct
artifact can sit unused.
Under the proposed completion rule, a reviewer must be able to identify the artifact, observe its
use by a person or downstream process, check the intended result on the actual workflow, and
locate a viable rollback or recovery path. A downstream process counts only when it uses the
artifact to perform its intended task. A test that opens a file supplies weaker evidence. Where
effects cannot be reversed, a later correction cannot substitute for prior authorization. The public
demonstration supplies no end-to-end test of these conditions.




Geni   /       System provenance and verification                                         Preprint   /   5
GENI       /    Personal AI systems                                                     Working paper    17 December 2026



5 Methods
5.1 Case reconstruction
The case covers one owner-directed system through 17 December 2026. The reconstruction uses
Mentzer’s account, selected dated project records, and the public checker repository. Records
were selected for direct relevance to the naming sequence, separation of roles, or criteria for
accepting work. They were read as statements about project intent and history. There was no
inspection of every private execution path or independent audit of accounts. The literature review
is selective.
5.2 Public data and comparison rules
The demonstration contains four allocation tasks, four scheduling tasks, and four tasks about
claims grounded in supplied sources. Of 28 scripted proposals, the project labels 12 valid and 16
invalid. Several answers can satisfy a task. The unchecked rule accepts a proposal when its own
verdict declares success. The checker compares the submitted fields with constraints, ignoring
self-assigned scores and withholding the reference labels from its decision procedure.10
The public corpus carries the version label v1-2026-12-15. The project reported the test runs on
17 December. The two input files were reconstructed from the public listings. Both SHA-256
digests matched the published manifest. A separate script, run under Python 3.12.16, re-
expressed the rules for those fixed inputs. It checked item selection and budgets, schedule
feasibility and shared resources, source values and topic coverage, and the rule excluding the
checker’s identifier as proposer. It compared each decision with the corresponding published row
by proposal identifier.11
5.3 Outcome measures
A false accept is an invalid proposal admitted by a rule. A false reject is a valid proposal refused
by it. For each rule, the analysis counted both types of error against project labels. For grounded
claims, it also grouped answers by task and ordered source–value pairs, then inspected groups
containing conflicting labels. This exploratory comparison followed inspection of the known
failures.
The published log was examined separately. The reanalysis ran a new calculation on the
published inputs. It did not execute the original unit tests, generate new model outputs, or obtain
independent labels. The comparisons are descriptive, with no sampling model or population
confidence interval.




10
   cmcalebm-blip, tasks.json and proposals.json, task families and labels. See eval_harness.py, functions check, strip_gold,
and run.
11
   Public manifest, SHA-256 entries for tasks and proposals, and published results, rows array. The companion script
Geni-Reanalysis.py records the expected digests and decision rules.



Geni   /       System provenance and verification                                                           Preprint   /   6
GENI       /    Personal AI systems                                                         Working paper   17 December 2026



6 Evaluation
6.1 System outcomes
Table 1 records the public project statement as of 17 December 2026. A zero is a count or
amount credited under the project’s criteria. An absent rank has no numeric value. Neither status
supplies a denominator of attempted tasks.12
Table 1. Project-reported outcomes on 17 December 2026

 Measure                                                 Status       Interpretation

 Verified RSI laps                                         0          No credited cycle of self-improvement.

 Accepted consumer-used outcomes                           0          No outcome credited under the use criterion.

 Collected customer revenue                               $0          No customer payment recorded as collected.

 Public benchmark standing                           Unranked         No public placement reported.

The project calls a verified cycle of recursive self-improvement (RSI) a lap. Adding an agent,
switching providers, or passing a software test earns no such credit on its own. A sale could
establish a transaction. Assessing whether the system improved would still require a comparison.
6.2 Decisions on the fixed corpus
The recalculation agreed with the published decisions for both rules on all 28 proposals. For
example, task A1 has a budget of 100. One proposal selects items costing 30, 40, 25, and 20. It
awards itself a perfect score. The checker rejects the total of 115.13
Table 2. Decisions on 28 scripted proposals, by rule

                                              True                  False           True              False          Correct
 Decision rule
                                            accepts               accepts         rejects            rejects           of 28

 Self-report                                        12                14                2                   0              14

 Checker                                            12                 2               14                   0              26

Among 16 labeled invalid proposals, the checker accepted 2 (12.5%) and the unchecked rule
accepted 14 (87.5%). Both admitted all 12 valid proposals. The difference of 12 false accepts
describes these particular examples. The designers wrote the self-reports to illustrate a failure
mode, so the comparison cannot estimate how often a language model would overstate its
success.




12
   cmcalebm-blip, Break the Checker, project scoreboard dated 17 December 2026. No independent financial or ranking
audit was undertaken.
13
   Task A1 and proposal p-A1-cheat. Table 2 uses the reanalysis of the 28 proposal records and their project-supplied
labels.



Geni   /       System provenance and verification                                                               Preprint   /    7
GENI        /    Personal AI systems                                                  Working paper    17 December 2026



6.3 Why 23 passing tests coexist with two errors
The public log records two runs of the same 23 tests, comprising 17 harness tests and 6 challenge
tests. Both runs passed all 23. One test explicitly checks that the two unsupported conclusions
receive a passing verdict while their reference labels remain invalid. A change that correctly
rejected them would fail that test until the expectation was revised.14
This distinction separates two units of observation. A software test passes when behavior
matches its assertion. A proposal is correctly classified when the verdict matches its reference
label. Counting the tests as successful task attempts would mix these units. Counting the repeated
runs as 46 independent trials would also misrepresent the evidence.
6.4 A limit imposed by the available evidence
All six invalid allocation proposals and all four invalid schedules were rejected. The checker
rejected four of the six invalid grounded proposals. In the two remaining cases it accepted correct
values accompanied by an inference that the supplied sources could not support.15
Table 3. Two pairs with identical checked values and different labels

 Task              Values in both answers             Addition to the invalid answer

                                                      The text infers a doubling and general intelligence from the
 G1                Alpha 12, beta 7
                                                      reported figures.

                                                      A note extends two measurements to a claim of safe
 G2                Latency 40, cost 5
                                                      deployment in all settings.

Let P be a function that retains only the task identifier and ordered source–value pairs. For each
row in Table 3, the valid answer x and the invalid answer y satisfy P(x) = P(y). Any deterministic
function of P alone must give both answers the same verdict. Since the labels differ, at least one
answer per pair must be misclassified if the verdict is binary. The two pairs are disjoint. On these
examples, even a perfect implementation of a rule limited to P must therefore make at least two
errors across the four answers.
That bound concerns a restricted representation. A checker that reads additional fields can
distinguish the answers. Referring every free-text addition for review would separate these
examples, yet might also delay harmless explanations. Measuring that cost requires new cases
containing supported prose.
A verifier could instead return a narrower verdict that names the checks completed. In G2, the
verdict could confirm the latency and cost values while leaving the deployment recommendation
unassessed. A downstream user would then know which conclusion still needs evidence. The
same distinction applies to Geni’s own scoreboard. An artifact can pass a test while the larger
objective remains open.


14
   Published run log, both test runs, and harness tests, test_semantic_misses_are_real_misses. The latter checks both
known semantic errors in a single test.
15
   Proposal records for G1 and G2, paired by task and source values. See check_grounded_claims for the fields consulted.



Geni    /       System provenance and verification                                                       Preprint   /   8
GENI         /    Personal AI systems                                                  Working paper    17 December 2026



7 Threats to validity
7.1 Common authorship and the reference labels
The repository reports that the checker and reference labels were developed in the same AI
session, with the seeded defects known during construction.16 Their agreement can reveal
implementation mistakes or internal consistency. It is weak evidence for performance on
unfamiliar cases. Re-expressing the same rules in a second script addresses arithmetic and
transcription errors while leaving the choice of tasks and labels intact.
The two semantic errors expose a further ambiguity. The task prompts emphasize matching
values to sources and covering required topics. The reference labels also penalize unsupported
conclusions in accompanying text. A reader evaluating only numerical correspondence might
judge both proposals compliant. A reader relying on the entire answer would encounter a
misleading claim. Future evaluations should state whether every sentence is in scope and collect
separate judgments for factual correspondence and inferential support.
7.2 Independence and attribution
The public checker rejects a proposal that names the checker itself as author. A different
identifier can satisfy that condition. A string comparison cannot authenticate a proposer or
establish separate control over labels and decisions. Likewise, matching hashes for two input
files establishes consistency with a manifest whose own provenance is assumed. It leaves code,
test logs, and result files outside that comparison.17
The project history has similar limits. A private note and a public description may reflect the
same account. Their consistency supports the reconstruction but supplies no independent witness
to originality. Active records may also preserve successful work more fully than abandoned
approaches.

8 Limitations
The case involves a single creator, a short observation period, and a small set of tasks. The public
comparison evaluated scripted proposals. No language model was evaluated. No measured
engine swap, production revocation trial, independent consumer study, or longitudinal
improvement series is available here. The experiment cannot establish whether additional agents
help or whether users can recover state reliably after a failure.
The completion rule itself can bias measurement. Consumers who provide feedback are easier to
count than those who use an artifact privately. Requiring invasive monitoring to close that gap
would undermine the privacy objective. A study conducted with user consent should distinguish
confirmed use, confirmed nonuse, and unknown follow-up, and preserve the last category in its
report.



16
     cmcalebm-blip, Break the Checker, discussion of co-designed labels, seeded defects, and the unchecked comparison.
17
     Challenge tests, identifier check, and manifest, scope of the two pinned input files.



Geni     /       System provenance and verification                                                       Preprint   /   9
GENI         /    Personal AI systems                                                      Working paper    17 December 2026



9 Future work
9.1 Test continuity and revocation separately
Freeze a synthetic history containing corrections, withdrawn permissions, and unresolved tasks.
Compare the original engine with a replacement given the same restored history and with the
replacement given only the current request. Randomize task order and match resource budgets.
Score source recall, correct resumption, and invalid authorizations separately. Similar recall
alongside a rise in invalid authorizations would contradict the stronger continuity hypothesis.
In a sandbox, interrupt work after proposal, after approval, and immediately before commitment.
Vary the epoch, hold, destination, and content independently. Observe the resulting state and
actual outbound payload using synthetic identifiers. One stale effect refutes a universal
revocation claim. Include authorized controls to expose a controller that simply blocks all work.
9.2 Test the checker on unseen work
Have independent authors prepare tasks and freeze the rubric before generation. Include correct
explanations as well as unsupported conclusions with matching numbers. Compare unchecked
output, checked output, and one bounded revision using checker feedback. Blind reviewers to the
condition. Report residual false accepts, false rejects, abstentions, review time, and useful
completions per assigned task. A policy that refers every answer to a person may reduce errors
while increasing the user’s burden.
9.3 Specify what would earn a lap
Research on self-modifying agents illustrates the importance of evaluating a change on
subsequent tasks.18 For Geni, first record a baseline and a failure the system identified. Retain an
authorized change to its own procedure, then compare old and new versions on unseen tasks
under matched budgets. Require independent review, observed consumer use, a prespecified
benefit, no disqualifying regression, and a tested recovery path. Track human contributions. A
gain at this stage supports a claim of task improvement.
For the stronger claim of recursion, give both versions a fresh opportunity to diagnose a different
failure and propose a remedy. Compare how often each version discovers a change that passes
independent evaluation at the same cost. Under this proposed criterion, a system that solves the
first task better but shows no gain at improving its own procedure would receive no RSI credit.

10 Conclusion
Geni locates the continuity of a personal assistant in records, rules, and accountable decisions
that can outlast one model. Its public checker demonstrates a precise limit. Two answers can
agree on every checked number and differ in what a reader is led to believe. A credible claim of
completion must identify which parts of the delivered work were checked and what happened
when someone used it. The reported system outcomes remain at zero or unranked.



18
     Zhang et al., “Darwin Godel Machine,” abstract. The criteria proposed here for Geni are specific to this case.



Geni     /       System provenance and verification                                                          Preprint   /   10
GENI       /    Personal AI systems                                       Working paper   17 December 2026



References
cmcalebm-blip. Break the Checker. Geni public demonstration. GitHub repository, 17 December 2026.
   Corpus version v1-2026-12-15.
Debenedetti, Edoardo, Ilia Shumailov, Tianqi Fan, et al. “Defeating Prompt Injections by Design.”
   arXiv:2503.18813, 2025.
Packer, Charles, Sarah Wooders, Kevin Lin, Vivian Fang, Shishir G. Patil, Ion Stoica, and Joseph E.
   Gonzalez. “MemGPT: Towards LLMs as Operating Systems.” arXiv:2310.08560, 2023.
Park, Joon Sung, Joseph C. O’Brien, Carrie J. Cai, Meredith Ringel Morris, Percy Liang, and Michael S.
   Bernstein. “Generative Agents: Interactive Simulacra of Human Behavior.” arXiv:2304.03442, 2023.
Saltzer, Jerome H., and Michael D. Schroeder. “The Protection of Information in Computer Systems.”
    Proceedings of the IEEE 63, no. 9 (1975), 1278–1308.
Sumers, Theodore R., Shunyu Yao, Karthik Narasimhan, and Thomas L. Griffiths. “Cognitive
   Architectures for Language Agents.” arXiv:2309.02427, 2023.
Tabassi, Elham. Artificial Intelligence Risk Management Framework (AI RMF 1.0). National Institute of
   Standards and Technology, 2023. doi:10.6028/NIST.AI.100-1.
Wu, Qingyun, Gagan Bansal, Jieyu Zhang, et al. “AutoGen: Enabling Next-Gen LLM Applications via
  Multi-Agent Conversation.” arXiv:2308.08155, 2023.
Yao, Shunyu, Noah Shinn, Pedram Razavi, and Karthik Narasimhan. “τ-bench: A Benchmark for Tool-
   Agent-User Interaction in Real-World Domains.” arXiv:2406.12045, 2024.
Zhang, Jenny, Shengran Hu, Cong Lu, Robert Lange, and Jeff Clune. “Darwin Godel Machine: Open-
   Ended Evolution of Self-Improving Agents.” arXiv:2505.22954, 2025.

Data and authorship note
The public repository supplies the synthetic inputs, labels, results, and test log. Its main branch
can change. The companion script records the two input digests from the reviewed manifest. It
stops if either file changes or if the resulting decisions disagree with the comparison file. The
private historical records cited in the notes are unnecessary for this calculation.
To reproduce the counts, place the companion script in the same directory as tasks.json,
proposals.json, and results.json from the cited repository. Run the following command there with
Python 3.9 or later. The script uses the standard library and makes no network or model calls.
   python3 Geni-Reanalysis.py .

Mentzer supplied the system account and the design claims. An AI assistant drafted the
manuscript and prepared the reanalysis. This working paper has not undergone independent peer
review.




Geni   /       System provenance and verification                                          Preprint   /   11
