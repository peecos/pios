# PAL adoption practices v0.1: joining, handing over, collecting earlier history

Status: **draft companion to [PAL](pal-v0.1.md), from first use.** Informative, not normative. It adds no field, identifier or requirement.

Most people do not start with Pals. They start with technical sessions: a coding agent in one terminal tab, another in a second tab, each with its own conversation and its own memory. PAL describes where that leads: lasting identities with one home each, working across several threads. This document describes the three moves that get an existing set-up there and keep it in order afterwards:

1. **Joining:** a session that already exists becomes one of a Pal's threads.
2. **Handing over:** the whole responsibility for a thread, or for all of a Pal's work, moves to another Pal.
3. **Collecting earlier history:** conversations from before the Pals existed are brought into the one communication history and mapped to threads and Pals.

What has been used, and what has not, at the time of writing (December 2026):

| Practice | State |
|---|---|
| Joining, fresh session continuing a thread | Used several times |
| Joining, existing session becoming a thread | Used several times, in two different coding tools |
| Handing over | Written from the other two; not yet used. Expect corrections |
| Collecting earlier history | Run once as a one-week sample; the owner's review and the merge are not yet done |

## Keep each practice as a skill, not only as a document

Each of these is a procedure that an agent carries out, usually started by a short prompt from the owner. Keep each as a **skill**: a file the agent loads at the moment it does the work, with

- a description that says when to use it and when not to;
- the exact prompts to paste;
- the steps, in order, and a check to run afterwards;
- a version number and a change list, with one master copy under version control.

A document describes; a skill is what is actually followed. When a real use shows a gap, the skill is corrected and its version raised, so the next use starts from the corrected procedure. Every example below came from such a correction.

## 1. Joining: a session becomes one of a Pal's threads

A session becomes a thread by a recorded joining, never by a label. There are two cases.

| Case | What it is |
|---|---|
| A. Existing session | A session that already has its own conversation keeps it and becomes a thread |
| B. Fresh session | A thread already exists; its session is replaced by a new one (full, slow, or moving to another tool or machine) |

### What the joining session does

1. **Reads who it is becoming** from the Pal's home: the definition (noting revision and hash), the memory index, the lessons, the current active work, the newest period notes.
2. **Names the thread** by its topic in a few words. The default thread (General) is already taken.
3. **Records** a binding and a receipt with the mode `joined`. A fresh session continuing a thread does not add a second binding: the earlier session is moved into the thread's list of earlier sessions with its dates.
4. **Takes its place.** Where a surface groups sessions (a terminal multiplexer with named groups, for example), the session moves under the Pal's group and its tab is named after the thread. Anything that referred to its old place is corrected.
5. **Sets up recording** into the communication history, and proves it by its own run: after the owner's next message, the answer is looked for in the history before anything is run by hand.
6. **Folds in what it holds** (case A only): a provenance row, its open items, real lessons with evidence, short period notes for days of meaningful work, durable knowledge. Its earlier work keeps its own provenance and is not relabelled as the Pal's past. Nothing that belongs to another owner or organization is copied in.
7. **Does the pick-up check** (case B): can it pick up the thread from the home alone, and what is missing? Every gap is a defect of the home, fixed there.
8. **Reports** to the owner: what was recorded, where it now sits, what was folded in, what could not be done, what needs a decision. It starts no other work.

### Prompt templates

Words in capitals are filled in before pasting.

Case A, an existing session:

```
You are being asked by OWNER to become one of PAL NAME's threads: the thread "THREAD NAME" (if this still reads THREAD NAME, name the thread yourself in a few words from your topic and tell me). PAL NAME is my Pal: one identity with several threads, tied to no app. You keep this conversation; what you did before keeps its own provenance and is not relabelled as PAL NAME's past.

The Pal's home is at HOME. Read the joining guide there and follow it. As part of joining: record the binding and the receipt; move this session under the Pal's group on this machine, named after the thread, unless you are in the middle of running work; set up recording into the communication history; fold in what this session holds that the Pal needs; commit the home.

Then tell me: what you recorded, where the session now sits, what you folded in, anything you could not do, and anything that needs my decision. Start no other work and change nothing else. The machine's own instructions and hard limits come first; the definition grants no access. Begin your reply with the Pal's identification line.
```

Case B, a fresh session continuing a thread:

```
You are being asked by OWNER to become one of PAL NAME's threads: the thread "THREAD NAME", continuing it in a fresh session. The session that held this thread until now (TOOL on MACHINE, session OLD SESSION) is being replaced because REASON; it stays open until you have picked up.

The Pal's home is at HOME. Read the joining guide there and follow it. Read where the thread stands from the communication history and from the end of the thread's decision record. Record yourself, take your place under the Pal's group, commit the home, then do the pick-up check and answer it honestly: can you pick up this thread from the home alone, and what is missing? List every gap. Start no other work. The machine's own instructions and hard limits come first; the definition grants no access. Begin your reply with the Pal's identification line.
```

### Learned in use

- **A prompt pasted with a placeholder left in is followed literally.** One session recorded itself as the thread "THREAD NAME". The template now tells the session what to do when the name is missing, and the skill tells the owner to fill it in.
- **The old session stays open until the new one has picked up.** The gaps the pick-up check finds can then still be answered from the old session, and are written into the home so the next restart does not meet them.
- **A recorder that was never proven does not record.** A hook that had run only in a test did nothing in the real session. Prove recording by the effect, in the real session.
- **Moving a session changes its address.** In the reference environment a pane gets a new identifier when it moves to another group, and the group it left is closed when empty. Whatever named the old address must be found and corrected.
- **After a joining, look at the result from another thread**, not only at the report: the place, the binding, the receipt, both messages in the history.

## 2. Handing over: responsibility moves to another Pal

**Handing over** means the whole responsibility for a thread, or for everything a Pal holds, moves to another Pal and stays there. It is different from **delegation** in [PAL](pal-v0.1.md), where one actor assigns scoped work to another and remains responsible, and from a restart, where the same Pal continues in a new session.

### Principles

1. **Responsibility moves; identity does not.** The receiving Pal stays itself. It does not take the giving Pal's name, voice, lessons or past.
2. **A Pal cannot hand over authority.** Access, keys, mandates and grants are the owner's to give. The handover lists what the work needs; the owner grants it to the receiving Pal and withdraws it from the giving one.
3. **What is not in the handover note, or in a record it points to, has not been handed over.**
4. **One holder at a time**, with a named moment at which responsibility moves.
5. **The owner decides it.**

### Steps for a thread

1. **The owner's word**, recorded: what moves, from whom to whom, from when, what stays.
2. **The giving Pal writes a handover note** for someone who was not there: purpose and scope; where the work stands; open items; promises made; decisions in force; cautions and limits, word for word; where things live; the access the work uses, by name only; everything that names the giving Pal or the thread (routines, timers, mail routing, rules, pages, other Pals' notes); who expects answers there; what is not known or not verified.
3. **The receiving Pal's pick-up check:** can it take this over from the note and the records alone, and what is missing? Gaps are fixed in the note, not in conversation, until there are none.
4. **The move, at the agreed moment:** open items leave one active-work list and enter the other, marked with where they came from; topic memory moves to the receiving Pal's home with a pointer left behind; the decision record stays one record; the giving Pal's thread binding is ended with a reference to the receiver, and the receiver's new thread names the thread it continues; the session and its place move to the receiving Pal; every place that named the giving Pal is changed and proven by its own run; the owner grants and withdraws access.
5. **Both Pals tell the owner**, one message each: the giver that it no longer holds the work, the receiver that it has it and what its first step is. Others who used the thread are told where to write.
6. **Overlap, then close.** The giver stays reachable until the receiver has finished its first real piece of work in the thread, then parks its side with a pointer.

**Lessons do not move.** They are a Pal's own practice. The giving Pal may point out the ones that matter; the receiving Pal adopts any by its own judgement.

### A whole Pal

When all of a Pal's work goes to another Pal: hand over each thread as above; hand over the standing duties that belong to no thread (routines, checks, mail it answers, pages it keeps, roles it holds in other Pals' rules); list all its access for the owner so that nothing stays active that nobody holds; set the giving Pal's status to parked or retired while keeping its definition, home, history and Pal ID, which is never reused; say in its profile who continues its work; tell everyone who addressed it by name.

### Prompt templates

To the giving Pal, in the thread that is handed over:

```
OWNER has decided: the thread "THREAD NAME" moves from you to PAL NAME, with the whole responsibility, from DATE. Write the handover note in your home, commit it, and tell me where it is and what in it is not verified. Do not move anything yet. Cautions and limits go into the note word for word.
```

To the receiving Pal:

```
OWNER has decided: you take over the thread "THREAD NAME" from PAL NAME, with the whole responsibility, from DATE. Read the handover note at PATH and the records it points to. Do the pick-up check and list every gap. Take nothing over yet and ask for no access yet; tell me what access the work needs and I decide it.
```

## 3. Collecting earlier history

The [unified communication history](unified-communication-history-v0.1.md) starts being written when recording starts. What was said before, and in sessions without a recorder, is in each tool's own session logs. Bringing it in is worth doing once Pals exist: their period views, lessons and the owner's own record can then reach back before the day they were set up.

### Principles

1. **Stage first; merge on the owner's word.** The live history is written only at the merge.
2. **Sources are read, never written.**
3. **Mechanical work and judgement are kept apart.** Extraction and counting are scripts that give the same result on every run. Mapping messages to threads and Pals is judgement, and every such line is marked as an unconfirmed inference until the owner confirms it.
4. **What is left out is counted and classed**, so the owner can see what the rule excluded.
5. **Checked by someone who did not do it, with their own script.**
6. **One period on one machine first**, looked at by the owner, before the next.

### Steps

1. **Inventory the sources** per machine and tool, and class every session file. Most are not conversations: in the first sample, 121 of 136 session files of one tool in one week were machine runs (automatic reviewer runs, helpers started by another session, other applications' own sessions).
2. **Extract mechanically into staging:** the owner's messages, the final answer to each, and notices, each with its source file and line, time, a hash of the text and a unique identifier. A second run adds nothing. Left out and counted: prompts written by other agents and the answers to them, timer and program prompts, tool activity, drafts. Where the other side was a Pal, its message and the answer are kept and marked Pal to Pal, never counted as the owner's (see [Messages between lasting identities](pal-v0.1.md#messages-between-lasting-identities)). Search the staged text for keys and passwords before anyone reads further.
3. **Map per message, not per session**, because topics interleave inside one session: a proposed thread and, where it fits, a Pal, each marked as unconfirmed.
4. **Check with fresh eyes:** recount; open every staged line at its source; a dry second run adds nothing; read the opening of what was left out and of what was kept; every mapped message is in exactly one thread; say what was not checked.
5. **One review page** for the owner: the numbers, coverage per day, the proposed threads with their messages, what was left out and why, what is not right or not verified.
6. **The owner's look:** confirm or change the threads and Pals; answer the questions the mapping raised.
7. **Merge and extend:** each merged line is marked as backfilled with its source; the Pals' period views for those days are then written from it. Extend to the rest of the period, then earlier periods, then the next machine. Some tools age their logs out: take the oldest first where it would otherwise be lost.

### Learned in the first sample

- **The rule that tells the owner's text from an agent's has to be re-read for every new period and machine.** A list of typical openings worked for one week and will miss cases elsewhere. Small traps: a shell command typed into a session, the same sentence pasted into several sessions within a minute, task notifications.
- **The owner's words often arrive second-hand**, relayed by another agent or inside a voice or application envelope. By the plain rule they are left out, which under-represents the owner on days worked through other agents. Whether they enter the history, marked as relayed, is the owner's decision. A relay by a Pal is in any case that Pal's message, of the kind Pal to Pal: it carries the owner's word only as far as it quotes the owner and the passing-on is verified.
- **Working evenings cross midnight**, so a day cut at midnight splits them. Say which time zone and day edge is used.
- **Run the judgement step as a bounded run that reports its cost.** A mapping done inside a long conversation gave no cost figure.
- **Which Pals a thread belongs to can be a question of ownership**, for example work for an organization done in the owner's own sessions. The mapper proposes; the owner decides.

## Relation to other documents

- [PAL](pal-v0.1.md): the Pal's home, bindings and receipts, joining, threads and delegation.
- [Working practices from first implementations](working-practices-from-first-implementations-v0.1.md): active work, period views, lessons, restarting a thread's session, changing a running environment.
- [Unified communication history](unified-communication-history-v0.1.md): what enters the history and how it is viewed.
