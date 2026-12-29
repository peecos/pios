# Agent Thread v0.1

**Compatibility note — December 8, 2026:** the current human-facing identity
model is [PAL](pal-v0.1.md). In its optional thread format, `agent_ref` becomes
`pal_ref`, `title` becomes `thread_name`, and the profile default pointer is
`pal_default_thread_id`. Values and native identifiers are preserved. Already adopted unqualified Pal
identities require the explicit [legacy compatibility reference](pal-legacy-identity-compatibility-v0.1.md)
in the PAL thread format; this earlier schema is not silently widened. This
earlier schema remains readable; its required envelope is not the minimum Pal
definition. General is created when conversations are set up, not as a
prerequisite for a Pal. Multiple concurrent assignments and executions may
represent the same Pal without implying delegation or a single coordinator.

**Draft amendment, 18 December 2026 (for owner review; not adopted):** see
"In a unified communication history" below for how threads relate to one
owner-level history, and what General covers there.

Status: **draft, optional reference model**. This companion defines a durable
conversation identity independently of applications, tabs, model providers,
sessions and machines. It complements the [Persistent Agent Profile](persistent-agent-profile-v0.1.md)
and the existing [work-linked discussion capability](capabilities/crds/maintain-work-linked-discussion-thread.md).
The [reference schema](schemas/agent-thread-v0.1.schema.json) is an implementation
aid, not a new mandatory Core API, transport, registry or compatibility level.
The examples are synthetic; valid records do not establish operational adoption.

## One logical conversation, several presentations

An **Agent Thread** is a continuing conversation involving a persistent agent.
Its stable `thread_id` identifies that conversation wherever it is presented.
An application may display it as a chat, focused thread, terminal tab, voice
continuation or history view. A thread may exist with no open tab or running
model. Technical workers and ordinary terminals need not have owner-facing
threads.

| Identity or relationship | Meaning |
|---|---|
| `agent_ref` | Persistent agent responsible for conversation continuity; not an automatic task owner or authority over other participants |
| `thread_id` / `thread_ref` | Stable conversation identity / a reference to that identity |
| Profile `default_thread_ref` | The agent's default conversation, initially titled **General** |
| `participant_refs` | Other people or agents participating, with access governed separately |
| `work_refs`, `outcome_refs` | Existing tasks, projects and results discussed; their canonical state stays in its own records |
| `context_refs` | Relevant domains, areas, source documents and other governed context |
| `execution_refs` | Actual execution records, which retain native session, model, host and action provenance |
| `surface_bindings` | Explicit relationships to application-native objects in their own namespaces |
| `view_states` | A viewer's pin preference in a specified surface, with its own revision and change evidence |

A thread can discuss several work items; one work item can be discussed in
several threads. A thread can have multiple execution sessions, and a session
can serve multiple threads only with explicit message/work attribution. The
link is not permission to import an entire session into every linked thread.
Messages, calls, operations, assignments and results retain their own identities.

```mermaid
flowchart LR
  A[Persistent agent] -->|default_thread_ref| G[General thread]
  A -->|agent_ref relationship| T[Focused or shared thread]
  T <-->|work_refs| W[Work records]
  T -->|execution_refs| E[Execution records]
  T -->|surface_bindings| S[Chats, tabs and other app views]
```

## General and focused threads

Each owner-facing agent with conversations has one default thread within its
owner scope. Its initial display title is **General**, and `kind` is `general`.
Two agents can both display General because identity comes from `thread_id`,
not the title. The same agent's General on several devices or applications
normally refers to the same thread, with separately scoped bindings and views.
Renaming or localizing the title does not change its identity or default status.

`kind: focused` represents a sustained subject. `kind: shared` represents an
explicit shared discussion; it still names a continuity agent and records other
participants. Neither implies a hierarchy, execution permission or a project-
based persistent agent identity. General may have contributors too; kind is a
navigation purpose, not a participant count or capability classification.

`default_thread_ref` is a pointer, not a separately maintained conversation.
During proposal/adoption preparation it may be absent. In an adopted
conversation-enabled setup it must resolve to a `general` thread with the same
owner and agent. There is exactly one current default for that pair. Changes to
that pointer retain the previous reference and decision provenance. Creating
a default must reconcile existing conversations rather than allocate one per
device or every time an application connects.

Focused threads can retain `origin_refs` to the initiating message or request
and a `related_threads` link to General. This does not require a nested tree or
a separate universal conversation-container ID. Existing application-level
conversation/container IDs remain in the surface binding.

## Stable identity and source authority

Use an opaque, globally unique, namespace-qualified identity. For a newly
created thread without an existing adopted identity, the reference convention
is `urn:uuid:<UUID>`. Reuse an already adopted durable object identity where its
meaning is this same conversation; do not mint a competing identity merely to
match this spelling. The schema requires a namespace-qualified nonblank string,
not a specific vendor or UUID version. It cannot prove uniqueness or durability.

Never derive identity from an agent name, role, title, project, path, machine,
provider or native tab/session ID. A reference is not necessarily a clickable
URL. Resolve it to a current authorized owner-facing location; keep that link
separate from identity. This model creates no new URL scheme or public resolver.

`canonical_source_ref` declares the authoritative record home. Preserve the
same identity and provenance if that home changes through an explicit transfer.
Use existing governed record and History facilities; a separate global service,
duplicate transcript store or accumulating agent biography is not required.
In PIOS, follow existing identity, provenance, revision and adoption rules.
Other setups can preserve the same logical relationships in their own store.

`adoption_state` distinguishes `proposed` records from `adopted` records.
Adoption requires an attributable decision. A draft schema, example, mapping
row, or confirmed display name does not adopt a real conversation or connect an
application. Metadata may be defined before any actual IDs are assigned.

## Surface bindings and execution

A surface binding records the application, its installation/account/server
namespace, native IDs, observation time, evidence and mapping state. Native
IDs are opaque strings. An ID that is unique on one server is not presumed
unique on another. Record conflicting observations rather than selecting the
most convenient native-session value.

`mapping_state` is `proposed`, `verified`, `conflicted` or `retired`.
`projection` is `complete`, `excerpt`, `pointer` or `unknown`. Complete means
the explicitly verified declared conversation coverage, not proof that every
attachment, historical byte or recovery path is available. Mapping verification,
content coverage, retention and tested recovery are distinct claims.

Multiple surfaces can represent the same thread. A reusable app window or tab
can show different threads over time; keep binding history and explicit scope
instead of assigning the entire surface permanently to one conversation.
Cross-thread attribution is required when one container multiplexes threads.

An adapter may embed the canonical reference in a native record, maintain a
governed mapping, or provide an export/import manifest. It must preserve native
IDs, provenance and unknown state. This reference format does not require
changing an application's wire field names or implementing bidirectional sync.

## Continuity, branching and state

- Reopening, pinning, renaming, switching model/provider, replacing a runtime or
  moving a tab preserves `thread_id` when continuing the same conversation.
- Reassigning conversation stewardship preserves identity and historical
  attribution; it does not retrospectively rename executors or grant access.
  Moving a default conversation also requires explicit default-pointer handling.
- A genuinely new branch receives its own identity and a `branched_from`
  relationship. Similar titles or overlapping work do not establish sameness.
- Merges and splits require an explicit decision and preserved source links.
  Do not silently delete or renumber originals; retain aliases/redirects through
  the chosen record authority where appropriate.
- `lifecycle: open | archived` is conversation availability. It says nothing
  about task completion, approval, cancellation, unread state or execution.
- `pin_state: pinned | unpinned` is a viewer/surface preference. Cross-app
  synchronization is an explicit policy, not a consequence of sharing an ID.
  Unpinning never means killing a process, deleting history or cancelling work.
- Binding or restoring a conversation does not send its last request again.
  Execution retains operation identities, idempotency and reconciliation of
  uncertain results in its own contracts.

Linking a thread or adding a participant does not grant data access. Personal
private, privately shared and public presentations follow the same existing
governance; organization scopes and external disclosure remain explicit.
Persona, title and thread kind do not set intelligence or available skills.

## In a unified communication history

The [Unified Communication History](unified-communication-history-v0.1.md)
places every human-facing conversation of one owner in a single chronological
history. A thread as defined here is then a continuing line through that
history rather than a store of its own.

| Here | In the unified history |
|---|---|
| A thread of kind `general` | The agent's participant view without a topic: everything between the owner and that agent. |
| A thread of kind `focused` | The agent's participation in one channel, or in one thread under a channel. |
| A thread of kind `shared` | A channel or thread in which several participants take part. As before, it has one thread record, which names a continuity agent and records the other participants. The messages exist once. |
| `origin_refs` | The message or request a thread started from. For a thread under a channel, this includes its anchor message. |
| `branched_from` | Unchanged: a new thread with a source relationship to an earlier one. Threads under the same channel may share an anchor. |
| `surface_bindings` | Unchanged. They are the bindings through which a surface connects to the history's connection points. |
| `execution_refs` | Unchanged. Executions are referenced from messages and are not part of the history. |
| `canonical_source_ref` | Unchanged: the authoritative home of the thread record. A thread that is part of a unified history also references that history and the channel or thread it corresponds to; until a field is defined, in `extensions`. |

Consequences:

- **General.** The owner-level General is the whole history that the viewer
  may see. An agent's
  default thread remains that agent's General and is one view of it. The rule
  of exactly one current default per agent and owner is unchanged.
- **Depth.** The history has channels and one level of threads under them.
  Focused threads that were related only through `related_threads` can be
  placed as channels, or as threads under a channel with an anchor, when an
  owner adopts the unified history. Placement is an explicit decision; thread
  identities do not change.
- **Content.** Only messages between lasting identities belong to the
  history: human-facing communication and, shown by filter, messages between
  Pals (see [PAL](pal-v0.1.md#messages-between-lasting-identities)). Execution
  inside one identity does not. A thread record may still reference work,
  outcomes and executions; these keep their own homes.
- **Several surfaces.** A message shown on several surfaces is one message.
  A surface that keeps its own copy records the binding to it.
- **Pinning and archiving** stay viewer and navigation state, as above.

An implementation that does not use a unified history is unaffected by this
section.

## Schema and implementation checks

The schema defines the record fields and enums, with namespaced extensions.
The [synthetic examples](examples/agent-threads-v0.1.json) show two distinct
General threads, a focused thread on multiple surfaces, and a shared thread.
They are fictional fixtures, not identifiers for a real owner's agents.

Per-record validation covers field shapes, adoption evidence and reference
syntax. The adopting implementation must additionally verify:

1. Identity uniqueness, source authority, referenced-record existence and
   permitted owner/disclosure scope.
2. Exactly one current default per conversation-enabled agent/owner pair,
   with a matching General record; resolve duplicates before activation.
3. Revision-safe updates, binding conflicts and historical attribution; do not
   equate a response timeout with failure or mint a replacement automatically.
4. Correct many-to-many work, surface and execution relationships and explicit
   message/operation provenance where a runtime or container is shared.
5. Actual retrieval, export and recovery guarantees before claiming continuity.

Existing application APIs, message schemas, conflict algorithms and capability
adoption remain under their own contracts. This draft supplies common meaning
and a selectable representation, not proof of a shipped integration.
