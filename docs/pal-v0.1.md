# PAL — Portable Agent Layer v0.1

Status: **PAL terminology selected; optional reference format under development.**
This model is independent of PIOS, EIOS, applications, providers and runtimes.
PIOS can adopt it using existing governed records; it does not add a mandatory
Core API, registry, memory service or compatibility level. Earlier persistent
agent and Agent Thread formats remain readable compatibility formats.

**Draft amendment, 18 December 2026 (for owner review; not adopted):** adds the
relation to the [Unified Communication History](unified-communication-history-v0.1.md),
separates a *team* from a *team package*, and links the
[team package](team-package-v0.1.md), [workflow definition](workflow-definition-v0.1.md)
and [Entourage in a Box](entourage-in-a-box-v0.1.md) documents. No identifier, field or
existing rule is removed.

**Draft amendment, 26 December 2026 (for owner review; not adopted):** adds
[Messages between lasting identities](#messages-between-lasting-identities):
which exchanges are messages and belong in the communication history, the kind
every message carries, and that a message between Pals carries no authority.
It replaces the earlier default that exchanges between Pals stay out of the
history; work inside one identity stays out as before.

PAL has its own site, written for a reader who starts from PAL and not from PIOS:
[valto.github.io/pal](https://valto.github.io/pal/), with the specification in short form, how a
Pal learns, working practices and a starting kit. This document remains the full text.

**A Pal is a persistent, portable, human-facing AI identity that can be represented by
one or more technical agents, across multiple threads, sessions, models,
runtimes and machines. Humans interact with Pals. Pals operate through agents.**

PAL names the technical layer. Pal and Pals name individual identities.
The formal expansion is **Portable Agent Layer**; persistence remains essential.
Portability covers models, runtimes, machines, applications and frameworks, and
also changes of owner, steward or organizational affiliation when authorized.
The friendly meaning is intentional: **Me and my Pals**. A Pal can support any
part of life, including learning, interests, companionship and personal matters;
employment or productivity is not a required purpose. People need not track
which technical agents or machines currently represent the Pal.
Persona means optional personality and presentation, not identity. A Pal can
usually work in the background and still have a continuing human relationship.
A permanent infrastructure service or temporary worker does not become a Pal
merely because it has a name. Technical agents need not have Pal profiles.

## Start with two fields

```json
{
  "pal_id": "urn:uuid:20000000-0000-4000-8000-000000000001",
  "pal_name": "Rowan"
}
```

This is a complete minimal definition, using a fictional example identity.
An optional `pal_profile.purpose` can explain the main reason for the relationship.
No job specification, formal maturity level, personality, thread, running model,
assignment, PIOS installation or adoption workflow is required to describe a Pal.
Profile detail grows through actual use, instructions, feedback and needs.
Observed suggestions remain distinguishable from accepted instructions.

The [Pal schema](schemas/pal-profile-v0.1.schema.json) requires only `pal_id` and
`pal_name`. Every other field is optional. The comprehensive example illustrates
possible richness, not minimum configuration. An integrating system still
applies its actual permissions, provenance and record-update rules; a small
profile does not bypass them. Those requirements can live in its existing
record envelope instead of being repeated in every Pal document.

Use an existing adopted persistent identity where available. Otherwise an opaque,
globally unique, namespace-qualified ID such as `urn:uuid:<UUID>` is the reference
convention. Preserve the value through renames and format changes. Name, role,
project, model, session, host and app-member IDs do not substitute for it.
The ordinary format validates qualified spelling, not uniqueness, ownership or authority.
An already adopted unqualified ID is retained verbatim through the separate
[versioned legacy compatibility view](pal-legacy-identity-compatibility-v0.1.md),
not forced into the ordinary schema by prefixing or issuing a replacement ID.

## PAL.md: a readable portable definition

`PAL.md` is a **proposed convention**, not an already standardized filename that
all existing frameworks automatically load. It describes an enduring collaborator
in ordinary Markdown, with a little deterministic metadata where useful. A
compatible environment can explicitly read it and resolve its authorized source
references. No dedicated app, server, runtime, registry or packaging framework
is required to start. The JSON representation is optional.

| Definition | What it describes |
|---|---|
| `SKILL.md` | How to do a particular kind of work |
| `PAL.md` | Who is collaborating and their primary purpose, responsibilities and approach |
| Staff blueprint | How several Pals or reusable definitions can collaborate |
| PIOS / EIOS | Personal or institutional intelligence and governance available through relationships |

A Pal may discover, select, combine, apply and develop skills within the current
mandate. Skills remain separate reusable resources, with their own format,
version and applicable rights. PAL does not redefine `SKILL.md` or make every
listed skill available, installed, trustworthy or licensed for redistribution.

An individual definition can start this small:

```markdown
---
pal_id: "urn:uuid:20000000-0000-4000-8000-000000000001"
pal_name: "Rowan"
---

Curious help with evidence, decisions and learning, across work and everyday life.
```

Only the two identity/name attributes are necessary for this individual.
Frontmatter is the proposed machine-readable carrier; an existing record may
supply the same metadata. Filename, directory and headings do not establish
identity. Plain prose can evolve without filling a comprehensive form.

Keep primary purpose, typical responsibilities, optional persona, working
principles and preferred capabilities in `PAL.md`. Link to skills and existing
governing sources where useful. Keep affiliations, actual grants, assignments,
threads, sessions, runtime state, measurements and historical evidence in their
own sources. A rich profile view can combine these references without making
the definition an accumulating database.

A definition may also say, in a few lines, **what this Pal follows over time**:
the kinds of decisions, commitments or changes its role makes important. Where
a [unified communication history](unified-communication-history-v0.1.md) is
used, this is the lens through which the Pal's own maintained perspective is
produced. It is descriptive guidance; it grants no access.

Choose one authoritative definition source. If `PAL.md` is that source, a JSON
profile or UI derived from it records its source and revision; edits return
through the same authority or explicit reconciliation. If a governed structured
record is authoritative, `PAL.md` can instead be its declared export. Do not
maintain both as independent masters. `definition_ref` can identify the selected
definition revision. A path is a location, never a replacement for `pal_id`.

The [Rowan PAL.md](examples/pals/rowan/PAL.md) is a fuller example. The surrounding
comprehensive assessment contains operational and historical detail; that detail
does not all belong in the portable definition file.

### Optional sections that proved useful

Added 19 December 2026, from first use. None is required.

- `born`: the date the Pal was established. Earlier experiments under the same
  name can be listed as provenance; they are not the Pal's history.
- **What I follow over time:** the lens through which the Pal summarises its
  own history for its owner. It grants no access.
- **Hard-won lessons:** a handful of lasting lessons, each with the incident it
  came from, confirmed by the owner. Working lessons live beside the
  definition, not in it (see "The Pal's home").
- **One Pal, many threads:** a short statement of how the Pal speaks of its own
  threads (see below), so that it is read with the identity itself.

## Reusable blueprints and particular Pals

A reusable definition describes a possible collaborator. A particular Pal has
its own identity, relationships and accumulated experience. Sharing a definition
does not transfer an individual. The [research collaborator blueprint](examples/pal-blueprints/research-collaborator/PAL.md)
is explicitly labelled `definition_kind: blueprint` and contains **no `pal_id`**.
It can carry `blueprint_id` and `blueprint_version` when sharing or update lineage
makes them useful; those are definition identifiers, not a live identity.

| Operation | Identity and version behavior | Information treatment |
|---|---|---|
| Share a blueprint | Same blueprint/version; no Pal is created or transferred | Share only the definition and redistributable resources |
| Create a new Pal from it | Establish a new `pal_id` and name; optionally record `origin_blueprint_ref` to the exact version | Start new relationships/history; no automatic inheritance of grants, sessions or reputation |
| Move an existing Pal | Preserve `pal_id`; record changed locations, relationships and applicable authority | Move only permitted information; preserve thread identities and source references where applicable |
| Update an existing definition | Preserve `pal_id`; advance its definition revision with source provenance | Review/apply the change; do not reset experience or silently replace mandates |

[Rue](examples/pals/rue/PAL.md) and Rowan illustrate two separate individuals
from the same blueprint. They do not share identity or private history. A later
blueprint release is an available update, not permission to overwrite either
individual's evolving definition. `origin_blueprint_ref` retains the creation
lineage; an applied later update belongs in change provenance. Format version,
blueprint version and individual definition revision are different concepts.
Use existing document/Git versions where available rather than adding counters
solely to populate a form.

Copying an individual's `PAL.md` for backup or migration keeps that identity; it
does not create a second Pal. Deliberately creating another individual from that
definition assigns a new identity and carries only permitted reusable content.
Two simultaneous copies with the same ID represent the same Pal and must respect
current assignments and source ownership; a copied file is not a new independent
writer or proof of identity, control, access or right to impersonate that Pal.

## Ownership, stewardship and affiliations are relationships

A Pal may be independently operated, work with several organizations at once, or
move between personal and institutional contexts. Independent operation is a
relationship arrangement, not a new fundamental Pal type or a claim of legal
personhood. Relationships can change while the Pal's identity continues.

Distinguish the author/licensor of a reusable blueprint, stewardship or control
of an individual definition, its technical operator, organizational affiliations,
the party commissioning an assignment, and the owners of information used for
that assignment. None is necessarily the same party. Hosting does not confer
ownership; affiliation does not grant access or ownership of the Pal. Record an
ownership transfer only where applicable rights and the involved authorities
permit it. The human analogy does not settle those rights by itself.

Use existing relationship, contract, mandate and source-governance records. Where
needed, each relationship identifies the Pal and other party, its meaning/scope,
effective period and authority/evidence. These are illustrative information
requirements when an actual relationship exists, not mandatory Pal creation
fields or a new relationship database. Optional `relationship_refs` point to
those authoritative records; current membership lists are generated views.

The earlier optional profile-envelope `owner_ref` means the owner of that source
record in its existing contract. Preserve that value and contract when reading
legacy data; it must not be promoted to an inseparable owner of the Pal, all its
history or every source it can access. New portable definitions need no owner
field. PIOS/EIOS membership and ecosystem classification belong to contextual
relationships, not exclusive identity categories.

Confidential context remains under each source owner's rights. Moving an identity
does not copy an institution's knowledge, grants, credentials or conversations
into another institution. Transferable experience and skills still need a basis
for reuse; summarization or removing names does not automatically make confidential
material portable. Reference metadata, titles and relationship existence can
themselves require restricted disclosure. Omit or redact them when the destination
is not entitled to see them, recording the private continuity gap at the source.

An engagement may end while other affiliations continue. Its grants and writer
assignments follow their actual termination/revocation rules. Pending work and
unknown operation results still need attributable handoff or reconciliation;
changing affiliation must not silently restart or duplicate them.

## Vocabulary and information ownership

| Attribute | Meaning | Authoritative home / treatment |
|---|---|---|
| `pal_id` | Stable identity | Pal identity record; required |
| `pal_name` | Human-readable name | Pal identity record; required; changeable, not a unique key |
| `pal_profile` | Optional descriptive detail | Pal definition or an existing governed profile source |
| `pal_ref` | Reference to a Pal | Thread, assignment, work or execution relationship |
| `pal_thread_ids` | Threads whose continuity Pal is this Pal | Generated view of authoritative thread relationships; no separately edited list |
| `pal_default_thread_id` | Current General conversation | Optional pointer on the Pal record; one authoritative value per relationship scope |
| `thread_id` | Persistent conversation identity | Thread record; survives replacement of execution |
| `thread_name` | Human-readable conversation name | Thread record; changeable |
| `agent_session_ids` | Associated technical sessions | Generated view of execution bindings, retaining provider/runtime namespace and provenance |

Derived lists are not accepted as writable profile fields in the reference
schema. A read model may expose them, with source references, generation time,
coverage and access filtering. A list of bare native session strings is not a
universal join key. Preserve each native identifier and its namespace; obtain
state and actuality from the source execution record.

`record_type`, `schema_version`, `schema_ref`, `revision`, `owner_ref`,
`canonical_source_ref` and `provenance` are optional record-envelope information.
They can be supplied by an existing storage/API contract. Their omission from
the minimal Pal definition does not remove the need to know whose information
is being handled or which copy governs an action. The supplied `schema_ref`
values identify these reference schemas; they do not promise a network resolver.
`definition_ref`, `origin_blueprint_ref` and `relationship_refs` are optional
references when those sources exist. None increases the two-field minimum.
Existing `owner_ref` is a compatibility envelope field as clarified above, not
a permanent affiliation or permission bundle.

## Descriptive guidance and deterministic constraints

**Be descriptive wherever possible and deterministic wherever necessary.**

Most profile characteristics express primary, typical, preferred or default
behavior. These can evolve and can be adapted to a task within its mandate:

| Optional profile detail | Intended meaning |
|---|---|
| Primary roles and standing responsibilities | Focus and continuity, not an exclusive job description |
| Expertise and typical skills/tools | Useful emphasis; not a capability ceiling or an access grant |
| Persona | Adaptable interaction style; not intelligence, credentials or biography |
| Life domains and context relevance | Cross-cutting lenses, not departments or information silos |
| Preferred models, runtimes and locations | Routing preferences; actual execution is recorded separately |
| Preferred interaction mode/interfaces | Defaults, not proof of enabled behavior or permission |
| Success indicators and learning goals | Useful guidance; agreed targets and measures retain their own records |

Actual intelligence and execution capability depend on the model/configuration,
tools, skills, relevant context and conditions of each execution. A research Pal
may do authorized engineering work with suitable resources. Adding execution
capacity does not automatically justify creating another Pal.

Deterministic requirements belong in attributable mandates, policy/grant
records, work commitments, source-ownership records, operations and execution
bindings. Examples include spending and disclosure limits, exclusive writer
ownership, effective permissions and technically necessary interoperability
contracts. References to these records are exact; their content is enforced at
the actual action boundary. Free-text preferences cannot grant or revoke rights.
Missing permissions mean unspecified in the profile, never permission granted.

The schema annotates fields with their information role and interpretation.
Shape validation detects bad structure; it does not enforce external policies.
Descriptive vocabularies use suggestions rather than closed professional or
personality enums. Exact machine states use enums only in records that need
them. Missing optional detail is unspecified, not false, zero, unavailable or
verified. Configuration, activation and observed state remain separate.

## Threads, representation and delegation

A [Pal thread](schemas/pal-thread-v0.1.schema.json) minimally names `thread_id`,
`pal_ref` and `thread_name`. Its record may also reference existing work,
assignments, outcomes, executions, participants and application bindings.
These records can remain in their current authoritative systems. `pal_ref` is
ordinarily the qualified Pal ID string. An already adopted unqualified identity
uses the explicit scoped reference in the [legacy compatibility contract](pal-legacy-identity-compatibility-v0.1.md);
a bare unqualified string is not a valid ordinary reference.

```mermaid
flowchart LR
  P[Pal identity and optional profile] --> G[General conversation]
  P --> T[Other persistent threads]
  T <--> A[Concurrent scoped assignments]
  A --> W[Work and accountability]
  W --> O[Outcomes and evidence]
  T <--> E[Technical execution instances]
  E --> B[Native sessions and app bindings]
```

General is the default conversation once conversations are set up. A Pal can
exist before it. `pal_default_thread_id` points to one current General in the
relevant owner/relationship scope; do not create one per device or provider.
General's initial `thread_name` is `General`; renaming it preserves identity.
A profile without a default pointer is valid. An implementation enabling the
default conversation resolves the pointer, Pal and scope together. General is
not a mandatory scheduler, exclusive executor or universal route for all work.
The common single-relationship case uses a single pointer. Multi-audience deployments
keep separately governed scope-specific relationship records, not a shared
General that exposes private conversations to every audience. The same Pal can
have separate General threads for distinct personal or organizational relationship
scopes. A global shared definition must not expose one party's private default to
another. Scope-specific relationship records then carry the applicable default;
the profile shortcut is omitted unless its scope is unambiguous.

Threads and work are many-to-many. Threads and sessions can also be many-to-many
when messages and operations have explicit attribution. Multiple concurrent or
sequential executions may represent the same Pal within one or several threads.
**Representation** means acting as that persistent identity under the applicable
mandate. **Delegation** means one actor assigns scoped work to another under
actual delegated authority. Representation alone does not establish a parent,
subordinate relationship or reporting hierarchy. Record delegation only where it
actually occurred, with the mandate, parent, work scope and actual actor.

Moving the whole responsibility for a thread, or for all of a Pal's work, to
another Pal is a **handover**, not delegation: the receiving Pal answers for the
work from then on, identity and lessons stay where they are, and access is
granted anew by the owner. See [PAL adoption practices](pal-adoption-practices-v0.1.md).

The earlier [thread companion](agent-thread-v0.1.md) retains the detailed
continuity rules for native bindings, branching, pinning and recovery. Its
legacy `agent_ref` corresponds to `pal_ref`, and `title` to `thread_name`.
Native app field names and values stay untouched. A new branch gets a new
thread identity and a source relationship. Rename, unpin, archive, execution
replacement and migration do not themselves replace identity, finish work,
cancel work, delete history, grant access or replay a previous request.

### With a unified communication history

An owner may keep one chronological history of all human-facing communication,
as described in the [Unified Communication History](unified-communication-history-v0.1.md).
The thread model above stays valid and reads as follows:

| PAL element | In the unified history |
|---|---|
| Pal | A participant. All communication with that Pal, across every topic, is the Pal's participant view. |
| A Pal's General thread | That whole participant view: everything exchanged with the Pal, whatever the topic. It is the default place to talk with the Pal. |
| Another persistent thread | The Pal's participation in one channel or thread of the history. |
| `thread_id`, bindings | Unchanged. The thread record references the channel or thread it corresponds to, and its anchor message where it sits under a channel; until a field is defined, in `extensions`. |
| Execution, native session | Referenced from the messages it produced. Not part of the history. |

Two points need care:

- **"General" has two scopes.** In the unified history, General is the owner's
  whole history across all participants, as far as the viewer may see it. A Pal's General is one view of it.
  Both may be labelled General in their own place; a surface that shows them
  side by side makes clear which is which, for example by showing the Pal's
  default thread under the Pal's name. Neither is a separate container.
- **A thread belongs to a topic, and the Pal is a separate dimension.**
  Several Pals may take part in the same channel or thread. A shared
  conversation keeps one thread record, as before, naming its continuity Pal
  and the other participants; the messages exist once.

What enters the history is defined there: in short, messages between lasting
identities, each with its kind (see the next section). Work inside one
identity, drafts and tool activity are working records, referenced where
retained. The scope rule above still applies: a Pal serving
several relationship scopes has a separate default per scope, and each scope
belongs to its own owner's history.

### Messages between lasting identities

Whether an exchange is a message, and so belongs in the communication history,
follows from who is on each side of it, not from the tool it passed through.

1. **A message is what passes between two lasting identities.** A lasting
   identity is a human or a Pal; the owner is the usual human. A message has a
   sender and a receiver, and each is one of them. Messages belong in the
   communication history.
2. **Execution inside one identity is never a message.** Helpers and
   sub-agents, tool calls, working steps and a session's internal prompts are
   how one identity does its work. They stay working records, which a message
   may reference.
3. **Every message has a kind:** human to Pal, Pal to human, between humans,
   Pal to Pal, a Pal to itself from another of its threads, or automatic. An automatic message
   is sent by a service, a routine or a timer; it is recorded as such and
   never as a person's words. A Pal's notice stays that Pal's message, marked
   as a notice.
4. **A message between Pals carries no authority of its own.** It is never the
   owner's words, and it is not delegation unless delegated authority actually
   exists. An owner's go that one Pal passes on to another counts only as far
   as it quotes the owner and the passing-on is verified, for example against
   the owner's own message in the history.
5. **Views default to the owner's own exchanges.** Messages between Pals, and
   from a Pal to itself, are shown by filter. Any count or measure built on
   messages says which kinds it counts.
6. **A message between Pals keeps the audience of the thread it came from.**
   It carries that thread's boundary references; passing something on does not
   widen who may see it.
7. **The sender is established by the channel, not by the message's own first
   line**, wherever the implementation can do so. Where it cannot, the message
   is recorded with what is actually known about its sender.

Why, from two implementations in December 2026:

- In one, Pals wrote to each other through the same route as the people they
  work for, and those messages had been recorded under a person's name. In a
  sample, well over half of the messages counted as one person's were Pal to
  Pal, and a report built on that count drew a wrong conclusion.
- In the same one, every piece of work found stalled on one day sat between
  two Pals: a request that one Pal believed another held. With these messages
  in the history, who asked whom, and whether it was answered, is read and not
  reconstructed.
- In the other, messages between Pals were left out on purpose, as this
  document then said. A Pal's note of its day therefore missed everything
  another Pal had asked of it.

At the time of writing one implementation records messages between Pals with
their kind and has tested it; neither has long use of it yet.

## Concurrent assignments and accountability

A Pal may have **zero, one or many concurrent assignments**. There is no global
single-assignment invariant and no required single coordinating process. A
coordinating assignment may exist where useful. It has its own scope, not
automatic authority over every other assignment for the Pal.

| Record | Accountability |
|---|---|
| Pal | Continuity of relationship and standing responsibility |
| Assignment | Applicable mandate, scope, participants and coordination arrangement |
| Work | Accountable party for a particular objective or commitment |
| Execution | Actual technical actors, sessions, models, hosts and operations |
| Outcome | What was accomplished, its evidence and original attribution |

Keep one unambiguous accountable party at the work/mandate boundary where it is
needed; this is not a limit of one assignment for the whole Pal. A team can
fulfill that responsibility if integration ownership and conflict resolution
are explicit. Different threads may progress independently. Before shared
mutation, verify the applicable mandate, current work owner, scoped writer
ownership and operation state. Preserve operation IDs, reconcile uncertain
results and record handoff before continuing. Profile identity is not a lock.
Schema validation cannot prove absence of competing writers or duplicate work.

**Pals scale relationships. Agents scale execution.** Create another Pal when
a distinct relationship, perspective, standing responsibility or independent
judgment is useful. Throughput alone normally calls for additional executions.
Owner-facing Pals are flat peers unless an actual mandate says otherwise;
coordinator, assistant, architect and project coordinator describe functions.

## Independent PAL, personal PIOS and institutional EIOS

These are composition concepts, not claims of shipped products:

| Concept | Composition |
|---|---|
| Staff in a Box | Pals or reusable Pal definitions, skills, collaboration arrangements and execution capabilities |
| Entourage in a Box | Staff in a Box combined with PIOS |
| Business in a Box | Staff in a Box combined with EIOS |

PIOS supplies the individual's personal intelligence foundation. EIOS supplies
an institution's intelligence foundation. PAL does not require either. Liquid
Software is an enabling capability across all three. Neither product composition
nor a Pal's identity establishes authority, deployment location or access.
Staff, entourages and businesses may engage independently operating Pals without
owning, hosting or directly executing them. A staff blueprint can describe desired
perspectives, collaboration defaults and references to reusable definitions or
existing Pals. Instantiating a new member, recruiting an established Pal and
engaging an independent specialist are different actions; a blueprint grants no
mandate or confidential access. Collaboration descriptions can start as ordinary
Markdown rather than another required schema.

A **team** is a live group: people and Pals organized around a purpose, with
dated membership. A **team package** is the reusable description from which a
team is adopted: a description, roles as blueprints, skills, workflows and
templates, with a manifest when it is passed on. The
[team package](team-package-v0.1.md) document defines the package and its
adoption. [Passing on a package](passing-on-a-package-v0.1.md) covers the
origin and rights statements that travel with skills, the check for names and
sensitive content, and the manifest. The [workflow definition](workflow-definition-v0.1.md)
document defines how a process is written down. Together they are the concrete
form of Staff in a Box.
[Entourage in a Box](entourage-in-a-box-v0.1.md) describes the composition for
a person; the composition for an entity is described with the entity
information system it uses.

## Connection to Independent Agents, Free Agents and PAIX

The earlier Independent Agents / Free-Agent Holster concept separates a durable,
contactable collaborator from replaceable internal logic and imagines work across
platform and organization boundaries. PAL supplies a lightweight identity and
definition abstraction for that direction. A Holster can be one runtime serving
a Pal, not a required PAL component.

| Concept | Complementary contribution |
|---|---|
| PAL | Portable identity, definition and continuity |
| Skills | Reusable methods and capabilities, subject to availability and rights |
| PAIX | Independent communication and collaboration across boundaries |
| PIOS | Personal intelligence and context |
| EIOS | Institutional intelligence and context |
| Liquid Software | Adaptable software and tools |

PAIX's Human & Agent Interoperability guidance describes an email-native contact
and fallback path, with policy-controlled negotiation of richer channels. PAL
does not require PAIX, a public email address, a directory or a communication
server. A PAIX address is a scoped contact binding that can change while `pal_id`
persists. Discovery does not confer identity proof, access or permission to send.
The related Holster descriptions are architectural sources, not evidence that a
PAL runtime or a negotiated connection is deployed.

The original Holster's proposed minimal requester-data retention is one deployment
policy, not a universal rule to erase a Pal's permitted continuity. Retain or
release each source under its actual governing policy. PAL also does not adopt
Holster-specific CRM, reputation, hosting or payment machinery as requirements.
An independent Pal can hold authorized relationships with zero, one or several
PIOS/EIOS environments without becoming a different identity for each.

Primary references for this lineage are the
[Free-Agent Holster concept](https://github.com/privateaiexchange/paix-examples/blob/main/Independent-Agents.md),
[PAIX Human & Agent Interoperability guidance](https://github.com/privateaiexchange/paix-spec/blob/main/docs/Human_Agent_Interoperability.md)
and [Agent Skills format](https://agentskills.io/specification). Their conventions
inform this proposal; `PAL.md` is not part of the existing Agent Skills standard.

In PIOS, reuse identity/provenance, My System profile information, life-domain
relevance, instructions, work, Updates and History. Private, privately shared and
public concern outward information visibility; soft relevance boundaries do not
invent departmental silos. Actual access, disclosure, spending and source rights
remain hard boundaries. In EIOS, apply the institution's existing record ownership,
mandates, separation requirements and governance. Shared meaning need not require
identical grants or owner relationships.

Personal goals, desired results, progress measures and review are the same
underlying concepts often called objectives, key results and KPIs in business.
Use the vocabulary appropriate to the context and reference the same authoritative
goal/measure records. Do not create competing performance frameworks or treat a
small set of measures as an exhaustive definition of value.

## Portability and continuity

“When I leave, I'll take my Pals with me” describes the intended human freedom,
subject to actual control and information rights. Identity continuity is broader
than permission to copy every associated byte.

| Information | Portable treatment |
|---|---|
| Identity, name and permitted definition | Preserve identity; transfer or reference the authorized definition revision |
| Blueprint and skill resources | Preserve source/version/licence references; include bytes only if redistribution is allowed |
| Relationships and mandates | Preserve permissible provenance; re-establish destination authority rather than inherit grants |
| Threads | Preserve identity for continuing conversations; move content only to entitled participants and environments |
| Permitted history and experience | Retain original actors and source provenance; disclose only the authorized subset |
| Confidential ecosystem information | Remain with its source owner; authorized references or redacted continuity only |
| Credentials and runtime/session state | Stay under their separate custody, retention and recovery contracts |

A migration package can be as simple as a definition plus a manifest of permitted
references. It is not required for ordinary Pal use. It can explicitly record
included content, authorized references, unavailable or excluded material and
pending work, without leaking the excluded material's titles or metadata. A
filtered destination view preserves the original thread ID and coverage where
authorized; a genuinely new cross-audience conversation has a new thread ID.
Do not promise a full historical transcript or working session restoration from
the portable definition alone.

Enduring value resides in the Pal's definition, relationships, instructions,
commitments, work history and references to governed knowledge. Export or handoff
can preserve that information without freezing every past runtime forever.
Preserve authoritative source references, revisions, historical attribution,
unknown coverage and any pending-operation state required for safe continuation.
A portable definition is not proof that referenced content is retrievable or
that session restoration has been tested. Retention/deletion follows the existing
source policy; replaceable machinery does not authorize deleting evidence.

Reuse existing History and source records. Do not start a second accumulating
Pal biography, copied knowledge store or independent memory authority. Historical
work can be associated later through provenance-linked stewardship/relevance
records; that does not rewrite who performed it. Reported, read/acknowledged and
decided remain distinct. Fresh executions consult current mandates and source
work as well as the latest coverage-aware summaries.

## Executions: binding, identification and own work

A technical execution represents a Pal only through an explicit binding. Names,
folders, tab labels, hosts, providers and model choices never establish identity.

| Element | What it records |
|---|---|
| Execution binding | `pal_ref` ↔ execution (session namespace, native session, host label), its assignment or scope, and since when. Held by the definition authority or an existing execution record |
| Definition delivery | One exact definition revision (identity, revision, content hash) supplied at launch or per operation through the environment's supported configuration |
| Receipt | Which revision and hash the execution actually received. Delivered is not the same as followed; observed adherence is recorded separately |
| Attribution | Outputs, messages and work carry `pal_ref` and `execution_id`. Relayed work also names its actual origin: the Pal, execution, thread or scheduled job that started it |

- **Precedence.** Governing instructions and hard constraints come first, then
  mandates and grants, then the definition. A definition never grants access.
- **Edits are not hot-swapped** into a running native session. A new revision
  reaches the next operation, the next launch or resume, or an explicit logged
  update that names the new revision.
- **Resume re-delivers.** A resumed or restored session receives the current
  revision again and records a new receipt; its earlier conversation keeps its
  original provenance.
- **Helpers act on behalf.** Sub-agents and workers started by a Pal's execution
  carry its `pal_ref` in attribution. They are not Pals.
- **No global copy.** Do not place an individual definition in machine-wide or
  tool-wide instructions, and do not create a second editable copy. Delivery
  copies are generated, hash-checked and disposable.

### Opening identification

An execution started for a Pal opens by stating who it is and what it received,
so a wrong or missing binding is visible immediately.

- **New Pal, or its first execution:** name and role, definition revision and short
  hash, host or environment, one line of purpose, and the scope of this session.
- **Existing Pal in a new thread or on another host:** one header line such as
  `Rowan › Interview plan · host-b · rev 4 (3f2a9c1)`, followed by one line about
  the Pal's related active work.
- **No binding or no revision received:** say so and act only as a technical
  execution. Never present the session as the Pal.

The identification is a display and a receipt, not an authorization.

### A short role title after the name

When a person works with several Pals, a first name alone takes time to learn.
An environment can show one short role title after the name wherever the name is
displayed: `Rowan - Research`, `Mira - EA`, `Tom - Ops`.

- **What it is for:** recognising a Pal at a glance and remembering who does what.
  It matters most in the first weeks and whenever a new Pal joins.
- **How to choose it:** the shortest commonly known word or acronym that says
  accurately what the Pal does. One word or one acronym, so it fits in a tab, a
  group name and a header line.
- **The pattern is flexible.** The titles need not share a form. `Ops`, `Infra`,
  `EA`, `Films` and `Finance` can stand side by side. Weigh length against how
  descriptive and accurate the word is, one Pal at a time; a familiar acronym
  beats a longer exact title, and a plain word beats an acronym few people know.
- **Where it shows:** group and tab names, team pages and menus, and the opening
  header line: `Rowan - Research › Interview plan · host-b · rev 4 (3f2a9c1)`.
- **What it is not:** it is not part of the name and not an identity key. The Pal
  is still addressed and written about by first name. The title is display only:
  it grants nothing, it can change when the role changes, and the Pal ID stays the
  same. A tool that finds a Pal by a displayed label should match the name at
  its start, so adding or changing the title does not break it.

This is a display convention, kept wherever the environment keeps its list of
Pals. It adds no required field to the Pal definition.

### Own work across threads and hosts

An execution treats the same Pal's other threads, assignments and open
commitments as its own work.

- At start it reads a compact snapshot from the authority: thread name, status,
  host, writer and latest outcome, a few items, newest first.
- It may reference and build on that work. It writes only within its own thread
  or assignment's write scope and coordinates other items through the thread
  that owns them. Each work item keeps one writer; nothing is duplicated or replayed.
- Before acting on another thread's item it re-checks that item's current state.
- Other Pals' work stays theirs; shared work goes through an explicit assignment.

### Reference environment: Herdr

[Herdr](https://herdr.dev) is a persistent terminal workspace for agent sessions
across several machines. It is a useful reference because it already separates
presentation from execution:

| Herdr element | PAL meaning |
|---|---|
| Workspace or named group | Presentation of one Pal: a label, not its identity |
| Tab | Presentation of one thread; renaming, pinning or closing it does not change `thread_id` |
| Pane running an agent | Host of one native execution, bound through a namespaced reference (installation, workspace, tab, pane) |
| Saved machine | Host label of the execution |

Two delivery patterns fit:

1. **Launcher.** A small wrapper resolves the binding and the current definition
   revision, starts the agent CLI with its supported option for appending
   instructions from a file, exports the Pal identity, revision and hash to the
   session environment, and records the receipt. Resume goes through the same wrapper.
2. **App client.** A tab acts as a conversation client of an application backend
   that already delivers the definition per operation; the native execution stays
   in its own pane.

Where the owner keeps a [unified communication history](unified-communication-history-v0.1.md),
the same elements are views and clients of it: the group presents a Pal's
participant view, a tab presents that Pal's participation in one channel or
thread, and a pane hosts an execution that is referenced from the messages it
produced. What the human or another Pal writes to the Pal, and what the Pal
answers, are messages in the history; the rest of the pane's output is a
working record.
The terminal session keeps its own log and identifiers and is connected
through bindings. A workspace must be replaceable without loss of the
history. Where the owner's history is kept is the owner's choice; the
workspace is then one of its clients.

See the [Herdr example](examples/herdr/README.md) and the
[execution-binding example](examples/pal-execution-binding-v0.1.json). Herdr is a
reference, not a requirement; any environment with namespaced sessions and a
supported way to add instructions can follow the same pattern.

### The Pal's home: one definition, tied to no app

Added 19 December 2026, from first use.

A Pal is not tied to any single application. A messaging app, a terminal
multiplexer tab, a voice call, an email thread or a coding session is a
**surface**: one way of reaching the Pal, bound to it by a recorded binding.
The definition itself lives in the Pal's own **home**, a place that belongs to
no tool:

- **`PAL.md`**: the one authoritative definition, with the Pal ID and revision.
  A surface receives a delivered copy of one exact revision and never holds an
  editable one. If a definition began inside an application, it moves to the
  home by an explicit handover that keeps the Pal ID and the revision history.
- **Bindings and receipts:** which executions and surfaces represent the Pal,
  and which revision each received.
- **Current active work:** a short list the Pal keeps true: what, state, next
  step, for whom, since when. It is handed to every new execution.
- **Lessons:** working lessons in tiers, with evidence (see
  [Working practices](working-practices-from-first-implementations-v0.1.md)).
- **The Pal's own view by period:** its maintained perspective on the one
  history ([Unified communication history](unified-communication-history-v0.1.md)).
- **Memory:** see below.

The home can be a folder, a record set in PIOS or EIOS, or anything else that
is not owned by one surface. It should be under version control or keep its
own revision history.

### Memory belongs to the Pal

A tool usually keeps its own memory per installation or per folder, and loads
it silently. A Pal that works on two machines or in two tools then has two
memories, and a new execution may load a memory that is not the Pal's at all.
So the Pal's durable memory lives in its home, and whatever starts an
execution hands over the Pal's own memory index and says where new memories
are saved. A tool's own memory folder may hold a pointer, never a second
master. Group the index by where an entry applies (everywhere, one machine,
one piece of work) so that a memory about one machine is not applied on
another.

### One Pal, many threads: how a Pal speaks of itself

A Pal is one identity with several threads. Left to itself, an execution
describes the Pal's other threads as colleagues ("handed to General", "the
other thread reports it is done"). That is wrong about what happened and hides
a risk: the Pal treats its own earlier work as someone else's finished work.

- The Pal says "in my General thread I did", "I moved it to my other thread",
  "my memory", "my home".
- Work done in another of its threads is its own work, to be looked at with
  fresh eyes before it is called done.
- State this where identity is read: in the definition and in the first lines
  delivered to every execution. A correction made in one conversation does not
  reach the next one.

### Joining: an existing session becomes a thread

Besides being launched or resumed, an execution that already has its own
conversation can become one of the Pal's threads at the owner's request. It
reads the definition, memory index, lessons and active work from the home;
records a binding and a receipt with the mode `joined` (the definition was
read, not injected; delivered is still not the same as followed); names the
thread by its topic; and folds in what it holds: a provenance row, its open
items, real lessons with evidence, short period notes and durable knowledge.
Its earlier work keeps its own provenance and is not relabelled as the Pal's
past. Nothing that belongs to another owner is copied into the home. At its
next restart it comes up through the ordinary launch.

The steps, the prompts to paste and what first use taught are in
[PAL adoption practices](pal-adoption-practices-v0.1.md), together with handing
over a thread or a whole Pal to another Pal and collecting earlier conversations
into the history.

### How a Pal executes: thinking, doing, managing helpers

A Pal can work in three ways. They are properties of an execution or an
assignment, not three kinds of Pal; the same Pal may work in any of them, and
a surface may offer only some.

| Way of working | What it is |
|---|---|
| Thinking | Conversing and reasoning without tools: advising, shaping, reviewing what is put in front of it. |
| Doing | Working with tools on the material itself. |
| Managing helpers | Delegating bounded pieces to technical helpers (sub-agents, worker sessions) and bringing the results together. |

Rules for helpers:

- **Capacity, not identity.** A helper carries the Pal's `pal_ref` in
  attribution, receives only what its task needs, and is never a Pal. It does
  not hold the definition as its own and does not speak as the Pal to the
  owner.
- **Completion needs the helper's own result.** A delegated piece is done when
  the structured delegation and that helper's completion match. The
  coordinating execution's closing words are not proof that a delegated task
  finished.
- **The Pal answers for it.** What a helper produced is the Pal's work. The
  Pal looks at the result itself with fresh eyes before reporting it.
- **Not in the history.** Exchanges with helpers are working records, because
  a helper is execution inside the Pal and not another identity (see
  [Messages between lasting identities](#messages-between-lasting-identities)).
  The Pal's message about the outcome is what enters the communication history.
- **Bounds.** A helper cannot widen what the Pal may do. Its model, effort and
  cost are conditions of that execution, stated by the Pal when they matter.
- **A helper for independence is not independent.** A review that must be
  independent is done by a different Pal or person, not by a helper of the
  one who did the work.

## Compatibility and implementation boundary

| Earlier field | PAL representation | Treatment |
|---|---|---|
| `agent_id`, `identity.stable_id`, proposed `counterpart_id` | `pal_id` | Preserve adopted identity value; do not confuse a native agent ID with it |
| `presentation.display_name`, `identity.display_name` | `pal_name` | Preserve readable name; clarify acceptance separately if relevant |
| Thread `agent_ref` / proposed `counterpart_ref` | `pal_ref` | Same qualified reference value; an adopted unqualified identity uses the explicit scoped legacy reference |
| Profile `default_thread_ref` / `interaction.default_thread_ref` | `pal_default_thread_id` | Same pointer value; no duplicate pointer |
| Thread `title` | `thread_name` | Same text initially; native app title untouched |
| `active_assignment_ref`, embedded `accountability` | Separate assignment records linked by `pal_ref` | Preserve each assignment ID and scope; permit additional assignments |
| Embedded runtime, session, skill-use and sync observations | Execution/evidence/source records | Keep source attribution; generate readable profile views |
| Native `agent_id`, `member_id`, `threadId`, `session_id`, `tab_id` | Original field inside namespaced bindings | No blanket search/replace or renumbering |

The [legacy compatibility contract](pal-legacy-identity-compatibility-v0.1.md)
supplies a versioned schema, complete synthetic fixture and offline reference
adapter for already adopted unqualified IDs. It retains the literal identity,
every original source field, assignment IDs and native bindings, using a scoped
reference instead of silently changing an ID or weakening ordinary PAL IDs.
It is a derived read-only view of the existing authority, not another master.

Read legacy versions with an explicit versioned adapter. Unknown fields and
unmapped evidence must be retained or reported, not silently discarded. When
an old writer only supports one assignment, expose a scoped compatibility view
or refuse the unsupported write; do not collapse several active assignments
into one and claim equivalence. Do not maintain two independently editable
canonical formats. No operational migration is performed by these examples.

A small integration may store just the two Pal fields and attach `pal_ref` and
`thread_id` to its existing conversation/execution relationships. Add a default
pointer when General is used. Existing systems may supply the rest. No dedicated
PAL engine or comprehensive new record framework is required.

The [minimal JSON example](examples/pal-minimal-v0.1.json) and
[concurrent-assignment example](examples/pal-concurrent-v0.1.json) demonstrate
this boundary. The latter includes a research-focused Pal doing authorized
prototyping, two independent representations, and a separately delegated review.
Its supporting work/assignment/execution fields illustrate existing records;
they do not create mandatory additional PAL schemas.

Schema validity is only structural. Integration verification separately covers
stable identity resolution, authoritative source ownership, access/disclosure,
default-scope consistency, operation reconciliation and actual recoverability.
The synthetic fixtures and attribute review are design evidence, not live
adapter conformance or operational activation.

For an environment without `PAL.md` support, explicitly load the file as task
context and bind its identity to existing thread/execution records through the
environment's supported configuration. Do not assume filename discovery, install
scripts, change global instructions or issue credentials merely by importing it.
Its prose remains subordinate to current governing instructions and actual
mandates. Referenced sources retain their own authority; untrusted definitions
are not permission to execute embedded commands or follow arbitrary links.

**Skills define how. Pals define who. Threads provide continuity of work. Agents
provide execution capacity. Intelligence ecosystems provide context.**
