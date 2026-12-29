# Unified Communication History v0.1

Status: **draft for owner review; not adopted.** Concept by Valto Loikkanen,
December 2026. This model is independent of any application, provider, runtime
or storage technology. It can be used with [PAL](pal-v0.1.md) alone, with PIOS
for a person, or with an entity information system for an organization. It adds
no mandatory Core API, service or compatibility level.

**Draft amendment, 26 December 2026 (for owner review; not adopted):** messages
between Pals enter the history, each with its kind, and are shown by filter.
Until then this document left them out by default. Work inside one identity
stays out. See "What enters the history".

This is the foundation document of a small set. Read it first. Where another
document in the set restates a rule from here, this text governs.

**One history owner has one chronological history of human-facing communication.
Everything else is a view of it, or is linked to it.**

The **history owner** is a person or an entity: the one whose history it is.
For an entity the history owner is the entity itself; which people decide for
it is a matter for the entity's own governance, and this document does not
call them owners. Below, "owner" always means the history owner. The history
belongs to the history owner, not to an application, a Pal, a model provider
or a conversation. Tools come and go; the
history stays and everything grows from it.

## Why one history

Chat applications keep each conversation as a separate container that starts,
fills up and ends. Channel tools keep each channel as a separate, endless
container. A two-person messenger keeps one endless stream and offers no way to
set a topic apart.

For one owner none of the separations are real. The same owner is always
speaking, and whatever the topic, each message follows the previous one in
time. So the separations can be views rather than containers:

- one underlying chronological stream, as in a messenger;
- channels, as in a channel tool, applied as tags;
- one level of threads under a channel, applied as second-level tags.

Without any filter, the history shows exactly how the owner has communicated
over time.

```text
One history, in order:   M1   M2   M3   M4   M5   M6   M7
Channel tag:              -   #a   #a   #a   #b   #a   #a
Thread tag:               -    -  ##t  ##t    -    -  ##t

General      M1  M2  M3  M4  M5  M6  M7      everything, as it happened
#a               M2  M3  M4      M6  M7      one topic
##t                  M3  M4          M7      a thread; M3 is its anchor
#b                           M5              another topic
```

M7 belongs to the thread and is still the seventh message in General.

## Views

| View | What it shows |
|---|---|
| **General** | The whole history the viewer may see, in order. It is the main view, not a channel. "General" is its usual name; the name is not fixed. |
| **Channel** (`#name`) | Messages carrying that channel tag. Created and named by hand, when a topic deserves a place. |
| **Thread** (`##name`) | Messages carrying that thread tag. A thread belongs to one channel and starts from one existing message, its anchor. |
| **Participant** | Messages a given human or Pal sent or received, whatever the topic. |
| **Team, project, goal** | Messages explicitly associated with it. |
| **Combined** | The intersection of several of the above. |

Rules:

1. A channel is a first-level tag and a thread is a second-level tag. Neither
   is a message container. No third level is needed.
2. A thread records where it began. Its anchor is an existing message in the
   same channel, never a copy. Several threads may start from the same anchor.
   A thread view shows its anchor once, followed by the thread's messages.
3. A message keeps its place in General whatever views it also appears in.
4. Writing from inside a view applies that view's tags automatically. A
   message carries at most one channel tag and, within that channel, at most
   one thread tag. Changing a tag afterwards is an explicit act; the message
   and its place in the order stay the same. Who the message is addressed to
   is chosen separately: a topic does not decide the recipients.
5. Pinning, archiving and restoring change what is shown in navigation. They do
   not change the history. A new channel is how to get a fresh start.
6. Deletion is possible and is an explicit act, under the owner's retention
   rules. For a person it is expected to be rare.
7. Topic and participant filters are not access controls (see Boundaries).
8. Further kinds of tags may be added, especially for filtering. The ones
   named here are the working set that connects the history to other things
   an owner already has: topics, Pals and people, teams, projects and
   boundary rules. An added tag is a filter and never an access control; it
   changes nothing about the message or its place in the order.

## What enters the history

The history records **communication, not computation**.

| Material | Treatment |
|---|---|
| What a human wrote to another participant | In the history. |
| What a Pal communicated to a human: replies, proactive notices, reports | In the history, whether or not the human has read it. |
| Delivered documents and other artifacts | The delivery is in the history, with a reference to the artifact. |
| What one Pal sent to another Pal, or to itself from another of its threads | In the history, with its kind. Shown by filter, not in the default view. |
| Work inside one identity: helpers and sub-agents, drafts, tool calls, working context, session logs | Not in the history. Kept as separate working records, at their own level of detail, for as long as they are retained. |
| The sessions that produced a message | Referenced from the message, so retained evidence can be found. |

The test is whether the content passed between two lasting identities, each a
human or a Pal. A human's private notes, or instructions typed into a
technical tool that is not a participant, are not messages. Neither is
anything inside one identity's own work: helpers and sub-agents, tool calls
and a session's internal prompts are how that identity works, whatever they
are called.

Every message has a kind: human to Pal, Pal to human, between humans, Pal to
Pal, a Pal to itself from another of its threads, or automatic (sent by a
service, a routine or a timer, and never recorded as a person's words). Views
show the owner's own exchanges by default; messages between Pals are there by
filter, and any count or measure built on messages says which kinds it
counts. A message between Pals is never the owner's words and carries no
authority of its own, and it keeps the audience of the thread it came from.
[PAL](pal-v0.1.md#messages-between-lasting-identities) gives the rule in full,
with what first use showed.

Two points from first use. A message is recorded with what is actually known
about it: when the sender cannot be determined, the message says so, and the
sender is never filled in from the most likely participant. And a Pal's message
that was started by a schedule or another program, not in answer to something
a person had just written, is a **notice**. It is in the history like a reply
and is marked as a notice, so that a view can show or leave out notices without
losing replies.

One message may draw on several sessions, and one session may contribute to
several messages. A reference does not promise that the evidence is kept
forever; when it is gone, the reference says so truthfully. Working records are
comparable to a person's own thoughts and drafts: real, sometimes worth
consulting, and not part of what was said.

When the result of internal work is communicated to a human, that communication
is a new message linked to its sources. A status report or a summary of
completed work is one such message. The history therefore accumulates from
communication itself; separate work records, such as updates or outcomes,
connect to it and do not replace it.

## Connection points

A tool connects to the history at a small number of logical points. Keep the
set to what is needed.

| Connection point | What it identifies |
|---|---|
| **Owner scope** | Whose history this is: the history owner. |
| **Participant** | A human or a [Pal](pal-v0.1.md), by an identifier that exists outside any application or session. A session is never the participant. |
| **Message** | One communication event, with a stable identifier and its place in the order. The order is the one in which the history accepted the messages, whichever surface they came from; a message also keeps the time it occurred. |
| **Channel and thread** | The topic tags, each with its own identifier; a thread with its anchor. |
| **Reference** | A link from a message to something kept elsewhere: a session, an artifact, a work record, a decision record, a source message. |

Teams, projects, goals and roles attach through associations to these points;
they are not further containers.

A tool may keep its own records and its own identifiers: a terminal session
log, an application's conversation, a mailbox. That is expected, and it is what
lets a tool be replaced. What is required is a **binding**: a recorded mapping
between the tool's identifier and the connection point it corresponds to. The
tool's identifier is labelled with the tool it comes from, so identifiers from
different tools cannot be confused; where the mapping is stored is an
implementation choice. A tool's identifier is never itself the owner scope,
participant, message, channel or thread identifier. Those belong to the owner
and stay the same if the history moves to another home.

Bindings are what make three things possible: the same message is shown by
several tools and is still one message; a tool is removed and the history
remains; a new tool is attached to what already exists.

## Surfaces are clients

Any interface where communication happens, such as a chat application, a
terminal workspace, email or a voice call, is a surface. A surface shows views
of the history and writes new messages into it. It does not own a separate
authoritative history.

- A message is recorded once, however many surfaces show it.
- A response carries the tags and recipients that applied when the request
  was made, not those of whatever view happens to be open when the response
  is ready.
- A new technical session is never a reason to start a new history.

## Boundaries

For a person alone, access inside their own history needs no partitions, so
filtering is enough. As soon as there are several participants with different
standing, including several Pals, boundaries are needed. There are two kinds,
hard and soft; a third question, use, sits between them:

| Question | Meaning |
|---|---|
| **Access** (hard boundary) | May this participant obtain the original information at all? |
| **Use** | May it inform this task or purpose? |
| **Disclosure** (soft boundary) | What may be communicated, to whom, and in what form? |

Soft boundaries are how people ordinarily share: full knowledge, partial
telling. A conclusion without the detail; the detail without the name; an
aggregate; or asking first. Agents will in practice have broader access than
the people they serve, so breadth of access must never be read as permission to
disclose.

- Boundaries are recorded as references on messages and artifacts, alongside
  and independent of topic and participant tags. What a participant may see or
  say follows from the combination that applies.
- A boundary tag points to a rule. The system that serves the history applies
  the rules that the tags on an item point to; a label alone protects nothing.
- A message derived from restricted sources is a new communication with its own
  boundary references and a link to its sources. A summary is not less
  restricted merely because it is a summary. Removing a name does not by itself
  make something anonymous.
- A viewer who may not see a message is also not shown its existence through
  counts, search results, thread indicators or gaps, unless the owner's rules
  deliberately make its existence discoverable.
- Where a wrong disclosure would matter, do not rely on a Pal's judgement
  alone. Use a check that works independently of the Pal, or ask a human to
  approve.

## Time zoom and maintained perspectives

Filtering chooses a perspective. Zoom chooses how much detail it shows.

| Level | Typical content |
|---|---|
| Years | Direction, eras, milestones. |
| Months | Themes, material decisions, developments. |
| Weeks | Progress, commitments, open issues. |
| Days and hours | Discussion episodes and their outcomes. |
| Messages | The original communication. |
| Evidence | Referenced sessions and artifacts, where retained. |

Every higher level is derived from the messages and can be traced back to
them. A derived summary is never presented as an original communication. A
higher level may be built from lower-level summaries, and it keeps the
references needed to return to the original messages.

Any perspective can be produced afterwards, at any time. Keeping one
continuously up to date is a deliberate choice, guided by **permanence**:

| Perspective | Default |
|---|---|
| The owner (the person, or the entity) | Always maintained. |
| Each active Pal | Maintained from its own communication, including messages between it and other Pals, through the lens of its role. Paused when inactive. |
| Long-lived teams, products or functions | Maintained only where a distinct continuing purpose warrants it. |
| Projects and goals | For their lifetime, or on demand. |
| Individual humans inside an entity | On demand. A person's own lasting perspective belongs to that person's own history. |
| Channels, threads, participant pairs | On demand, unless deliberately promoted. |
| Pal-to-Pal and technical records | Not part of routine aggregation. |

A Pal is expected to outlast sessions and models, and in an entity it may
outlast the people it works with. Its role says what matters: the same message
about a launch is a spending limit to a finance role, an accepted scope to a
product role and a set of dependencies to a coordinating role. These are
different derived readings of one message, not separate copies of it.

The owner's perspective is produced independently. It is not a merge of the
Pals' summaries, which would count shared discussions several times and favour
the most active roles.

Preserve comprehensively; aggregate selectively.

## Portability and forks

The history, the identities and the references are what must be portable.
Views, indexes and summaries can be rebuilt.

A **filtered section** of a history is the unit for moving or forking part of
it: for example one channel, one team's communication, or one Pal's
human-facing history. A section taken out records where it came from (the
source owner scope, the filter used and the point in the order where it was
cut) and keeps its original message identifiers as references, so that the
relationship to the source stays traceable. It then grows as its own history
under its new owner scope.

Moving a section is subject to the boundaries above. Being able to carry a Pal
or a tool elsewhere gives no right to carry restricted information with it.

## Person and entity

The model is the same for both; what differs is who the owner is and how much
governance is needed.

| | Person | Entity |
|---|---|---|
| Owner | The individual | The entity |
| Participants | The person and their Pals | Many humans and Pals, with dated memberships and assignments |
| Boundaries | Mainly between Pals and towards the outside | Between participants, roles and teams as well |
| Always-maintained perspective | The person | The entity |

A person who takes part in an entity's communication is a participant there,
not its owner. The entity's history remains the entity's; the person's own
history may hold a permitted record of, or reference to, their participation.
A Pal that serves a person in an entity acts under the entity's mandate in that
context. It must not be given, and must not pass on, restricted information
across the two scopes in either direction without authority. A message in a
conversation between a person and an entity is recorded once, in the history
of the scope the conversation belongs to; the other side holds at most a
permitted record of, or reference to, it.

The packaging names in PAL apply: Staff in a Box combined with PIOS is
Entourage in a Box; combined with an entity information system it is Business
in a Box.

## Relation to other documents

- **[PAL](pal-v0.1.md)** supplies the participant identities for Pals. A Pal's
  thread, as PAL uses the word, corresponds here to that Pal's participation in
  a channel or thread; the thread identifier and its bindings stay with PAL.
  A Pal's default thread, its General, corresponds to that Pal's participant
  view.
- **[Agent Thread](agent-thread-v0.1.md)** describes one logical conversation
  shown on several surfaces. This document places such conversations in one
  history. Its section "In a unified communication history" gives the mapping,
  including the two scopes of "General".
- **[Team package](team-package-v0.1.md)**,
  **[Workflow definition](workflow-definition-v0.1.md)** and
  **[Passing on a package](passing-on-a-package-v0.1.md)** describe how a group
  of people and Pals is composed, adopted and works, and how its reusable
  description travels. A team has no history of
  its own; its communication is part of its owner's.
- **[Entourage in a Box](entourage-in-a-box-v0.1.md)** shows the model at work
  for a person. Business in a Box, published with the entity information
  system it uses, does the same for an entity.
- Work records such as tasks, updates, outcomes and decisions keep their own
  homes and link to the messages that communicated them.

## Conformance questions

A deployment can be checked against the model by asking:

1. Is there exactly one history per owner scope, and does General show it in
   true order?
2. Do channels and threads select messages rather than contain them? Does each
   thread have an anchor that is an existing message?
3. Are participants identified independently of applications and sessions?
4. Does only communication between lasting identities enter the history, each
   message with its kind, with sessions referenced rather than embedded and
   the work inside one identity left out? Does the default view show the
   owner's own exchanges, with messages between Pals by filter?
5. Does each connected tool have bindings to the connection points, and can it
   be removed without loss of history?
6. Are access, use and disclosure decided separately, and does a derived
   message carry its own boundary references and sources?
7. Does a viewer without access learn nothing of a restricted message's
   existence, except where the owner's rules deliberately allow it?
8. Can any authorized perspective be produced afterwards, and are only the
   deliberately chosen ones maintained?
9. Can a filtered section be taken out with its origin recorded?

## Not specified here

Storage technology, schemas, programming interfaces, retention periods, the
concrete form of boundary rules, how messages may be edited or corrected, how
spoken communication is turned into messages, and the visual design of an
interface. These are implementation choices for each deployment.

## In an interface

The model needs little from an interface, and any surface can follow it:

- **General** is always reachable and shows everything in order.
- A list of **channels**, made and named by the owner; choosing one shows its
  messages, with its threads marked where they begin.
- Choosing a **thread** shows its anchor and then its messages.
- A list of **participants**; choosing one shows everything exchanged with
  that human or Pal.
- Writing in a view tags the new message with that view; the composer shows
  where the message will go and to whom.
- **Pin** and **archive** tidy the lists. They never remove messages.
- A **zoom** control moves between messages, days, weeks, months and years for
  whatever view is open.

## Origin of this document

The model is Valto Loikkanen's: one history for one owner; channels and
threads as tags with thread anchors, and further tags for filtering; General; Pals identified outside any
software; only human-visible communication captured, with sessions linked;
hard and soft boundaries; time zoom; aggregation prioritised by permanence,
with each Pal aggregating through its role; teams as a dimension.

Elaborations added while writing it down: "use" as a question between access
and disclosure; connection points and bindings as the named way tools attach;
surfaces as clients; non-revelation of restricted messages; the owner's
perspective being produced independently of the Pals'; filtered sections as
the unit for moving or forking; and the conformance questions.
