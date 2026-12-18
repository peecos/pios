# Entourage in a Box v0.1

Status: **draft for owner review; not adopted.** Concept by Valto Loikkanen,
December 2026. This is a composition concept, not a claim of a shipped product.
It adds no mandatory Core API, service or compatibility level.

**Entourage in a Box is one person, their PIOS, several persistent Pals and
one history.** The person is the centre: not a Pal, not an application and not
a provider. The person is the history owner. The Pals add distinct, lasting
working relationships, and what they say to the person lands in that one
history.

Entourage in a Box includes PIOS by definition. The history model itself also
works with PAL alone.

The rules are stated once, in the
[Unified Communication History](unified-communication-history-v0.1.md), and
that text governs. This document shows the model at work for a person and adds
only what is specific to a person.

## The three parts

| Part | What it contributes | Defined in |
|---|---|---|
| **PIOS** | The person's information, its ownership and the person's authority over it. | [PIOS 2.0](../README.md) |
| **PAL** | Pal identities that exist outside any software, the mandates each Pal acts under, reusable blueprints, and team packages. | [PAL v0.1](pal-v0.1.md), [Team package v0.1](team-package-v0.1.md) |
| **Unified communication history** | One timeline of human-facing communication, views of it, and the connection points where tools attach. | [Unified Communication History v0.1](unified-communication-history-v0.1.md) |

In PAL's packaging names, Entourage in a Box is Staff in a Box combined with
PIOS.

## From one assistant to an entourage

One general assistant can do many tasks. A person may still want several
enduring relationships, because a relationship carries more than capability: a
perspective, a standing responsibility, a way of judging what matters.

Several relationships do not mean several lives: the same person is speaking
in each of them. So no Pal keeps its own separate copy of the person's
history, and no Pal becomes the place where the person's information lives.
The information stays in PIOS, a Pal's identity and definition stay in PAL,
and communication is recorded once.

A Pal's sense of the past is a reading of that one history through its role,
not a private archive. A conforming setup must ensure that adding, pausing or
retiring a Pal does not split or remove history.

## What stays and what is replaceable

| Stays | Replaceable or rebuildable |
|---|---|
| The individual, and their ownership of their personal information | Applications and other surfaces |
| Human and Pal identities | Models and providers |
| The history of human-facing communication | Technical sessions and working context |
| Mandates and authorized relationships, with their dates | Views, filters and summaries |

## How it works in use

The names and roles below are illustrative, not a required roster.

A person opens the main view, usually called **General**, and sees everything
they have said and been told, in order. They write to Rowan, a Pal who helps
them weigh evidence and decisions, about moving to another city next year.

The topic deserves a place, so they create a channel, `#move`, and continue
there. What they write in that view carries that one channel tag, and keeps
its place in General.

One of Rowan's replies in `#move` raises the question of schools. The person
starts a thread, `##schools`, from that reply. The reply is the thread's
anchor, in the same channel. Messages written in the thread carry the channel
tag and that one thread tag.

They invite a second Pal, Rue, into the thread, because Rue knows the local
history of the neighbourhoods being compared. The thread did not decide the
recipients; the person did.

Rowan needs figures and hands the collection to technical agents. Rowan and
Rue also exchange notes. By default none of that enters the history; it stays
in working records (see
[What enters the history](unified-communication-history-v0.1.md#what-enters-the-history)).
What enters is what Rowan then tells the person: a new message that references
the sessions behind it.

Some weeks later the person zooms out to the month. The move appears as one
theme among others, traceable back to the messages it came from.

Finally they ask Rowan for a retrospective of the move discussion. Rowan
produces it from the messages, through its current role and within what it may
use. The retrospective is itself a new message in the history.

## Boundaries for a person

The definitions of access, use and disclosure are in
[Boundaries](unified-communication-history-v0.1.md#boundaries). A person has
two directions to settle:

- **Between Pals.** Being one person's Pals does not give every Pal access to
  every part of that person's life. A Pal may have access for a purpose
  without licence to disclose what it learned to another Pal.
- **Towards the outside.** What a Pal may communicate to other people,
  organizations and services, to whom, and in what form.

For example, a Pal that knows the person's finances can tell another Pal that
a plan exceeds the budget without passing on the figures.

## Maintained perspectives

The person's perspective is always maintained. It is produced from the
messages themselves and not by merging the Pals' summaries. Each active Pal's
perspective is maintained through its role. Everything else follows
[Time zoom and maintained perspectives](unified-communication-history-v0.1.md#time-zoom-and-maintained-perspectives).

## Teams in a personal entourage

A person may group some Pals into a team for a continuing purpose, such as
their finances or one long project. A team is a live group with dated
membership. The reusable description that a team can be started from is a
[team package](team-package-v0.1.md). The team's communication remains in the
person's history, and membership does not by itself grant access.

The person remains the single history owner. Inviting other humans into a
shared scope needs explicit governance. It is not an implicit change of
ownership.

## Crossing into organizations

A personal Pal may assist the person in their organizational roles. There it
acts under the organization's mandate, and the organization's communication
belongs to the organization's history, not the person's.

The Pal's identity continues when the person changes employer or provider.
Its organizational permissions do not. The Pal must not be given, and must not
pass on, restricted information across the two scopes in either direction
without authority, and its host must keep to the same rule. Taking a Pal along
gives no right to take an organization's confidential information.

The composition for an entity, Business in a Box, is described with the entity
information system it uses (EIOS).

## Connecting tools

Surfaces and tools attach through bindings at the
[connection points](unified-communication-history-v0.1.md#connection-points)
of the history document. A conforming setup must ensure that a tool can be
replaced without loss of the history or the Pals. Moving or forking part of a
history is covered in
[Portability and forks](unified-communication-history-v0.1.md#portability-and-forks).

## Conformance questions

These concern the composition; the history document's own questions still
apply.

1. Is the person, and nothing else, the history owner and the authority over
   their information?
2. Can a Pal be added, paused or retired without creating, splitting or
   removing history?
3. Does each Pal act under an attributable mandate, and is a changed mandate
   kept with its dates?
4. Can a Pal hold access for a purpose while being prevented from disclosing
   the same information to another Pal?
5. Is the person's maintained perspective produced from the messages and not
   from the Pals' summaries?
6. When a Pal assists the person inside an organization, does anything cross
   between the two histories only with authority?

## Not specified here

Technology of any kind, how often perspectives are refreshed, the concrete
form of mandates, and any particular roster of Pals. A technical reference
case will be published separately.

PIOS today describes an owner-facing History built from selected events and
updates. In this model the history accumulates from communication, and updates
and outcomes are work records that messages link to. How the PIOS documents
are brought in line is a pending change to PIOS, not decided here.
