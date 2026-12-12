# Persistent Agent Profile v0.1

**Compatibility note — December 8, 2026:** [PAL (Portable Agent Layer)](pal-v0.1.md)
is the current terminology and simplified model for human-facing persistent
identities. A Pal requires only `pal_id` and `pal_name`; its profile is optional.
The schema on this page is the retained earlier representation, including its
single embedded accountability object. Its requirements are not PAL minimum
requirements. New PAL integrations use separate concurrent assignment records;
legacy writers need an explicit scoped adapter before handling that case.
Technical services and temporary workers may continue using agent terminology.
Already adopted unqualified IDs use the [versioned legacy compatibility view](pal-legacy-identity-compatibility-v0.1.md)
when represented in PAL. It preserves the entire source, including this earlier
embedded assignment and its native bindings; it does not reissue an ID.

Status: **draft, optional reference profile**. This companion clarifies
[PIOS agent architecture](../index.html#agents). It supplies a field model and
[JSON Schema](schemas/persistent-agent-profile-v0.1.schema.json), not a universal
agent protocol, mandatory Core capability, API/export field or compatibility
level. A conforming example record does not prove that its referenced agent,
grants, synchronization, skills or runtime capabilities exist.

The principles below clarify framework meaning. The field names, enums and JSON
layout are a proposed implementation choice. An implementation selecting this
reference format follows its structural constraints and declares any extensions;
other representations may preserve the same meaning. Existing source authority,
deployment boundaries and capability adoption status remain in force.

## Identity and related records

**Persistent agent** is the framework term for an owner-governed identity whose
purpose, commitments and continuity outlast a particular execution. **Named
Agent** is an optional presentation convention using a distinctive name and,
optionally, a persona. Background services and temporary technical workers do
not require human names or personalities.

| Record | Meaning and cardinality | Identity boundary |
|---|---|---|
| Persistent profile | One stable agent identity, with versioned definition and presentation | A rename, project change, provider change or new session does not create a new agent |
| Professional role | Reusable job function or expertise pattern, with purpose, responsibilities and expected outcomes | Many agents may share a role; one agent may cover several roles |
| Accountable assignment | Zero, one or many concurrent scoped assignments per Pal, each fulfilled by an execution or coordinated team | Mandates and work records resolve accountability; General and any coordinator are not mandatory execution gateways |
| Execution instance | Actual runtime, harness, host, provider/model and session, with observation time and assignment link | One persistent identity may have concurrent instances; a session may change assignments over time only through explicit, time-bounded attribution |
| Agent Thread | Continuing conversation with its own stable identity, work links and app/runtime references | One conversation may span several surfaces and sessions; its identity is separate from a tab, title or task |
| Work and operation | Task, project, deliverable or operation with its own identity and execution provenance | Project names organize work; they do not define persistent people-like identities |
| Presentation and interface | Optional name, persona, assets, interaction style and supported interfaces | Voice, a model name or a job title does not establish identity or authority |
| Outward representation | Disclosure identity and audience for an external interaction | Private owner-facing identity does not grant a public representative access to private context |

An owner may maintain several independently named personal-AI identities. A
primary assistant is optional; it need not mediate contact with other peers.
Names should be distinguishable in the owner's interface, while stable IDs
remain the identity key. Candidate names and generated persona suggestions
remain provisional until accepted. Aliases retain their provenance; merging,
splitting or replacing identities requires an explicit migration decision,
not an inference from similar names or work.

## Responsibilities and authority

The owner may interact with a flat roster. Coordinator, assistant, secretary,
architect and project-coordination roles convey function, not standing authority
over peers. A bounded execution tree is compatible with this model. Assignments
record who requested the work and what coordinating authority was delegated.
An agent's claim that the owner asked for something is not itself proof of a
mandate; retain its attributable instruction or authorization reference.

A coordinated team has one accountable party and explicit membership, scopes,
work ownership and writer assignments. The accountable party may be the team
as a governed unit if its coordination and conflict-resolution mechanism is
declared. Several runtime sessions do not create several independent owners of
the same position or resource. Coordination mechanisms remain implementation
choices; locks, grants and sole-writer rules still require runtime enforcement.

Horizontal responsibility crosses projects or domains, such as research, brand
or quality review. Vertical responsibility follows a bounded function or domain
through its outcomes. Both may be broad or specialized. These axes do not imply
rank. Design, research, commercial strategy, go-to-market, marketing, sales and
brand are valid profession or expertise patterns, not a universal staffing list.
Several roles can be combined initially. Distinct relationships, responsibilities,
independent judgment or perspective can justify another Pal; workload alone
normally calls for more technical execution capacity within the existing Pal.

Job profiles contribute purpose, responsibilities, deliverables, interfaces and
success measures. Professional profiles contribute expertise and source-linked
work portfolios. UX persona cards contribute optional interaction style and
recognition cues. None justifies invented credentials, biography, competence or
authority. Playful characterization must remain compatible with accuracy,
uncertainty, owner preferences and the current task.

No profile characteristic assigns an intelligence level or a skill ceiling.
Names, personalities, job titles, specialties and visibility describe identity,
responsibility and preferred interaction; they do not imply a stronger or weaker
model, fixed reasoning depth, or exclusive competence. Typical skills are useful
emphases and evidence links, not a limit on other permitted skills.

Actual capability depends on the model and configuration selected for each
execution, the available tools and skills, relevant context and execution
conditions. One persistent identity may use different models across tasks or
sessions, or change models during continuing work. Preserve the actual
provider/model and configuration provenance for each execution segment;
capability observations and outcome evidence retain that scope. Model
preferences are revisable routing defaults, not persona traits or fixed
capability tiers. Mandates, mode contracts and effective permissions remain
independent constraints on authorized action.

Persona characterization can reference the separate
[interaction-preference capability](capabilities/crds/configure-personal-ai-interaction-preferences.md)
for tone, verbosity and collaboration defaults. Editing a name or character
description does not silently revise those governed preferences.

## Independent state and classification axes

These values are the reference schema's vocabulary, not a universal role taxonomy.
Use scoped catalog references for professions, tools, skills and domains. Extend
with namespaced fields or a versioned mapping rather than silently redefining an
enum. Omitted optional information means unspecified, not false or zero.

| Axis / field | Reference values | Meaning |
|---|---|---|
| `adoption_state` | `recognized`, `adopted`, `retired` | Recognized profiles may be proposals. Adoption requires an attributable decision; retirement preserves identity and history |
| `operation_state` | `disabled`, `enabled`, `paused` | Configured availability, independent of whether a process is currently running |
| `runtime_observation.state` | `unknown`, `idle`, `running`, `degraded`, `stopped` | Timestamped observation with evidence, never inferred just from configuration |
| `presentation.name_state` | `proposed`, `accepted` | Acceptance of a display name is distinct from adoption of the full definition |
| `responsibility.orientation` | `horizontal`, `vertical`, `mixed`, `unspecified` | Scope across or within responsibilities; not hierarchy |
| `visibility` | `owner_facing`, `background`, `mixed` | Usual relationship to the owner; background work remains inspectable |
| `contact_pattern` | `frequent`, `on_demand`, `exception_only` | Expected interaction frequency, not technical availability |
| `lifespan` | `continuing`, `fixed_term` | Durable identity may have a planned end; ephemeral workers use execution records unless explicitly promoted |
| `interaction_modes` | `advisory`, `direct_execution`, `coordinated_execution` | Declared supported contracts; the active work mode and grants are determined per assignment |
| `interfaces` | `text`, `voice`, `visual`, `api` | Interface capabilities, independent of profession and mode |
| `deployment.system_role` | `pios_native`, `independent_consumer`, `unspecified` | Product/system membership, independent of the physical machine |
| History association `relation` | `context_relevance`, `portfolio_relevance`, `current_stewardship` | Retrospective linkage, never a replacement for actual executor provenance |
| History association `state` | `proposed`, `accepted`, `rejected`, `revoked` | Reversible association lifecycle with decision provenance |

The reference schema permits only adopted profiles to be enabled or paused.
An adopted profile records its adoption decision; retirement records its own
decision and disables configured operation. A fixed-term identity declares a
planned end time, without implying automatic completion or removal of work.
An enabled profile needs a current accountable-assignment reference. A stopped
runtime can coexist with an enabled definition, and a running runtime can be
observed after a pause or retirement request. Preserve that discrepancy and
reconcile it; do not overwrite observations to manufacture agreement. No
timestamp alone proves liveness, and `unknown` does not mean stopped.

The mode contracts separate conversation from action:

- `advisory`: read, research, reason and produce artifacts within the agreed
  scope. Choosing this mode does not authorize delegated execution or external
  actions on the owner's behalf.
- `direct_execution`: perform authorized work directly through permitted tools;
  effects retain their own grants, approvals and operation identities.
- `coordinated_execution`: delegate bounded execution under a recorded mandate,
  preserving responsibility for integration and results. Keeping the owner
  conversation responsive is a realization capability to verify, not a promise
  established by the label.

Application-specific thinker, direct-doer and manager-doer labels can map to
these contracts. Applications must declare their actual semantics; a similar
label does not establish equivalence. Voice can accompany any supported mode.

## Profile fields

The optional `default_thread_ref` links to the agent's default conversation,
initially titled **General**, under the [Agent Thread reference model](agent-thread-v0.1.md).
Each conversation-enabled agent/owner pair has one current default across its
applications. A proposal can omit this reference until the actual identity is
established. The adopting implementation verifies that the reference resolves
to a General thread for the same agent and owner; the profile schema alone
cannot verify that relationship. Other threads are found through their agent
and participant references, without maintaining a second thread inventory here.

The required reference core is `schema_version`, `agent_id`, `owner_ref`,
`revision`, `canonical_source_ref`, `purpose`, `adoption_state` and
`operation_state`. Adoption and enabled-operation conditions add requirements
as described above. The small core permits a recognized profile before runtime,
skill or portfolio evidence is available; it is not a production-readiness test.

| Field group | Optional content / references | Interpretation |
|---|---|---|
| Presentation | Display name, name state and decision, aliases, description, assets, personality/style | Persona is presentation; a new nickname is not a new ID |
| Responsibility | Role references, orientation, expertise references, duties, expected deliverables, collaboration references | Reusable job description; no project-based naming or implicit reporting line |
| Life domains | Multiple domain references | Use the [PIOS life-domain model](../index.html#life-domains) and personal glossary; do not require one agent per domain |
| Relationship | Visibility, contact pattern, intended lifespan | Owner-facing peers, persistent background agents and temporary execution are distinct |
| Interaction | Supported modes and interfaces | Actual execution rights remain scoped to the current mandate |
| Default conversation | `default_thread_ref` | Stable General thread reference, independent of app member, tab or native session IDs |
| Skills and tools | Skill reference, typical emphasis, evidence references, typical tool references | Availability and routing preference do not establish use, expertise or exclusive access |
| Deployment | System role, preferred location, assignment references, timestamped runtime observations and execution bindings | Preferences and declared support are separate from verified current state |
| Accountability | Current assignment, accountable party, mandate and scope references, team coordination, member responsibility and writer-assignment references | Required for enabled operation; policy and resource checks remain external |
| Governance | Relevant policy, effective-grant evidence, memory/source-scope and outward-identity-policy references | Reference current authority; never embed secrets or infer all-access from trust |
| Runtime documents | Kind, source and target references, version, sync state, evidence and observation time | Includes `AGENTS.md`, `agent.md`, `CLAUDE.md`, `memory.md`, skill/config files and deployment-specific instructions |
| Continuity | Governed History/Update references, per-source coverage cursors, open work, pending operations, acknowledgement evidence | Read the existing shared timeline and newer work; do not maintain a parallel accumulating biography |
| Work associations | Work/source references, relation, state, evidence, original execution reference and decision | Link historical work without changing who actually performed it |
| Outcomes | Goal/objective, target/key-result, measure/metric and evidence references; next review | Existing PIOS goals, targets and success measures; OKR/KPI are contextual business vocabulary for the same records |
| Provenance | Created/modified times, modifier, change reason, previous revision, adoption decision | Record definition changes without claiming they are deployed |
| Extensions | Namespaced implementation fields | Cannot override the base meanings or authorize effects |

The [minimal example](examples/persistent-agent-minimal-v0.1.json) is recognized
and disabled. The [populated synthetic example](examples/persistent-agent-populated-v0.1.json)
illustrates an adopted background peer, a coordinated assignment, two runtime
observations and a proposed historical association. All example identifiers,
names, hosts and references are fictional; neither example is an operational
record or an owner adoption. Their synthetic references deliberately do not
resolve to real systems.

## Goals, targets and success measures

Use PIOS's [functional flow](../index.html#functional-flow) and existing goals
and targets. General personal-use wording takes priority; business terminology
is an alternative presentation of the same meaning, not a parallel goal system.

| PIOS / personal wording | Business wording | Reference-format field |
|---|---|---|
| Goal or intended outcome | Objective | `outcomes.objective_refs` |
| Selected target or success criterion for a goal | Key result | `outcomes.key_result_refs` |
| Selected ongoing progress, quality or service measure | KPI | `outcomes.metric_refs` |
| Goal together with its selected targets/key results | OKR | The linked goal and target records above |

These are contextual equivalents. A metric is not automatically a KPI or key
result; an ongoing observation remains distinct from a target for a selected
period. Reviews, evidence, baselines and targets belong to the same underlying
records regardless of wording. Personal goals may use qualitative success
criteria where appropriate. Keep current field names and source identities;
changing display vocabulary does not create duplicate records or require a
schema migration. Outcome evidence must identify the actual work and execution
conditions; it is not a permanent intelligence score for a persona.

## Runtime and instruction-file continuity

An execution binding records the actual runtime ID, session ID, harness, host,
provider/model when known, accountable assignment, observation and evidence.
Do not fabricate unavailable session or model IDs. A session is not marked
currently active merely because its transcript or tab exists. Aggregate runtime
observations identify their coverage and freshness; a profile may link retained
historical sessions as well as current ones.

Profile and runtime records retain links to authoritative source instructions
and deployed copies, their revisions and synchronization status. A local
`AGENTS.md`, `CLAUDE.md` or `memory.md` file may be shared by many identities;
its filename does not identify a persistent agent or make it an exclusive memory
store. Existing [operating-document authority](operating-document-authority-and-recovery-v0.1.md)
governs adoption, editing, version history and rollback. Runtime instructions
cannot silently override their governing sources.

On handoff or concurrent operation, preserve assignment identity, work IDs,
pending operation IDs and actual execution responsibility. Reconcile unknown
outcomes through the existing operation or receipt before retrying. Rebinding
a profile does not imply cancellation, completion, migration or permission to
take over another writer's work.

## History and evidence

Continuity uses existing governed History and Updates plus source evidence.
Coverage cursors identify a specific source and position, not an unsupported
claim that every machine or session was reviewed. Instructions and memory keep
their declared authority; summaries are navigation and evidence, not new policy.
Reported completion and owner acknowledgement remain separate records.

Retrospective association can add relevance, stewardship or portfolio links to
a new profile. Preserve original actors, sessions, providers/models, times and
operation IDs in referenced execution records. Do not relabel old work as
performed by the new identity. Propose uncertain matches, retain decision
provenance and allow correction/revocation. Retiring or rejecting an association
does not delete its underlying work or original attribution.

Skill-use evidence distinguishes discovery, installation, availability, loading,
application and accepted outcomes. A statement mentioning a skill or reading its
instructions does not establish successful application. Rankings should state
the observation interval, machines/providers covered, evidence signal, unknown
coverage and deduplication method. Do not treat overlapping transcript mirrors,
copied skills or repeated summaries as distinct uses. An unobserved skill is not
necessarily unused; a high use count is not a quality score. Keep detailed
measurements in their governed evidence record and reference them from profiles.

## Trust, privacy and deployment

Personal agents may share relevant context under the owner's chosen trust
model. Professional expertise and life domains are soft relevance boundaries;
they need not impose departmental data silos. Hard source restrictions, actual
grants, provider processing/disclosure, audience rights, credentials, cost limits,
organizational duties and writer ownership remain enforceable boundaries.
Private, privately shared and public visibility remain independent of role.

Read this profile with [Circle context and disclosure](../index.html#circle-context-and-disclosure),
[controlled disclosure](integration-interoperability-and-governance-v0.1.md#controlled-disclosure-profile)
and [agent definition/runtime separation](integration-interoperability-and-governance-v0.1.md#15-agent-definition-runtime-memory-and-activity).
The complete profile, session references, private locations and work history may
themselves be sensitive. An owner-visible profile is not automatically public;
publish an authorized projection rather than exporting all fields by default.

PIOS-native versus independently useful agents retain the existing
[system and deployment boundaries](../index.html#system-core-and-deployment-boundaries).
Background visibility, persistent identity and a shared physical host do not
change product membership or imply unrestricted runtime access.

## Validation and adoption limits

The schema checks structure, enums and local state dependencies. A consumer must
also verify reference resolution, owner decisions, identity uniqueness, current
assignment membership, resource ownership, effective grants, timestamps and
source authority. These require operational evidence and cannot be proven by
JSON validation. It must reconcile conflicting observations and preserve unknowns.

The reference uses JSON Schema Draft 2020-12. Date-time `format` checking must be
enabled by validators that use formats only as annotations. Objects reject
unknown fields to catch mistakes; the `extensions` object admits namespaced
implementation fields. A new enum meaning needs a declared version or mapping,
not an undeclared value. Generic role/domain catalogs and cross-runtime identity
resolution, signatures, synchronized assignment enforcement and migration
protocols remain implementation work.

Recognize roles and candidate profiles first; adopt selected identities and
names through attributable owner decisions; bind actual assignments and verify
runtime behavior; then propose historical associations. This sequence is a
recommended adoption path, not activation performed by this document. Roster
size is an implementation decision to revisit using coverage, response time,
quality, cost and coordination evidence.

The existing draft CRDs for [agent definitions](capabilities/crds/maintain-agent-definition.md),
[runtime roles](capabilities/crds/assign-agent-runtime-role.md),
[personal-AI presentation](capabilities/crds/maintain-personal-ai-identity.md) and
[definition synchronization](capabilities/crds/synchronize-agent-definition-to-runtime.md)
retain their separate capability boundaries. This profile supplies design
detail; it does not upgrade their adoption or realization evidence.
