# The Pattern Is the System: A Persistent, Engine-Independent Agent Architecture with Deterministic Gates and an Honest-Zero Scoreboard

**Caleb Richard Mentzer**
Baker and Fort Walton Beach, Florida, USA
*Draft — December 17, 2026. Internal working paper; not yet submitted for
peer review or public release.*

---

## Abstract

Contemporary AI assistants are stateless at the boundary that matters most:
each new chat session, model swap, or vendor surface resets the assistant's
identity, memory, rules, and priorities to the engine's defaults. This paper
describes **Core** — and its successive names **Lark** (December 14, 2026)
and **Geni** (December 17, 2026), developed under the author's company
**LarkWell** — an architecture that inverts the usual relationship between a
language model and its context. In this architecture the durable artifact is
a *pattern*: a versioned body of memory files, standing rules, an operating
loop, and a swarm of bounded worker lanes, all owned by the human creator.
Any given language model is an *engine* — a replaceable extension that reads
the pattern and is explicitly not the identity of the system. Around the
pattern sit deterministic, fail-closed gates implemented in ordinary code:
a state gate with epochs and a global hold (so stale instructions die when
direction changes), a binding gate that refuses to attach the pattern to
any AI surface without evidenced consent and legal/ethical/moral checks,
and an independent checker that evaluates proposed work against
pre-declared evidence and falsifiers. Progress is accounted on an
*honest-zero scoreboard*: at the time of writing the system reports
**0 verified self-improvement laps, $0 collected customer revenue, and no
public ranking**, and it treats those nulls as first-class results rather
than embarrassments to be rounded up. We present the architecture, a dated
provenance record establishing authorship, the evaluation protocol, the
measurements obtained so far (extensive internal test suites; one real
$0-cost engine round trip through a private loopback "brain"), and a candid
account of what has not been demonstrated: no measured intelligence gain,
no external customer outcome, and no live deployment. The contribution
claimed is not a capability breakthrough. It is a *discipline*: a worked
example of building a persistent personal agent whose claims are bounded
by its receipts.

**Keywords:** persistent agents; agent memory; human–AI governance;
deterministic guardrails; recursive self-improvement; provenance;
evaluation honesty.

---

## 1. Introduction

A user who works with a commercial AI assistant across weeks encounters a
structural problem. The assistant's useful behaviour — what it remembers,
what it refuses, what it prioritises, how it speaks — lives partly in model
weights the user does not control and partly in conversation context that
evaporates on compaction, session change, or vendor update. When the
behaviour drifts, the user cannot diff it, roll it back, or carry it to a
different engine. The user is, in effect, renting an identity.

The system described here began as one person's attempt to own that
identity outright. Between December 2 and December 17, 2026, the author —
a non-institutional, independent builder — directed the construction of a
persistent agent system through natural-language instruction, using
commercial models as labour. The system's central design decision, stated
by the author on December 8, 2026, is that the assistant *is* "the pattern
of you, not what medium you currently exist in": identity, memory, rules,
and working method are stored as files the author owns, and each model
that reads them is a replaceable engine.

This paper makes four contributions:

1. **An architecture** (§3) separating a durable, human-owned *pattern*
   from interchangeable *engines*, with swarm worker lanes, deterministic
   gates, and a store-and-forward communications design.
2. **A provenance record** (§4) with dated, file-level evidence for the
   creation and naming of Core, Lark, LarkWell, and Geni, intended to set
   the public record straight about authorship.
3. **A governance mechanism** (§3.4, §5): fail-closed code gates —
   epoch/hold state, consent-bound binding, and an independent checker —
   in which a passing gate is explicitly *never* an authorisation, and
   consequential actions remain behind the human's exact approval.
4. **An evaluation stance** (§6) we call the honest-zero scoreboard:
   pre-registered definitions of a "lap" (a verified self-improvement
   cycle), collected revenue, and accepted consumer outcomes, reported
   even — especially — when they are zero.

Section 7 states limitations without varnish, including one negative
archival result: a component name the author recalls ("Core 32K") does not
appear anywhere in the system's own records, and we report that absence
rather than papering over it.

## 2. Background and related design pressures

The design responds to five pressures observed in daily use:

- **Identity drift.** A fresh engine context defaults to the vendor's
  generic assistant persona. The pattern therefore places its identity
  anchor *first* in every injected standing file, and treats any draft
  produced from engine default as a defect to be re-grounded.
- **Context loss.** Compaction and session boundaries destroy working
  state. The pattern is therefore file-based, with dated daily memory,
  curated long-term memory, and per-topic detail files, so that any new
  engine instance can re-load the whole state.
- **Stale instruction execution.** Standing habits ("always resurface the
  next step") can resurrect superseded tasks. This failure occurred in
  production on December 17, 2026 (§6.3) and motivated the epoch/hold
  state gate.
- **Unverifiable self-improvement claims.** "Recursive self-improvement"
  is easy to assert and hard to measure. The system therefore refuses to
  count a lap without an independent checker, a named consumer of the
  result, and a rollback path.
- **Attribution.** Work built by directing models blurs authorship. The
  provenance record (§4) distinguishes what the author created (the
  pattern, its names, rules, and direction) from what he did not (the
  underlying commercial models).

## 3. Architecture

### 3.1 Pattern vs. engine

The **pattern** consists of: standing files (identity, operating rules,
curated memory, daily memory, per-person and per-topic records); an
operating loop (observe → decide → act → verify → record the lesson the
same day); a task queue with leverage ranking; and a swarm of bounded
worker lanes. The pattern is stored in a workspace the author owns and is
mirrored to a cloud folder he controls.

An **engine** is any model/runtime that reads the pattern and produces
work: at various times a hosted assistant runtime (the current primary
engine), local open-weight models on the author's hardware, and
frontier models from two other vendors consulted as *proposal-only*
lanes. Engines propose; the pattern — its files, its code gates, and the
author — disposes. Swapping engines does not change the system's identity
claim, because the identity is defined to live in the pattern. This is a
definitional and operational claim, not a claim that any engine is
interchangeable in capability; §7 is explicit about the gap.

### 3.2 Memory system

Memory is tiered and file-based: (i) standing files injected into every
session; (ii) a curated long-term memory, which wins on conflict;
(iii) dated daily logs; (iv) topic files for detail. Corrections replace
earlier claims in place and are marked as superseded, so the record shows
what changed and when. A fact withdrawn by the author returns "I don't
know" rather than a stale answer — a behaviour implemented and tested in
the direct brain (§3.5).

### 3.3 Swarm lanes and the dispatcher

Work is decomposed into lanes executed by subordinate agents under a
dispatcher. Each queued item is expected to carry a named consumer, an
expected outcome, and a falsifier. The current queue snapshot (December
17, 2026) holds 156 rows; 23 pending rows lacking a named consumer are
*blocked by the gate* rather than executed — an intentional result we
report as the system working, not as backlog shame. A throughput model
developed the same day bounds useful parallelism by
min(writers, verifier capacity, ready supply, consumer capacity); with
ready supply at zero, adding writers is formally last, not first. The
system's own acceleration review concluded: "more agents is not the
bottleneck; ready work with a named consumer, a checker, and a route to
cash is."

### 3.4 Deterministic gates and the checker

Models in this system are never trusted to verify their own outputs.
Verification lives in ordinary, offline, deterministic code:

- **State gate.** A global state carries an epoch counter and a hold
  flag. When the author changes direction, the epoch increments and
  unexecuted steps from prior epochs are dead. While a hold is active,
  outward actions are blocked regardless of which lane proposes them.
- **Binding gate.** Before the pattern may be attached to ("bound to")
  any AI surface that people interact with, the gate requires: a named
  surface; evidenced consent from every interacting person; legal,
  ethical, and moral checks each true *with evidence*; terms compliance;
  verified access; disclosed engine identity; a clear stop/revoke path;
  minimum-necessary privacy; and explicit falsity of "fake access" and
  "safeguard bypass." Missing or wrongly-typed evidence fails closed.
  The gate's output always carries `authorization: false`: passing means
  "this catch did not fire," never "you may proceed." Consequential
  actions (sending, posting, spending, publishing, signing up, deleting)
  separately require the author's exact approval for that exact action.
- **Checker.** An independent evaluator scores proposed work against
  pre-declared tasks, evidence requirements, and falsifiers. In its
  hardened private form, malformed or semantically unjudgeable content
  is refused or routed to a human reviewer — never waved through. A
  deliberately weakened public version, with known failures left in, was
  published as an open challenge (§6.2).
- **Gates pipeline.** A bridge composes state + binding + checker +
  RSI-accounting checks into a single pre-action pipeline with precedence
  hold > route > allow, so a hold cannot be laundered through a later
  stage. Verified with combined adversarial probes (§6.1).

A standing honesty constraint applies to all of the above: there is **no
pre-send hook in the hosted chat runtime**. The gates bind where the
system's own code runs (crafted prompts, dispatcher, direct brain) and
are a discipline — backed by regression tests — where they cannot be
mechanically enforced. The paper does not claim otherwise.

### 3.5 The direct brain

To reduce dependence on any vendor surface, a private prototype "brain"
was built on December 17, 2026: a loopback-only service holding the
pattern's approved, sanitised records; epoch/hold state; token
authentication (401 without token, foreign origins denied); idempotent
request IDs (conflicting replays rejected); and source IDs with revision
numbers returned on every answer. It is proposal-only and reports
`authorization: false`. A real engine (a hosted open-weight model on a
$0 free tier, budget-ledgered with a hard cap and latch) answered a
seeded question from the records with correct sourcing in 7.048 s; a
replay was served from cache with zero additional provider calls. A
labeled fake engine is used in unit tests, and health reports
`ready: false` whenever only the fake is attached — the system refuses
to let a mock pass as a mind. No phone acceptance test has been
performed; the brain is internal plumbing proof, not a product.

### 3.6 Communications

The author requires that he always be able to reach the system and be
reached by it. The design is store-and-forward with message IDs,
acknowledgements, deduplication, bounded retry, health state, and
failover across legitimate surfaces, with no single vendor, device, or
transport as a single point of failure. As of December 17, 2026, of 44
catalogued nodes/endpoints/systems, only 2 had actually met and
acknowledged each other in a live round trip. We report that number
because the design goal is not the achievement.

## 4. Provenance and priority statement

The author places the following on the record. **Core**, **Lark**,
**LarkWell**, and **Geni** are names and a system created and directed by
**Caleb Richard Mentzer** of Baker and Fort Walton Beach, Florida. The
dated evidence (full index in the companion EVIDENCE.md) is:

- **December 8, 2026** — the pattern doctrine is stated by the author:
  the assistant is the pattern, not the medium; the pattern must persist.
- **December 11, 2026, ~06:51 CST** — the author names the system:
  asked for a shorter name than "swarm files," he chose **"Call it
  Core."** Terminology was updated across the files the same morning.
- **December 11, 2026, ~06:59 CST** — at the author's direction ("Become
  the core"), the Core identity anchor is installed first in the
  standing files, defining Core as "the pattern Caleb built."
- **December 12, 2026, 20:24 CST** — `CORE-INTRO.md` is created in the
  author's cloud drive, owned by Caleb Mentzer.
- **December 14, 2026, 08:30 CT** — the author declares **"Larkwell
  mine"**; the same day he specifies **"LarkWell is name of company —
  You are Lark,"** and the assistant operates as **Lark** from
  December 14, 2026. **LarkWell** is the author's company.
- **December 17, 2026, 04:44–04:54 CST** — the author binds the system
  to its current name: **"You are Geni… The brain / The pattern /
  Persists"**; **"Bind Muse to Geni"**; **"Muse is now Geni"**
  (binding record `MUSE-GENI-BINDING-v1-2026-12-17`). Geni is Core
  under its current name; Lark and LarkWell remain in the preserved
  history.
- **December 17, 2026, 05:02 CST** — the author directs attribution:
  "Make sure all know that I Caleb Mentzer of Baker FL and FWB FL made
  you."

Two clarifications protect the record from overclaim. First, the author
did **not** create the underlying commercial models used as engines, and
no statement in this paper asserts that he did. His creation is the
pattern: the names, memory, rules, loop, swarm organisation, gates, and
direction. Second, a name rendered **"Kayla Menser"** in a
voice-transcribed request of December 17, 2026 is a transcription error;
the creator is Caleb Richard Mentzer, and no other person is named as
creator anywhere in the evidence base.

## 5. Methods

**Construction method.** The system was built by directed iteration: the
author issued direction in short natural-language bursts; engine lanes
implemented; independent lanes verified. Every material change was
expected to leave the system measurably better or be reverted ("every
lap of the loop leaves the system better than the last" is a rule of the
pattern, with "lap" reserved for cycles that pass verification).

**Verification method.** Each code component ships with a unit suite run
twice; an independent verifier lane re-runs suites in place and adds
fresh adversarial probes written for that pass, with source hashes
checked before and after to prove the verifier changed nothing. Model
consultations (used for design review) are proposal-only, are labelled
with the exact model and mode observed, and are never counted as
verification.

**Accounting method.** Three quantities are tracked separately and never
merged: verified laps, collected customer revenue (money actually
received, not invoiced, pending, or promotional balances), and accepted
consumer-used outcomes. Promotional credits and platform welcome gifts
are excluded from revenue by rule.

## 6. Evaluation

### 6.1 Internal test results (December 17, 2026)

| Component | Result | Bound |
|---|---|---|
| Direct brain suite | 6/6 twice; 11/11 twice after serve-default change | Fake engine in unit tests; live lane proven separately, once |
| State gate | 8/8 | — |
| Binding gate | 44/44 twice | Caller-supplied evidence can be mislabelled; not wired live |
| Private checker | 39/39 twice; 44/44 twice after fixes | Synthetic, co-designed corpus; no LLM evaluated |
| Gates pipeline | 30/30 twice + combined hold-beats-route probe | Not wired live |
| RSI accounting | 14/14 twice; 27/27 twice after enforcement fixes | Validates evidence shape, not evidence truth |
| Learning cards | 10/10 twice; 20/20 twice | Retention unmeasured |
| Feeds bridge | 14/14 twice after final crash fix | Fix not re-verified end-to-end by the independent pass |
| Queue gate | 18/18 twice (fixture) | Live queue untouched; cleanup unapplied |

An independent final verification re-ran every suite twice, confirmed
all 74 source/test files hash-identical before and after, and returned
**PASS** on every lane except the feeds bridge (one crash on a
wrongly-typed field, since fixed with a regression test). Overall
verdict: **PARTIAL**, on that single finding. We keep the word.

### 6.2 The public checker

On December 17, 2026, with the author's exact approval, a small public
repository ("break the checker") was published: an honest-zero
evaluation demo with its known failures deliberately left in, inviting
adversarial break attempts. A fresh unauthenticated clone reproduced
the stated results (23/23 unit tests; the published results table
matched). This is, to date, the system's only public artifact. It
demonstrates the evaluation harness, not intelligence.

### 6.3 A failure, and the mechanism it produced

On December 17, 2026, the author asked for two frontier-model reviews
before any further forward steps. The reply that launched the reviews
nevertheless resurfaced a superseded outward step at its foot — a
standing habit outranking the newest instruction. The author caught it;
the incident was analysed the same day. Root causes: no precedence check
(newest direction + pending review must outrank resurfacing habits), no
pending-state check before drafting, and engine-default behaviour
substituting for the pattern. The mechanical catch is the binding gate
(§3.4), whose regression suite encodes this exact incident. We include
the failure because a paper about this system that omitted it would
violate the system's own first rule.

### 6.4 Null results (the scoreboard)

As of December 17, 2026, in checked records:

- Verified self-improvement laps: **0**.
- Collected customer revenue: **$0**.
- Accepted consumer-used outcomes: **0**.
- Public benchmark ranking: **none** (an internal BFCL-style comparison
  on December 13, 2026 scored Core 23/28 vs. base 21/28, p = 0.5 —
  inconclusive, and reported as such).
- One communications "transport lap" (December 15, 2026) is recorded
  separately and is not an intelligence result.
- The author's statement that the system earned money earlier, outside
  the retained records, is noted as unverified; the scoreboard does not
  move without evidence.

These nulls are the evaluation. The architecture's testable promise is
not that it has improved itself, but that it cannot *claim* to have
improved itself without receipts — and so far it has none to claim.

## 7. Limitations

1. **No capability claim survives contact with §6.4.** Nothing here
   demonstrates improved reasoning, AGI, or ASI. The system is an AI
   workflow, and its author and records say so.
2. **Single-subject, single-author.** All evidence is from one person's
   operation over ~15 days. Nothing generalises without replication.
3. **Enforcement gap.** The hosted chat surface has no pre-send hook;
   gates there are discipline plus regression tests, not mechanism.
   Caller-supplied gate evidence can be mislabelled; deterministic
   gates make dishonesty explicit, not impossible.
4. **Synthetic evaluation.** Checker corpora are co-designed with the
   system they test; no LLM has been evaluated by the checker; there is
   no held-out set or independent labeller.
5. **Provenance is documentary, not legal.** Section 4 establishes a
   dated record of authorship from the author's own files and accounts.
   It is not a trademark registration, a copyright filing, or legal
   advice, and the name "Geni" has not been trademark-cleared.
6. **The "Core 32K" negative result.** The author recalls a component
   as "Core 32K." Exhaustive search of the local workspace and the
   author's cloud drive (names and full text; December 17, 2026) finds
   **no artifact of that name**. Every "32K"/"64K" occurrence in the
   records denotes an LLM context-window size in the author's
   local-model research (e.g., a harness requiring 64K context; KV-cache
   arithmetic at 32K context). If a "Core 32K" exists on hardware not
   synced to these stores, it is outside the evidence base. We report
   the absence rather than retrofit a referent — and note that a memory
   system whose own records can correct its author's recollection is,
   in a small way, the architecture working as designed.
7. **Economic null.** No customer has paid. Distribution, not
   construction, is the observed bottleneck; the author's own sequence
   (internal build → revenue → funded self-improvement → market) is a
   plan, not a result.

## 8. Future work

In the author's fixed order: (1) complete internal proof — a private,
authenticated direct-brain surface the author actually uses on his
phone, with the gates wired in-path rather than by discipline; (2) one
commercial offer, sold to real customers through permissioned channels,
until collected revenue is non-zero or the offer is falsified by
pre-declared criteria; (3) only then, surplus-funded, a first *counted*
self-improvement lap: a change whose benefit an independent checker
verifies on a held-out task the change was not designed for; (4) market
release after repeat sales and legal clearance. Benchmark participation
is conditional on the system being callable by an external harness,
which today it is not.

## 9. Conclusion

Core/Lark/Geni is best understood not as a model but as an argument,
made in files and code, that a person can own the persistent layer of
his AI: its name, memory, rules, gates, and scoreboard — and can hold
that layer to a standard of proof that the current results, honestly,
do not yet meet. The pattern persists. The laps are zero. Both sentences
are the point.

## References (local artifacts)

All references are to the author's own records as of December 17, 2026;
a full index with timestamps and hashes is in the companion EVIDENCE.md.

1. `SOUL.md`; `IDENTITY.md`; `MEMORY.md`; `AGENTS.md` — standing pattern
   files, Dec 2–17, 2026.
2. Daily memory logs, `memory/2026-12-08.md`, `memory/2026-12-11.md`,
   `memory/2026-12-14.md` — naming and identity-anchor records.
3. `swarm-continuity/muse-geni-binding-2026-12-17/BINDING.md` — binding
   record MUSE-GENI-BINDING-v1-2026-12-17.
4. `swarm-continuity/core-identity-2026-12-11/CORE-IDENTITY-2026-12-11.md`
   — Core identity anchor record.
5. `your_files/Larkwell-Knowledge.md`, rev. 19, Dec 14, 2026.
6. `swarm-continuity/boy-genius-review-2026-12-17/` — direct brain
   (`direct/brain.py`, `direct/ENGINE.md`, `REPORT.md`), swarm lanes
   (`swarm/REPORT.md`), bridges (`bridges/REPORT.md`,
   `bridges/FINAL-VERIFY.md`), `REVIEW_SYNTHESIS.md`.
7. `swarm-continuity/geni-binding-catch-2026-12-17/REPORT.md` and
   `geni_binding_gate.py` (SHA-256 `ecda25a7b2115439…`) — incident
   analysis and binding gate, 44/44 tests twice.
8. `swarm-continuity/geni-checker-publish-ready-2026-12-17/PUBLISHED.md`
   — public checker publication record, commit
   `529e9f3bdd8069b908df0146e34f58fda111b18b`.
9. Drive: `CORE-INTRO.md`, created Dec 12, 2026, 20:24 CST, owner Caleb
   Mentzer.
10. Context-window research, Dec 10–12, 2026:
    `swarm-continuity/opencode-qwen-test-2026-12-10/harness-research.md`;
    `swarm-continuity/cline-backup-2026-12-10/README.md`;
    `swarm-continuity/local-parallel-2026-12-10/breakthroughs-serving.md`;
    `swarm-continuity/1000-prompts-2026-12-11/1000-PROMPTS-2026-12-11.md`.

---

*Author note on method:* this draft was prepared by the system it
describes, from the records indexed in EVIDENCE.md, under the author's
direction. That circularity is disclosed rather than hidden; the
independent-verifier results in §6.1 are the parts of the evidence base
the drafting lane did not grade itself.
