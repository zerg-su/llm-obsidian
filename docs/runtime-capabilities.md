# Runtime capability matrix

The vault core is script-first, but host hook surfaces are not identical. This
matrix documents implemented behavior; absence in a cell is intentional and
must not be inferred from another runtime.

| Capability | Claude Code | Codex CLI | Other agents / shell |
|---|---|---|---|
| Repo skills | Claude plugin marketplace; `/skill` UI | Generated repo-local Codex plugin; `$llm-obsidian:skill` | Read and follow `skills/<name>/SKILL.md` manually |
| Daily synthesis | Subscription preflight + read-only current-model agent at medium effort | Read-only current-model project agent at medium effort | Same evidence contract when exact routing is available |
| Agenda carry-over | Shared deterministic scan/collect/report scripts; optional Tasks UI | Same scripts and optional Tasks UI | Same scripts; plugin is not required for correctness |
| Daily latency | Content-free collection/synthesis/run timings with p50/p95 | Same shared numeric events | Same shared numeric events |
| Transactional writer, retrieval, fold | Shared Python/shell scripts | Same scripts | Same scripts |
| Local document normalization | Shared stdlib fast path + isolated pinned Docling | Same scripts/runtime | Same scripts/runtime |
| MCP HTTP gateway | Shared local client pointers | Generated TOML/profile pointers | Any HTTP-capable MCP client |
| Turn-end Stop pipeline | Claude `Stop` hook | Codex plugin `Stop` hook opts into the same `stop.sh`; output goes to `.vault-meta/stop-hook-last.log` | Run `.claude/hooks/stop.sh` manually |
| `SessionStart` hot cache + nudges | Shared runtime adapter; coordinator progress refresh | Shared runtime adapter; startup/resume/clear/compact and coordinator progress refresh | Manual |
| `UserPromptSubmit` skill router | Shared runtime adapter, soft hints | Shared runtime adapter, soft hints | Manual |
| Allowlisted shell command capture | Shared runtime adapter, sanitized | `Bash`, `exec_command`, `shell`, and strict literal `unified_exec` normalization | Typed `command_evidence.py ingest-user` |
| `PostToolUse[ExitPlanMode]` plan capture | Automatic | Not provided by this plugin | Use `/save-plan` equivalent explicitly |
| Compaction recovery | PostCompact adapter + host context behavior | Valid PostCompact hint; `SessionStart(source=compact)` reloads hot cache | Manual |
| Harness operations | Shared owner-scoped ledger; `status`, `inspect`, `resume`, `reconcile`, `cancel`, `close`, `doctor` | Same | Read-only inspection works; visible provider lifecycle requires a supported host |
| Harness terminal observer | Any registered facade opens/reuses one external root-scoped terminal observer; temporary markers rebind without another split | Same root-scoped observer, rebind, and split ownership | Owner-wide diagnostic only; no provider lifecycle |
| cmux workspace progress | Exact live controller programs in the coordinator origin workspace; idle clears | Same content-free label and cleanup semantics | Not projected |
| Operation telemetry | Shared scripts emit `pipeline-events.jsonl`; task/review lifecycle adds numeric latency and outcome counters | Same | Same for explicit scripts |
| Durable review history | Unified simple/deep operation archives exact HEAD/profile evidence at reap | Same | Explicit exact-operation archive from the coordinator vault |
| Persistent task lanes | Exact owner/task/model/domain cmux resume with anchored right splits | Same harness and typed checkpoint contract | Script-only state; visible cmux resume requires supported host |
| Router/operation telemetry | Runtime-tagged, content-free hook/script events | Runtime-tagged, content-free hook/script events | Limited to explicit scripts |

## Harness-owned Codex logical input

Registered interactive Codex sessions use a child-local `VISUAL` helper and
allowlisted Ctrl+G to observe the complete UTF-8 editor buffer. A serialized,
owner-only, process-group/surface-bound nonce receipt carries only SHA-256 and
byte count. Source symlinks, incomplete reads, stale receipts and unknown UI
states grant no submit authority. The helper exits with code 75 to retain the
draft instead of applying Codex's successful-editor whitespace normalization.
Owned Codex children also set `CODEX_TUI_DISABLE_KEYBOARD_ENHANCEMENT=1`.
In cmux 0.64.25, synthetic letter keys have no Unicode codepoint; enhanced
keyboard mode drops Ctrl+G, while legacy mode delivers it correctly. Codex
0.160.0 supports this environment fallback. The helper's unsuccessful exit
can display an editor error while preserving the complete draft; it is not a
model submission. No global editor, keyboard or authentication/model routing
settings are changed. Research
profiles do not receive this adapter. Initial Codex readiness requires a stable
configured composer with a numeric context footer; a provisional startup field
cannot trigger the editor handoff. A hidden or unrecognized context footer fails
closed within the existing readiness deadline. This footer grants no submit
authority: submission still requires the complete logical buffer.
Installed-binary behavior requires native
acceptance; unit tests alone do not establish that behavior.

Continuation also waits through Codex activity before its first buffer
observation, using the existing observation count/interval. A callback can arrive
before native idle. Busy exhaustion (`composer-busy`) or ownership loss sends no
input; no additional paste or Enter is authorized. Claude's existing screen-based
checks are retained. They do not prove exact
logical newlines across native wrapping, and Claude acceptance remains separate.

## Optional cmux `events.v1` wake contract

Each interactive Harness runtime worker may own one optional `cmux events`
subscription. This is a lossy wake optimization for the existing durable
transport reconciler, not another provider event stream or lifecycle owner. A
missing command, launch error, malformed or oversized line, EOF, reconnect, or
cursor gap can only degrade to polling or request an immediate durable reread.
It cannot authorize a transition, callback, provider input, replay, recovery,
cleanup, completion, or attention state.

The adapter probes only `cmux events --help` for `--cursor-file`, `--name`,
`--reconnect`, and `--no-heartbeat`, then launches one fixed argv with a
worker-local non-symlink cursor and one repeated `--name` for each closed name:
completed `agent.hook.SessionStart`, `agent.hook.PostToolUse`,
`agent.hook.Stop`, and `agent.hook.SessionEnd`; `notification.created`;
`surface.created`/`surface.closed`; and
`workspace.created`/`workspace.closed`. Heartbeats and every other name are
excluded.

The consumed NDJSON envelope is cmux protocol `cmux-events`, version `1`.
Event frames carry `type=event`, `boot_id`, positive numeric `seq`, exact
`id=<boot_id>-<seq>`, `name`, `category`, `source`, `occurred_at`, nullable
workspace/surface/pane/window UUIDs, and one object `payload`; the line limit is
16 KiB. Subscription acknowledgement frames carry `type=ack`, the same
protocol/version, exact boot and subscription UUIDs, heartbeat interval,
replay count, the exact requested filters, and `resume` with `after_seq`,
`requested_after_seq`, `oldest_seq`, `latest_seq`, `next_seq`, `gap`, and a
bounded `gap_reason` only when `gap=true`. A first non-gap acknowledgement
establishes the source cursor without waking. A later acknowledgement requests
a `reconnect` reread; a gap acknowledgement requests a `cursor-gap` reread.

Routing is hierarchical and closed. An exact completed `SessionStart` whose
outer workspace and surface match the durable worker binding establishes the
external session ID. Later completed session hooks require that session and
reject any contradictory optional outer identity. Notification and surface
events require the exact bound workspace and surface. Workspace lifecycle
events require the exact bound workspace and fan out only because each already
bound worker has its own subscriber. Unknown, incomplete, duplicate, stale,
unbound, truncated, and contradictory frames are no-wake observations. Raw
payload, prompt, output, notification body, screen content, and hook data are
never persisted; only bounded wake source/name/sequence plus worker identity
may enter diagnostics.

The worker starts this optional subscription before provider launch. Its
reason-aware wait invokes the complete durable transport reconciler only for a
matching event, reconnect, cursor gap, a pending two-read stability
confirmation, or `fallback-poll` no later than 30 seconds after the preceding
full reconcile. Every existing two-read guard remains explicit. Prompt probes
remain due every 0.2 seconds, checkpoint probes every 0.5 seconds until
capture, and provider-exit, callback, liveness, and guardian-control deadlines
remain independent light duties. Optional-source failure never becomes
lifecycle attention; malformed/EOF sources reconcile once and retry with
backoff, while unavailable sources retain the same deadlines and fallback.

Each runtime root atomically replaces `wake-observation.json` after a full
reconcile and replaces `wake-progress.json` only when durable identities or
state progressed. Receipts contain only owner/operation/run/generation,
`cmux-event`, `reconnect`, `cursor-gap`, `stability-confirmation`, or
`fallback-poll`, optional closed event name and sequence, timestamps, outcome,
and bounded durable revision/state/callback identities. Diagnostics select
only those fields; provider output, prompt, screen, notification body, and raw
cmux payload remain absent.

`pipeline-events.jsonl` is local and gitignored. Its schema accepts only
runtime/session identifiers, actor/operation/status, relative vault paths, and
numeric counters. Prompt text, search queries, commands, snippets, page bodies,
and error text are not accepted. `pipeline-stats.py` reports these shared
operations and unattended lifecycle p50/p95 separately from Claude-only skill
telemetry. Skill invocations are observable in Claude sources only, so that
report bounds its zero-usage verdict by observed runtime coverage: it names a
skill a dead-weight candidate only when skill usage was actually observed and
nothing that could have invoked a skill unobserved was active — Codex, or
orchestration whose runtime was never recorded — and it holds back skills the
runtime-tagged router matched inside that activity. Absent
Claude evidence is never rendered as zero Codex usage. See
[pipeline observability](pipeline-observability.md) for metric
definitions, sample-size limits, and the dogfood acceptance window.

The cmux progress label is a read-only harness-step projection, not a project
task counter. It aggregates only nonterminal top-level dispatch, review, and
research controllers whose exact origin belongs to the target coordinator
workspace. A controller with a recorded exact surface that is known missing is
excluded in every state; a failed live-tree probe preserves the existing bar and
never changes operation state. Unscoped uncertainty from another owner's stale
nonterminal controller also preserves the existing bar. Diagnose that exact
owner with `harness-cli.py diagnose`, then use its exact `reconcile` or `cancel`
path; never hand-edit OperationStore records. Terminal controllers are
authoritative over stale descendants, and an empty selection issues
workspace-scoped `clear-progress`. Claude and Codex use the same content-free
label and the same `set-progress`/`clear-progress` transport.

The Harness dashboard is also read-only but has a different scope. Normal live
mode is a root-scoped terminal observer bound to exactly one durable root from
dispatch, plan/review, verify, fix, recovery, pivot, or reap; its cmux split is
external and user-owned. Before root creation, one request-keyed temporary
marker may be opened and atomically rebound onto the durable root without a
second split. Root lineage is explicit in new OperationSpec records; stale,
foreign, or ambiguous ancestry is excluded rather than inferred. The normal
composition is task-name-first:
title/store/update, root and executor summaries, compact steps with exactly
current work expanded, recent roots, issues, and a legend. `--all` and
`harness dashboard` remain an explicit owner-wide diagnostic, never the default
observer. Diagnostic-only fields such as classification/program counts,
revision/hash/control/loop data, lanes, and unbound-child bookkeeping stay out
of the root product view. The renderer uses foreground-only semantic truecolor
plus visible symbols and English redundancy.
`--no-color` unconditionally removes every escape byte while preserving the
same text. Projection, timing, and rendering have no lifecycle authority: they
cannot start, stop, acknowledge, transition, recover, verify, submit, reap, or
clean up an operation.

The same projection validates content-free fresh-repair receipts and shows only
their count/current stage. After reap, it binds scalar outcome disposition and
evidence/gap counts to the exact summary digest and validated result marker;
summary title/body and repaired artifact content are never rendered. Fresh
repair uses its own provider-enforced callback-only profile in isolated
scratch; task-summary and pipeline-step-result are the enabled families, and
terminal invalid output restores the template without relaunch. The one
contract-family registry remains `scripts/harness/contracts.py`. Active plan
authority remains the immutable dispatch snapshot plus an ordered explicit
amendment chain; the mutable source plan is only an optimistic reap-close
target.

Durable review pages are intentionally separate from telemetry. In unattended
final reap, the lifecycle contract hashes the coordinator-generated marker,
revalidates the archived page, and requires the archive wikilink in the task
result before it permits exact-surface close.

Local file ingestion is also runtime-neutral. `document-normalize.py` handles
text-like sources directly and invokes the isolated Docling runtime only for
binary documents. The converter accepts local paths only, explicitly disables
remote services and external plugins, runs with offline model flags, and uses
prefetched EasyOCR `ru,en` plus layout/table artifacts. Missing dependencies
return a typed coordinator escalation instead of an interactive background
prompt. See [document ingestion](document-ingestion.md).

Daily agenda operations are runtime-neutral too. `journal-write.py` creates
Tasks-compatible plan/reminder checkboxes with stable block IDs. `agenda.py`
previews all unfinished prior items read-only, then can close sources, create a
single target occurrence, and refresh the monthly live-query page in one
`vault-write.py` transaction. Obsidian Tasks 8.2.2 is a pinned UI layer; the
Python contract remains authoritative when the plugin is absent or customized.

Codex hook parity uses the documented lifecycle wire format and fixtures in
`tests/test_runtime_hooks.py`. Unified execution is accepted only when the
allowlisted payload contains literal JSON arguments to `tools.exec_command`;
arbitrary JavaScript is never evaluated. Command records retain task-origin
wiki provenance separately from the executing worker session, store no tool
output, and deduplicate hook replay. Native WebSearch is not intercepted, so
hooks remain observability/guardrails rather than a security boundary.
`ExitPlanMode` capture remains Claude-only because Codex exposes no equivalent
tool event.

> Not in use: `/research`, URL ingest and deep-query supplements now run in the
> current session; this transport waits for the move from cmux to Orca.

Protected web flows (`research`, URL ingest, and deep-query supplements)
use one owner-scoped root operation with separate fetch and synth child
operations. Fetch has web access without vault access; synthesis is networkless
and receives only the validated artifact, copied source files, and the explicit
minimal ContextPacket. The coordinator owns the only vault transaction. Each
root operation gets fresh private scratch and per-stage `CODEX_HOME` directories.
Research providers receive a fresh fixed environment: `HOME` and `CODEX_HOME`
point to that stage directory, temporary files stay below it, and only fixed
locale, shell, terminal, timezone, and system `PATH` values are present.
Coordinator credentials, proxy variables, plugin variables, and every `CMUX_*`
variable are excluded; authentication remains available only through the exact
stage-local auth link. The flows require an exact originating cmux surface and
fail closed outside it. On macOS both
profiles expose `/opt/homebrew` and Xcode Command Line Tools
as runtime roots so the selected Python and its dynamic libraries work inside
the sandbox; narrower filesystem rules keep those tool roots read-only. The
network proxy runs in limited mode with no external-domain allowlist and no
terminal-control socket. A code-owned watcher outside the provider sandbox
validates each typed artifact, accepts a content-free callback in the operation
ledger, records the exact checkpoint, and sends the exact bounded `advance`
command through the generic runtime adapter. Per the official
[Codex configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference#configtoml),
an omitted domain map denies every external destination until an allow rule is
added. The generated profiles also explicitly disable upstream-proxy chaining,
broad local binding, non-loopback listeners, arbitrary Unix sockets, and
SOCKS5/UDP. Hermetic tests parse and assert this configuration contract; they do
not depend on a live Internet endpoint. The worker writes a completion marker
only after successful callback delivery, so replay never duplicates the origin
wake. Before synthesis starts, `advance` also records a content-free SHA-256 pin
for the validated fetch artifact in the harness runtime state. The worker
rechecks it after provider execution, and finalization checks it once more
before cleanup, so a coordinated source/manifest rewrite cannot change synth
provenance. `research-isolation.py advance` delegates exact provider exit and
cleanup to `RuntimeSessionManager` before starting the next stage or returning
the validated cited artifact. `status` is read-only. The coordinator surface
is never a cleanup target.

Unattended Codex task splits use `workspace-write` with `-a never`. The only
additional writable root is the validated Git common directory needed by the
linked task branch. The network proxy allows client connections to exactly
`localhost`, `127.0.0.1`, and `::1`, plus one exact user-owned cmux Unix socket;
loopback binding is allowed, while external domains, non-loopback proxying,
upstream proxy chaining, arbitrary Unix sockets, and SOCKS5/UDP remain disabled.
This supports local MCP/services and
task-side review/escalation/reap callbacks without outbound Internet access.

Both Claude and Codex background commands receive a harness-generated
owner/root-controlled `PATH`. It contains the selected Python runtime plus
available Homebrew, Git, uv, Docling, cmux, Claude, and Codex directories, so a
task does not inherit a stale GUI/session path. Unattended executors also receive
the standalone `config/dcg/task.toml` through `DCG_CONFIG`. DCG 0.6.x replaces,
rather than overlays, an explicit config, so this task policy repeats all base
packs and explicit dangerous-operation blocks. The base profile allows amend,
cherry-pick, and staging but blocks rebase; the isolated task profile also
allows rebase. Both keep push, hard reset, file discard, worktree or branch
deletion, repository-wide rewriting, and infrastructure destructive actions
blocked. Tests compare the task/base policies and exercise both allowed and
denied commands.

Dispatch and unified review resolve the current repository defaults from
`config/model-routing.toml`. Simple review stays on one selected holistic
route. Default Deep resolves independent Anthropic and OpenAI holistic routes; an
explicit model/runtime override instead opens intent and engineering lanes on
that model alone. Explicit Full resolves the four-lane Anthropic/OpenAI by
intent/engineering grid and rejects model/runtime overrides before launch.
Review model overrides accept registered aliases or exact registered model names;
unknown models and runtime/model mismatches fail closed. Every resolved route
remains recorded in operation metadata. The bounded
daily summarizer inherits the current session's exact model and changes only
effort to the centrally configured daily value.

D-265-EPH-01 permits a registered code-owned ephemeral adapter for bounded
review and schema-producing steps without cmux. The adapter must complete a
subscription/ChatGPT billing-profile preflight before effect, compile fixed
provider-specific argv, receive only a minimal ContextPacket, accept only a
schema-validated result, enforce bounded capabilities, and persist durable
receipts. The public PipelineSpec records `execution: ephemeral` and logical
route aliases, never CLI transport names. Ambiguous auth, nonzero exit, or an
invalid result is terminal/typed and never falls back to paid credits, another
provider, or a hidden interactive session. Arbitrary direct print-mode commands
remain prohibited; continuable work stays in visible cmux sessions.

The registered Codex schema profile pins `web_search="disabled"` and fixed
developer instructions. Quoted requests are input data, not new authority;
workflow descriptions preserve the supplied input, role and approval boundaries
or report an incompatibility. Native config/prompt inspection proves the pin and
developer-role binding, not model compliance or isolation of every tool.
This profile does not change the host rules of ordinary interactive/app sessions.

Reviewers remain product-read-only but are no longer toolchain-starved. Review
specs, callbacks, baselines, liveness state, and results live under exact
owner/operation/run identity, so several sessions in one project do not share
singleton files. Simple review uses one holistic lane. Default Deep uses two
independent holistic model lanes; single-model Deep and explicit Full reuse the
same independent intent and engineering specialist responsibilities. Anthropic
reviewers keep `dontAsk` but may read and run arbitrary local checks inside the
native Claude OS sandbox. The product worktree and Git metadata stay explicitly
read-only; writes are limited to operation-owned review scratch/callback roots
and one private test temp directory. Unsandboxed fallback, inherited user or
project settings, external network domains, Unix sockets, MCPs, hooks,
arbitrary status-line commands, and credential reads are disabled fail-closed.
A pinned repository-owned Claude `statusLine` shows only model, effort,
context usage, and native 5H/7D limit percentages inside the reviewer
workspace; it has no lifecycle or cmux authority. The subscription-compatible
profile keeps OAuth/keychain authentication available while excluding
user/project/local setting sources and ordinary `CLAUDE.md`, disabling skills,
marketplace autoinstall and MCP, and retaining the exact native sandbox. Host
managed policy, when present, remains authoritative. Codex keeps its
private scratch directory, exact loopback access/binding, disabled web search,
and no product writable root. `tests/test_task_lifecycle.py` and
the harness adapter and task lifecycle suites reject command, environment,
writable-root, domain, and socket drift.

The DCG suite resolves an explicit `DCG_BIN`, then `PATH`, then the portable
user/Homebrew install locations. A GUI-launched reviewer can therefore test the
repo-shipped policy with the installed binary without inheriting the foreground
terminal's PATH, while an invalid explicit override fails closed.

This task policy is a portable repository default. It does not rewrite a
user's foreground Claude/Codex permission settings; a personal foreground
session may deliberately use fuller trust while public installs retain their
own host policy.

Background tasks still pause on a probable defect in the orchestration itself:
the executor that discovered the defect must not decide that its own repair is
safe. Its `mechanism-failure` marker tells the owning coordinator to classify
immediately. The coordinator auto-repairs only a repo-owned, local,
reproducible, reversible, in-scope defect with preserved dirty work and no new
permission, dependency, security, public-interface, migration, destructive, or
external-effect boundary; otherwise it asks the user once. Stop hooks never
self-repair. The canonical decision table is
[failure-to-repair contract](skill-references/failure-repair-contract.md).
An explicitly authorized stale cleanup may use `cancel-stale` only for an
expired, exact subtree. It never replays a pending effect: the narrow supported
surface-open, provider-start, and local-verification shapes are absorbed and
atomically terminalized; live, unknown, or incompletely identified resources
remain attention-required.

## Orca native session workflows

`orca-open-session` discovers registered connections and pins the runtime,
workspace, agent and full provider ID before opening. Terminal provider proof
comes from `session.tabs.list` agent status joined to the returned handle;
terminal show alone carries no such identity in the inspected host. A private
write-ahead receipt prevents repeating a launch with an uncertain outcome.
Screen reads and `navigated: true` are required before completion.

`close` detects `ORCA_STRUCTURED_SESSION=1` before cmux. Its synchronous turn-end
must be clean before `orca-close-session.cjs` resolves the vault workspace and
closes the uniquely matching `agent-session` tab with explicit user intent.
The helper reads inventory again to verify target absence and neighbor retention.
Internal schemas, selected installation and host/CLI version are checked.
Unknown close outcomes are inspected without resending. No GUI clicks or renames.
