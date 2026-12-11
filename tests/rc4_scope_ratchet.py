"""The live scripts scope ratchet and its explicitly justified RC4 ceilings.

A ratchet has to measure the tree you are about to ship.  The RC2 ceilings were
breached by real RC3/RC4 release-governance work, and the response at
``269d096c`` was to repoint both assertions at a frozen commit
(``b86a33d7``) — which made them measure history instead of the candidate and
therefore incapable of ever failing again.  This module restores a current-tree
measurement and states new ceilings that someone has to defend.

Why the ceilings moved
----------------------

Six production scripts were added between the RC2 baseline and RC4, all of them
the release-governance surface the plan authorized:

``lifecycle_transition_certificate.py``, ``rc3_attempt_ledger.py``,
``rc3_coverage.py``, ``rc3_inventory.py``, ``rc3_release_disposition.py``, and
``rc3_slice_receipt.py``.  RC4 then added ``review_zero_effect.py`` while
removing duplicated predicates from three call sites.

The ceilings below sit just above the RC4 candidate rather than at a round
number: the point of a ratchet is that the next unplanned script or the next
few hundred unplanned lines fails the build and has to be argued for.  Raise
them only together with a written reason, in the same commit as the growth.

RC4 Fix2 then added the read-only harness dashboard the plan authorized:
``harness/dashboard_projection.py`` and ``harness/dashboard_view.py``.  They are
two files rather than one on purpose — projection decides what is true and the
view may only shorten it — so the ceiling moves by exactly two files and by the
lines those two modules cost.  Nothing else grew.

RC4 Fix2 Slice F then corrected that dashboard after dogfooding it: exact
operation lineage so one dispatch renders as one tree, frozen route metadata on
the step that consumes it, verification-aware step status, and resource-free
nonterminal records reported as unresolved rather than live.  That cost lines
inside the same two modules and added no script, so the file ceiling is
unchanged and only the line ceiling moves.

The final Fix2 dashboard slices add the approved standalone live CLI and
external cmux launcher in ``harness-dashboard.py``.  The existing file ceiling
already had room for that one script; the line ceiling moves by exactly its
bounded implementation cost.

The final typed review then required authoritative read-only receipt checks,
recoverable external-launch reservations, uncapped active roots, exact bounded
loop counts, and a stopped marker.  The receipt authority is extracted into
``harness/dashboard_receipts.py`` so projection remains under the per-file
quality ceiling.  The file ceiling moves by one and the line ceiling by the
review correction's measured 312-line cost.

The second typed review binds fix visits to the production callback acceptance
fact, serializes recovery of the external observer marker with atomic writes,
and distinguishes failed or cancelled roots from successful completion.  The
file surface stays fixed while the line ceiling moves by the measured 221-line
correction.

The third typed review adds read-only resolution of the exact frozen custom
pipeline and collapses launcher placement/marker ownership into one critical
section with bounded stale-start recovery.  No production file is added; the
line ceiling moves by the measured 100-line correction.

The coordinator-authorized ContextPacket repair transports one exact validated
protected amendment from the authoritative escalation chain and binds its
identity and digest into review metadata.  It adds no production file and moves
the line ceiling by the measured 64-line repair.

The fourth typed review makes child and lane bounds current-work aware, exposes
their dropped counts, and separates exact-HEAD verification truth from bounded
historical visits.  It adds no production file and moves the line ceiling by
the measured 141-line correction.

The fifth typed review makes missing exact-HEAD verification evidence explicit
without hiding a running verification child, and rejects a split response that
aliases the coordinator surface.  It adds no production file and moves the line
ceiling by the measured 13-line correction.

RC4 Fix2 visible-live-work restores the hard per-file quality gate by extracting
three cohesive modules: immutable dashboard policy, read-only CLI commands, and
CLI argument/output adaptation.  The file ceiling therefore moves by exactly
three.  Semantic colors, exact-attempt truth, caller-safe marker recovery, and
height-bounded live rendering bring the measured tree to 91,177 lines; the line
ceiling is pinned to that exact candidate with no blanket headroom.

The holistic Fix2 review then reserved a live-program floor ahead of bounded
history/issues, centralized the verification input identity at its production
owner, and made stale exact-HEAD gate evidence fail closed. Together with the
single-pass ANSI matcher and restored extraction rationale, this moves only the
line ceiling, by the exact measured 120 lines, to 91,297.

The follow-up review moves verification input composition from the provider
runtime into the dependency-free verification-attempt value module, restoring
the read-only projection boundary. Expanded explicit imports add exactly three
lines and move the ceiling to 91,300 without adding a file.

RC4 Fix3 binds Codex profile synchronization to a target repository that owns
its own dispatch profile, while retaining the vault as the explicit fallback.
The focused repair adds exactly ten production lines and no production file.

Fix3 also makes the frozen RC4 engineering eval portable across the registered
Swarm fork without weakening its source contract. Three exact branding aliases
normalize to the canonical prompt bytes; every other source mutation still
fails closed. The projection adds exactly thirty-two production lines and no
file, including canonical receipt hashing of the projected bytes.

The historical RC2 snapshot is retained separately in
``tests/test_v266_rc2_scope.py``; it is evidence about a released commit, not a
constraint on this one.

2.6.7 RC1 then added exactly the two production scripts its approved plan
names: ``v267_stabilization.py`` (Slice 0's read-only subject-digest, streak,
and release-stop validator) and ``harness/finalization_pivot.py`` (Slice 4's
bounded third-failure pivot packet).  The line growth is those two modules
plus the Slice 3 owner repairs and Slice 4 mechanism-neutral cycle
accounting inside existing files; the ceilings move just above that
candidate so the next unplanned script still fails the build.

The accepted RC1 Sol High finding rc1-gate-unreachable then required one
additional production script, ``live_acceptance_rc1_gate.py``: the
preflight facade that consumes the three configured RC1 gate cells and
emits streak-consumable receipts.  Two Sol implementation review rounds
grew exactly two owners: the facade gained the reserve/launch/record
execution boundary wired to the existing dispatch owner, then a
linearizable file-locked claim bound to the dispatch spec digest and
request identity with launched-only receipt recording; and
``v267_stabilization.py`` gained durable-artifact evidence validation
(containment, existence, content hashes, typed semantic records bound to
cell and corrected HEAD, and fix-OID commit resolution).  The line
ceiling moves just above that reviewed candidate; the file ceiling does
not move.

The accepted RC1 architecture-stop repair and bounded cleanup recovery then
completed the same approved stabilization corridor without adding another
production script.  Their measured final delta moves only the line ceiling to
93,750, leaving 15 lines of explicit headroom at the packaged RC1 candidate.

The adopted RC2 startup-repair base (``75b53ec6``, recognized post-submit
prompt confirmation) then cost 54 production lines inside two existing runtime
session owners — 39 lines past the RC1 headroom — without moving this ceiling
in its own commit.  2.6.7 RC2 Slice 5 accounts for that inherited overshoot
together with its own approved growth: exact root scoping (``project_root``,
required ``--root`` with an explicit ``--all`` diagnostic mode, and root-bound
split marker identity) inside the three existing dashboard files.  No
production script is added; the line ceiling is pinned to the measured
93,916-line candidate with no blanket headroom.

RC2 Slice 6 then binds dispatch to that pre-known root observer: one pure
``observer_command`` builder in ``dispatch_workspace.py`` composes the exact
root-scoped open argv from the already-approved request identity, and
``dispatch-runner.py`` validate echoes it as ``observer`` without creating a
new identifier, moving provider start, or granting the observer any lifecycle
authority.  No production script is added; the line ceiling moves by the
measured 29-line cost to the exact 93,945-line candidate.

RC2 review-start recovery then closes the reproduced late-readiness and stale
callback seams without adding a production script or replay authority.  The
587-line measured delta is confined to the existing runtime launch, store,
review-gate, worker, review-flow, and resolution-bundle owners.  It proves one
already-started reviewer from exact durable process/provider/callback identity,
keeps ordinary executors on their original input-before-ready boundary, and
archives only a callback already accepted by one exact prior terminal attempt.
The line ceiling is pinned to the resulting 94,532-line candidate with no
blanket headroom.

The 2.6.7 RC3 acceptance corridor then repairs the live review corridor
(changed-HEAD ordering, the false-attention stderr latch, the swallowed-Enter
acknowledgment, and the batched exact-iteration/self-healing/pre-ready
closure), the wikilink-splitting reap log renderer, and bounded same-session
review-resolution schema correction.  It also adds the registered one-shot
reap-log-repair planner as the single new production script.  The measured
growth is one file and 1,359 lines; the ceilings move to the exact 273-file,
95,891-line candidate with no blanket headroom.

The 2.6.7 RC4 terminal dashboard candidate adds no production Python file. Its
531 measured lines are confined to the existing dashboard policy, durable
receipt ingress, projection, view, standalone adapter, and read-only diagnostic
adapter. They implement bound timing/review display values, the truecolor
terminal hierarchy, and one sampled display-only frame clock. The line ceiling
moves by exactly those 531 lines to the 96,422-line candidate with no blanket
headroom; the file ceiling remains unchanged.

The corrective RC4 dashboard rework also adds no production Python file. Its
450 measured lines replace the ordinary root diagnostic dump with the dedicated
human-readable composition, bind review metrics and task names at the durable
receipt boundary, reject ancestor symlink evidence, and preserve the existing
one-clock CLI path. The line ceiling therefore moves exactly to 96,872 lines;
the 273-file ceiling remains unchanged and no speculative headroom is added.

The final RC4 review correction adds no production Python file. Its measured
33-line delta keeps failed/cancelled work on the stopped frontier, threads one
sampled terminal width through the live CLI, and rejects original store,
evidence, and session-CWD paths containing any symlink component before
resolution. The line ceiling moves exactly to 96,905; the 273-file ceiling
remains unchanged and no speculative headroom is added.

The final Sol findings correction adds no production Python file. Its measured
52-line delta accepts the verification producer's canonical numeric epochs,
rejects terminal controls in bound task names, and truncates long current-step
names before their state and timing suffix. The line ceiling moves exactly to
96,957; the 273-file ceiling remains unchanged and no speculative headroom is
added.

The architectural repair adds no production Python file. Its measured 131-line
delta fails closed on raw absolute paths whose ``..`` component would erase a
traversed symlink, reads bound task metadata once so its mapping and SHA-256
describe the same revision, and carries each root row's semantic emphasis and
viewport priority as projected data instead of re-deriving them from rendered
prefixes. The line ceiling moves exactly to 97,088; the 273-file ceiling
remains unchanged and no speculative headroom is added.

The 2.6.7 RC5 structural-pivot bridge starts from an inherited RC5 target of
280 files / 102,845 lines whose still-RC4-labelled ceilings were never
rebaselined. This approved slice adds exactly one production module,
``harness/workflows/structural_pivot.py``. It owns immutable packet
publication, deterministic operation identity, the registered read-only
review-input session, callback-to-receipt projection, restart reconciliation,
and cleanup. Existing ledger, route, runtime, callback, and dashboard owners
remain in place. The exact post-review-resolution tree is 281 files / 103,731
lines after the narrow pending-pivot receipt seam was made directly testable;
both ceilings are pinned there with no blanket headroom.

The exact RC6.4 product base inherited by RC6.5 contains 286 files / 106,100
lines after the bounded RC6.1--RC6.4 review-continuation owners. RC6.5 adds
exactly one production module, ``harness/cmux_wake_source.py``, for its strict
per-worker event parser/subprocess boundary. The reason-aware wait, bounded
wake diagnostics, and validated dashboard timing seam remain in existing
owners. The review-resolved candidate is 287 files / 107,183 lines after its
bounded partial-frame read repair. A later holistic review found that a
task-summary parent cannot receive child-session progress events after its own
provider exits; the narrow one-second cross-session reconcile deadline adds 35
lines in the existing worker owners. The final candidate is therefore 287
files / 107,218 lines at that boundary. The final timing/oracle review repair
adds 21 production lines: verification receipts supply the start that
non-interactive verify children cannot publish through liveness, and the
worker loop rejects a missing wake source. The final candidate is 287 files /
107,239 lines, with both ceilings pinned exactly and no speculative headroom.
The RC6.5 final-review closure adds 54 net production lines for strict optional
event-envelope validation and the display-only active structural-pivot route.
The closure candidate is therefore 287 files / 107,293 lines, again pinned
exactly with no speculative headroom.

The RC6.9 terminal-cancellation slice adds exactly one production module,
``harness/runtime_session_cancel.py``. It owns the fixed probe budget, retryable
cleanup actions, and honest cancellation result classification that would push
the public CLI over its file-quality ceiling if kept inline. Exact surface-close
proof and terminal-state selection stay in the existing cleanup owner. The
candidate is 288 files / 107,656 lines, pinned exactly with no speculative
headroom.

The RC6.10 reviewer-duration slice adds exactly one production module,
``harness/review_timing.py``. It owns immutable callback-observed interval
publication while the existing dashboard receipt and history owners validate
and project that evidence. The candidate is 289 files / 108,021 lines, pinned
exactly with no speculative headroom.

The RC6.11 observer-safe cleanup release adds no production module: the file
count stays 289. Its net 30 lines over the RC6.10 candidate come from the exact
pre-input reviewer retirement owner plus root-bound terminal result publication
and exact-surface cleanup in the existing owners. The candidate is 289 files /
108,051 lines, pinned exactly with no speculative headroom. That growth landed
before this ceiling was raised, so the justification is late rather than
backdated, and the RC6.10 record above remains the RC6.10 measurement.

The RC6.11 candidate denominator stays 289 files / 108,021 plus its own
follow-up growth to 108,051 lines. Everything above that is a separate live-tree
denominator for one mechanism repair of the null-change retry-completion seam in
``harness/runtime_worker_fix.py`` and its shared pipeline-decision publisher in
``harness/runtime_worker_control.py``. It adds no production module and no
Outcome Contract evidence, and its chronology is stated as the commit history
shows it rather than as the rule prefers: ``70297051`` added 86 lines and raised
the ceiling to 108,137 in the same commit; ``b0202992`` then changed those two
owners by a net six lines without touching the ceiling, and ``527e2667`` raised
it to 108,143 one commit late; this commit adds the distinct per-iteration
decision identity and raises the ceiling to 289 files / 108,157 lines with its
own growth. Each figure is pinned exactly with no speculative headroom.

The 2.7.1 verification-stabilization base then inherited one production module,
``harness/review_cleanup_recovery.py`` (added at ``e7cb0cbc`` without raising
this ceiling — the justification here is late rather than backdated), plus the
2.7.1 canonical retry-decision and exact-generation repairs inside existing
owners, measuring 290 files / 108,495 lines at the preserved candidate
``e62bd7f1``. The 2.7.2 root-generation cleanup authority repair adds no
production module: its measured 30 lines restore the immutable root-generation
binding and the separate root/callback authority selector inside the existing
``harness/runtime_session_cleanup.py`` owner. Both ceilings are pinned at the
exact 290-file / 108,525-line candidate with no speculative headroom.

The accepted 2.7.2 Sol review finding then required binding a delegated review
callback's result authority to its exact callback-target generation, while a
callback already accepted by the parent record keeps its own durable
earlier-generation contract. The correction adds 11 measured lines in the same
cleanup owner and no production module; the ceilings move to the exact
290-file / 108,536-line reviewed candidate with no speculative headroom.

The second accepted 2.7.2 Sol review round then required two closures in the
same cleanup owner: a root stream already latched in typed attention (beyond
the tolerated result-missing state) can never receive a durable close receipt,
and every closure authority path component — state root, provider-events,
generation-1, delivery, events — is validated without following symlinks so
the ledger can never write outside the owned state root. The corrections add
13 measured lines and no production module; the ceilings move to the exact
290-file / 108,549-line reviewed candidate with no speculative headroom.

The third accepted 2.7.2 Sol review round then closed the ancestor variant of
the same escape: ``Path.is_symlink()`` checks only the final entry, so the
no-follow guard now validates every component from the trusted store root
through ``owners/<owner>/runtime/<operation>/provider-events/generation-1``
and its ``delivery``/``events`` leaves. The correction adds 9 measured lines
in the same cleanup owner and no production module; the ceilings move to the
exact 290-file / 108,558-line reviewed candidate with no speculative headroom.

The 2.7.3 invalidated-verification handoff then closed the recovery gap the
preserved 2.7.2 dispatch proved live: a settled succeeded own-identity
verification effect without a persisted receipt could never hand off to a
fresh attempt at the current clean HEAD, leaving the root callback-invalid
forever. The repair is the code-owned invalidated-attempt classification and
exact-current-HEAD successor adoption inside the existing verification owner
(``harness/runtime_worker_verification.py``, 72 lines) plus its two seam
invocations (``harness/runtime_worker_summary.py``, 4 lines;
``harness/runtime_worker_review_bridge.py``, 2 lines). No production module
is added; the file ceiling is unchanged and the line ceiling moves by the
measured 78-line cost to the exact 290-file / 108,636-line candidate with no
speculative headroom.

The first 2.7.3 Sol review round then hardened the same handoff: the
receiptless invalidation classifier became identity-exact and symlink-safe
(derived spec/lane/run, released resources, no dangling or unsafe receipt
path), the handoff and the replacement's receipt issuance became gated on an
exact clean-tree observation so tracked, untracked, or during-probe dirt can
never be attested as the clean HEAD, and the immutable invalidation record
binds the predecessor and successor attempt/effect digests.  The correction
adds 45 measured lines in the same verification owner and no production
module; the ceilings move to the exact 290-file / 108,681-line candidate with
no speculative headroom.

The 2.7.4 exact verification closure then closed the two authority gaps the
terminal 2.7.3 Sol review proved as immutable findings: a missing attempt-0
predecessor record with surviving successor or invalidation evidence was
classified as a fresh run (F273.MISSING_PREDECESSOR_FAIL_OPEN), and a clean
commit racing the final HEAD observation could still link, consume, and
review-release stale verification authority
(F273.EXACT_HEAD_ACCEPTANCE_RACE). The repair is one read-only orphan
lineage census plus one cohesive current-candidate predicate re-checked
immediately before controller linking, summary consumption, and review
drive, all inside the existing verification owner
(``harness/runtime_worker_verification.py``, 137 lines) plus its two seam
consumers (``harness/runtime_worker_summary.py``, 14 lines;
``harness/runtime_worker_review_bridge.py``, 52 lines). No production module
is added; the file ceiling is unchanged and the line ceiling moves by the
measured 203-line cost to the exact 290-file / 108,884-line candidate with
no speculative headroom.

The 2.7.4 Sol implementation review then reported two material findings,
both applied in one bounded findings patch: the current-candidate predicate
now brackets its tree observation with two exact HEAD observations so a
clean commit between any of its reads invalidates the whole observation
(F274.CANDIDATE_PREDICATE_TOCTOU), and the review-resolution notification
became identity-exact (sent, own-operation, packet-bound, reviewed-HEAD
bound) and strictly wait-only — it suppresses one attention latch during an
active resolution but never authorizes linking, consuming, or
review-releasing stale or dirty authority (F274.RESOLUTION_DRIFT_BYPASS).
The patch costs 31 measured lines across the same three owners and no
production module; the ceilings move to the exact 290-file / 108,915-line
candidate with no speculative headroom.

The 2.7.5 durable exact consumer admission closes the frozen
F274.POST_CHECK_LAUNCH_RACE class: the durable controller link is admitted
by an exact receipt/HEAD re-observation at its own write boundary (15 lines
in the verification owner), the review drive publishes the exact durable
receipt/HEAD pair as the launch admission instead of a carried boolean (65
lines in the review bridge), and the exact-HEAD flow verifies that admission
against the actual review context before reservation or provider effect (69
lines in the review flow).  No production module is added; the ceilings move
by the measured 149-line closure cost to the exact 290-file / 109,064-line
candidate with no speculative headroom.

Its Sol implementation review findings were applied in one bounded patch:
the flow now consumes the durable receipt named by the admission through the
real VerificationAuthority ingress and requires the admission for
verify-owning dispatch contracts (F275.RECEIPT_ADMISSION_NOT_CONSUMED), and
The 2.7.7 provider-generation closure binds ready ownership and cleanup to the
exact provider generation admitted at start. No production module is added;
the ceiling moves by the measured 59-line production cost to the exact
290-file / 109,339-line candidate with no speculative headroom.

The 2.7.8 bounded stability patch restores argv-delivered one-shot research
event authority and adds an identity-exact stale custom-escalation proof at the
existing ingress. The behavior-preserving proof split keeps every new function
below the hard branch limit. Its release-dogfood repair also adds the exact three
verification-control exclusions to the existing dispatch-owned local Git
contract, so same-HEAD retries do not classify their own transport as product
drift. No production module is added; the ceiling moves by the exact measured
305-line cost to the 290-file / 109,648-line candidate with no speculative
headroom.

The 2.8.1 lifecycle continuation repair adds the one cohesive read-only
``verification_invalidation.py`` classifier and hardens existing verification,
summary-refresh, escalation, diagnostics, dashboard, and review-admission
owners. The integrated correction moves the live scripts ratchet by exactly one
file and the measured 738 lines to the 294-file / 111,456-line candidate with
zero speculative headroom. The additional 26-line drift predates the isolated
concurrency repair and is admitted by an explicit coordinator decision.

The coordinator-authorized full-profile review continuation adds the single
``task_review_authorized_continuation.py`` owner and its registered
``task-review-runner.py authorized-continuation`` entry point. The 676 measured
production lines validate the exact resolution, amended Outcome Contract,
clean HEAD, frozen full-profile digest, immutable receipt, and fresh review
admission without rewriting task metadata or predecessor records. The live
ceiling is therefore pinned to exactly 295 files / 112,132 lines with no
speculative headroom.

The authorized-continuation failed-receipt handoff repair grows only that same
owner by the exact measured 114 lines: one durable failed receipt now derives
and idempotently publishes the standard identity-bound
``.task-verification.json`` attention packet, and repeated consumption of the
same failed identity is served from the durable receipt without executing any
profile command. No file is added, so the live ceiling moves to exactly
295 files / 112,246 lines with no speculative headroom.

Its first Deep review round is applied inside that same owner for a net measured
18 lines: publication stopped hardening the caller-owned checkout root, the size
guard measures the exact bytes the publication emits, an attention packet this
identity did not derive is refused instead of replaced, and the
terminal-``failed`` and never-clear decisions plus the published packet pointer
are stated where the refusal is raised. That round routed the bytes through the
registered callback writer; the third round supersedes that writer choice below.
The ceiling moved to exactly 295 files / 112,264 lines with no speculative
headroom.

Its second review round adds the exact measured 37 lines to that same owner: the
attention packet became create-exclusive so the ownership decision and the write
are one step rather than a check-then-write, and the recorded cohesion decision
plus the writer-ownership note make the deferred extraction and the remaining
checkout-root binding explicit. The ceiling moved to exactly
295 files / 112,301 lines with no speculative headroom.

Its third review round adds the exact measured 44 lines to that same owner and
keeps both publication properties at once: the packet is staged 0600 with flush
and fsync and then published with ``os.link``, so the ownership decision and the
write remain a single step while the polled path only ever appears fully formed
and an interrupt or crash can leave nothing but an ignorable staged file. The
already-published packet is read bounded, non-following and regular-file-only, so
a symlink or FIFO at that path is refused instead of blocking publication. The
live ceiling is therefore pinned to exactly 295 files / 112,345 lines with no
speculative headroom.

The release-review verification fix adds exactly 37 lines to the existing
``runtime_worker_verification.py`` owner. It recognizes only an identity-exact,
atomically published changed-HEAD response whose candidate is the current clean
HEAD, then defers it from a stale same-HEAD binding to the next ordinary
reconciliation pass. No production file is added; the live ceiling moves to
exactly 295 files / 112,382 lines with no speculative headroom.

The 2.8.2 semantic cmux liveness repair adds the single cohesive
``retained_notification.py`` transport owner, strict provider-status decoding,
and bounded liveness/worker integration. The Sol review hardening adds the
identity-bound write-ahead stages plus thread/process linearization. The exact
 measured production cost is one file and 444 lines, including the live
 coalesced-separator recovery fix. The two current-review callback repairs add
 exactly 135 lines to existing review owners: checkpoint state is refreshed
 after rehydration, and a frozen old-HEAD callback is consumed before successor
 reservation, and its accepted outbox is archived before launch with direct
 same-cycle zero-effect recovery. The live ceiling is pinned to exactly 296
 files / 112,961 lines with no speculative headroom.

The 2.8.3 dogfood transition repair keeps durable callbacks ahead of redundant
custom notification recovery and archives a terminal same-HEAD review callback
before an amended successor launch. Those ordering changes are line-neutral.
The coordinator self-heal relay adds the exact measured 37 lines to the existing
runtime worker control owner: only the two repo-owned transition failure statuses
raise the registered typed mechanism escalation, while model artifact failures
remain ordinary attention. The live ceiling is therefore pinned to exactly 296
files / 113,030 lines with no speculative headroom.

Explicit stale cancellation adds 169 measured lines to existing Harness owners.
It absorbs only expired, classified pending effects after exact resource checks,
atomically terminalizes the operation, and never replays a provider, callback,
or verification effect. Archived review-marker recognition adds four measured
lines to the existing upgrade preflight. The live ceiling is therefore pinned
to exactly 296 files / 113,203 lines with no speculative headroom.

The 2.8.5 Codex trust-transition repair adds exactly twelve net lines to the
existing runtime continuation classifier. A footerless transient numbered
choice remains unknown, and the real editor must stay stable for a bounded
window before first delivery. No production file is added; the live ceiling is
pinned to exactly 296 files / 113,215 lines with no speculative headroom.

The generic review-target lifecycle adds six cohesive production owners:
``current_review_finalization.py``, ``current_review_lease.py``,
``current_review_scope.py``, ``light_review_contract.py``,
``review_coordinator.py``, and ``review_target.py``. They separate exact-range
scope, clean-target leases, finalization lineage, native advisory validation,
coordinator authority, and Git target observation instead of concentrating
those responsibilities in the existing task runner. The accepted review fixes
also bind structural-pivot submit authority to the coordinator, isolate its
scratch, reject escaping changed symlinks, and normalize malformed Light Review
enum types. The measured candidate is exactly 302 files / 115,078 lines; both
ceilings move to those values with no speculative headroom.

The explicit exhausted-current-lineage boundary and its branch-complexity
extraction add exactly 78 lines to the existing current-review coordinator and
CLI facade. They require a changed committed HEAD, the same review policy,
quiescent old operations, and a validated ``finalization-budget-exhausted``
ledger before replacing only the active pointer; the old gate and ledger remain
immutable. No production owner is added, so the measured candidate is exactly
302 files / 115,156 lines with no speculative headroom.

The first fresh-lineage review found two approval-boundary defects. The single
new ``current_review_admission.py`` owner keeps target locking, explicit plan
amendment, and fresh-owner publication outside the already large policy owner.
Together with removing the synthetic generic Outcome compiler, the correction
adds exactly one production file and 113 net lines. Concurrent fresh-lineage
losers resume the winner. The measured candidate is therefore exactly 303
files / 115,269 lines with no speculative headroom.

Live dogfood then exposed the callback edge after a provider capability
preflight fails without launching a review lane. The admission owner now
reuses the predecessor's hash-verified concrete plan only for the same policy,
same HEAD, and a proven zero-effect/quiescent replacement; ordinary fresh
reviews still require an explicit plan. This bounded recovery adds 81
production lines. The measured candidate is therefore exactly 303 files /
115,350 lines with no speculative headroom.

Formal current-review stabilization replaces the name-based generic-evidence
denylist with positive typed ``evidence_kind: behavior`` plus ``subject``
authority and moves every fallible preflight ahead of UUID scratch
materialization, removing unpublished scratch on later publication failure.
The existing immutable receipt owner also gains a focused
``implementation-full`` profile that binds the complete test suite, diff
validation, and final clean status to one exact HEAD without unrelated release
checks. The three existing owners grow by a measured net 62 production lines
and no new production file. The exact candidate is therefore 303 files /
115,412 lines, with no speculative headroom.

The next formal review binds mutable current-plan bytes once across the full
plan digest, Outcome Contract, and reviewer packet before provider effects. It
also confines every non-empty advisory finding path to the requested Light
Review path scope using component-aware ancestry. The three existing owners
grow by a measured net 83 production lines and no new production file. The
exact candidate is therefore 303 files / 115,495 lines, with no speculative
headroom.

The following Light Review correction retains every bounded snapshot-origin
base coverage gap as the deterministic prefix of the child result and forces
an incomplete advisory status whenever one exists. It adds 17 measured lines
to the existing validator owner and no production file.

The final current-review correction captures plan bytes before owner
publication and converges late fresh-lineage callers on the already-published
winner. Fresh-lineage policy moves out of the oversized lifecycle coordinator
into one cohesive owner; the measured candidate adds one file and 42 net lines.
The exact candidate is therefore 304 files / 115,755 lines, with no speculative
headroom.

The exhausted-lineage follow-up makes implicit implementation callbacks read
the already-confined frozen plan snapshot instead of reopening a mutable source
plan. It reuses the context authority validator, adds no file, and moves the
exact measured candidate by two lines to 304 files / 115,757 lines.

The admission durability follow-up moves UUID-root materialization inside its
cleanup transaction and makes active-pointer replacement a recoverable commit
point. Exact predecessor bytes are captured before scratch exists; a
post-replace failure restores or removes that pointer durably before scratch
cleanup, while an unprovable rollback retains the named scratch. The bounded
repair adds 103 measured lines to the existing admission owner and no new
production file. The exact candidate is therefore 304 files / 115,860 lines,
with no speculative headroom.

The exact-target follow-up makes shared Git discovery reject missing paths and
broken target symlinks before it can select an existing parent repository.
Light and current Lifecycle public boundaries cover the zero-effect rejection.
The existing Git adapter grows by six measured lines and no new production
file. The exact candidate is therefore 304 files / 115,866 lines, with no
speculative headroom.

The current Full-policy follow-up rejects cross-model, runtime, model, and
effort overrides before admission while preserving its four configured XHigh
lanes for external targets. The existing current-review policy owner grows by
four measured lines and no new production file. The exact candidate is
therefore 304 files / 115,870 lines, with no speculative headroom.

2.9.0 integrates the authorized runtime fixes and local Codex auth utility.
The new codex-auth-backup.py costs 152 lines. Existing owners add exactly
38 net lines: blocked review lease retry (+3), window-bound cmux close (+3),
Codex folder trust (+16), native activity recognition (+12), removal of the
redundant daily auth-probe requirement (-1), and no-summary approval replay
(+5). Terminal blocked callback replay is line-neutral. The existing focused
runtime tests and tests/test_codex_auth_backup.py cover these changes. The
live contour is exactly 305 files / 116,060 lines, with no extra headroom.

U-R10 preserves that file surface and adds exactly 13 lines in the existing
Codex schema compiler: a fixed developer-level operation-scope instruction
and its config binding. The supported web-search pin is line-neutral.
Compiler conformance, native no-model config/prompt inspection and isolated
mutations cover the binding; model compliance remains a separate gate.
The integrated base measures 116,059 lines (one below its old ceiling); the
live contour becomes exactly 305 files / 116,072 lines, with no headroom.

2.9.0 release preparation integrates the existing window/workspace-bound
cmux terminal I/O repair. The current adapter adds exactly 16 lines and no
production file: read, send and send-key resolve their containing workspace
and window from the all-window tree instead of relying on focus. The
offscreen regression is RED on the old adapter and GREEN on this candidate;
three isolated argument-routing mutations exercise that same consumer.
The exact candidate is 305 files / 116,088 lines, with no free headroom.

The user-authorized Codex live acceptance repair separates the new bounded
continuation attempt from its accepted initial input receipt. The acknowledged prior input binds a new delivery generation while
the callback/result registration retains its original generation. Retries
retain the delivery generation and cannot replay a send. Registered lifecycle probes also acquire
exclusive supported interactive task context so hooks retain task telemetry
without running the vault coordinator Stop pipeline in a release checkout.
Foreign/changed context is preserved, and abnormal runs retain scope while
owned resources remain. Five existing production owners grow by exactly 201
lines. Input-only continuations use a separate receipt namespace, so provider
exit checks only the actual callback/result generation. Broker-accepted
parent evidence is sealed in that original generation before another input
can request exit. Production worker exit followed by ordinary exact cleanup
is covered, and a genuinely missing required result still requires attention; behavioral continuation/replay, hook-context and cleanup regressions
cover the repair. Lifecycle probes explicitly use supported workspace placement,
avoiding an unreadable prompt when the origin pane is crowded. The unchanged idle editor after paste waits within the existing observation budget;
changed/interactive editors and ownership loss remain fail-closed without resend.
The complete current composer must match all prompt lines, including distinguishing
path/hash text; a shared prefix, historical anchor or generic pasted-content
placeholder cannot authorize Enter. Native line wrapping below the prefix length preserves that authority. Blank and
separator-looking rows remain content until EOF or a supported terminal footer.
Post-submit observations and a fresh pre-retry read recheck the complete composer;
changed path/hash and unknown boundaries cannot authorize a second Enter.
This follow-up adds 31 measured lines only in the existing continuation owner;
no per-file/function ceiling, timeout, resend or submit budget is raised.
The whitespace review follow-up adds exactly 16 measured lines only in the same
continuation owner: known native gutters are removed without stripping content
whitespace; unknown gutters and changed path/hash spaces reject initial/retry Enter.
The exact contour is 305 files / 116,289 lines with no extra
headroom. The standard four-cell contract and authentication policy are unchanged.

The approved Codex-only logical-buffer repair adds one cohesive owner for the
private editor handoff and digest receipts. Existing input/session owners bind
that source to initial input, continuation and retry, replacing Codex's
expected-driven reconstruction. Claude's prior matching remains unchanged and
unverified by explicit authorization. The post-submit observation phase is
extracted without raising function or file limits. Together with upstream
model/prompt fixes, the exact tree is 306 files / 116,593 lines, with no
speculative headroom, timeout growth, second paste or extra submit budget.

The advisory nonce-race correction retains unresolved handoff reservations. A
late helper cannot acquire the identity of another observation. Four measured
production lines preserve this fail-closed boundary; delayed-helper RED/GREEN
regression exercises the ordering without another provider effect.


The user-authorized quick continuation repair adds thirteen production lines to
wait through native Codex activity before the first editor handoff. It reuses
existing observation count/interval, preserves ownership and artifact checks,
and does not resend input. A separate-window control establishes callback-before-
idle failure and successful delivery after idle; the behavioral matrix covers
bounded busy, ownership loss and artifact arrival. The readiness correction had
one line of headroom; this exact tree is 306 files / 116,605 lines, without spare
capacity or a full acceptance rerun.


Post-2.9.1 acceptance reproduced missing Codex composer wiring at the actual
retained-worker notification seam and native cmux refusal to close a workspace's
last surface. The existing owners now bind the configured composer, enforce the
complete buffer on legacy recovery, honor the durable accepted receipt on replay,
and close only a verified single-surface owned workspace after processes die.
Native prototypes precede promotion; behavioral regressions cover foreign tabs,
moved/ambiguous geometry, asynchronous disappearance and exactly-once effects.
This measured candidate remains 306 files / 116,679 lines with no headroom.


The subsequent Astra finding reproduces ownership loss during a blocking Codex
baseline handoff. Exact authority and artifact checks now precede reservation
and paste. Review finalization also observes the exact callback's provider-result
receipt before exit, while invalid event ordering is rejected before occupying a
write-ahead journal slot. Native failure and unpublished orphan result are kept;
no approval or provider result is manufactured. Dedicated behavioral regressions
cover loss during handoff/reservation, delayed/missing result, and rejected late
result journal integrity. The exact contour is 306 files / 116,738 lines,
with no headroom and no new modules or writable authority.

The same authority guard now follows initial/retry submit reservations before
Enter, preserving the number of already accepted submits. A narrow effect helper
keeps the existing function branch ceiling. ComposerPort regressions cover lost
ownership and newly accepted artifacts at both boundaries. The measured contour
is 306 files / 116,756 lines with zero headroom.

The ``drilldown`` skill adds one production module, ``scripts/drilldown.py``
(571 lines): a stdlib-only spec validator, a read-only Prometheus-compatible
``query_range`` fetcher, and a self-contained HTML renderer with its inline
template. It touches no existing script and owns no vault write path; its
contracts live in ``tests/test_drilldown.py``. The file ceiling moves by exactly
one and the line ceiling by exactly its 571 lines, to 307 files / 117,327 lines
with zero headroom.

Completed-task worktree cleanup adds one cohesive owner for conservative Git
removal and durable replay receipts, called after provider shutdown by reap.
Real Git lifecycle regressions cover retention, removal and crash recovery.
The measured contour is 308 files / 117,528 lines with zero headroom.


Version 2.9.7 initially added 16 measured lines in queue-session-exit.py for
Orca structured-chat routing, exact-session validation and clean-flush gating.
The contour remains 308 files; the new ceiling is exactly 117,544 lines with
zero headroom. GUI tab closure is skill-owned and requires separate live proof.

The live-tested Orca tab-close bridge measures exactly 308 Python files /
117,559 lines, with zero headroom. Node RPC bridges are verified by their
hermetic transport suites and live isolated-session evidence.

Version 2.10.0 runs research in the current session. URL ingest needs the
writer's exact source-page owner lookup, so one production script,
``scripts/find-source-page.py``, reuses ``source_page_identity`` with the
writer's file filters; ``tests/test_find_source_page.py`` covers it. The RC4
eval runner drops its frozen governing-source digests and catalogue copy.
The measured contour is exactly 309 files / 117,589 lines with zero headroom.
"""

from __future__ import annotations

from pathlib import Path


#: Maximum tracked Python files under ``scripts/`` for the generic review
#: target candidate. The six new owners and their boundaries are justified in
#: the module history above.
SCRIPT_FILE_CEILING = 309

#: Maximum total lines across those files. This is the measured exact candidate
#: after the 2.9.0 runtime/auth integration, U-R10 binding and cmux I/O, and the
#: drilldown renderer, with zero headroom.
SCRIPT_LINE_CEILING = 117_589


def measure(scripts_dir: Path) -> tuple[int, int]:
    """Count the Python files and lines that actually exist in ``scripts_dir``."""

    paths = sorted(Path(scripts_dir).rglob("*.py"))
    lines = sum(
        len(path.read_text(encoding="utf-8").splitlines()) for path in paths
    )
    return len(paths), lines


def assert_within_ceilings(scripts_dir: Path) -> tuple[int, int]:
    """Fail when the live tree exceeds either explicitly justified ceiling."""

    files, lines = measure(scripts_dir)
    if files > SCRIPT_FILE_CEILING:
        raise AssertionError(
            f"scripts/ holds {files} Python files, above the 2.8.5 ceiling "
            f"{SCRIPT_FILE_CEILING}; justify and raise the ceiling in the same "
            "commit as the growth"
        )
    if lines > SCRIPT_LINE_CEILING:
        raise AssertionError(
            f"scripts/ holds {lines} lines, above the 2.8.5 ceiling "
            f"{SCRIPT_LINE_CEILING}; justify and raise the ceiling in the same "
            "commit as the growth"
        )
    return files, lines


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    counted, counted_lines = assert_within_ceilings(root / "scripts")
    print(
        f"OK   live scripts ratchet: {counted}/{SCRIPT_FILE_CEILING} files, "
        f"{counted_lines}/{SCRIPT_LINE_CEILING} lines"
    )
