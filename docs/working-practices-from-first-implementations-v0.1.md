# Working practices from first implementations

DRAFT v0.1, 19 December 2026; section 11 and item 7 of section 7 added 20 December 2026. Companion to [PAL](pal-v0.1.md), [Unified communication history](unified-communication-history-v0.1.md) and [Team package](team-package-v0.1.md). Practices that proved useful when Pals and teams were first run for real, written so they can be used with any tools. Nothing here is a required capability, schema or lifecycle. The part on learning is the youngest and is marked as such.

## 1. A Pal keeps a short list of its current active work

Each Pal keeps one short list of what it is actively working on: what it is, its state (doing, waiting for someone or something, paused), the next step, who asked, since when, and where the work lives.

- The list is shown with the Pal's profile and is given to every new execution when it starts, so a new session knows what is open.
- It is not part of the Pal's definition. The definition is stable and changes by revision; the list changes daily.
- It is not a second task system. Finished work leaves the list, because it lives in the work's own record.
- Read across all Pals, the lists show at once what is blocked and on whom.

## 2. Each Pal keeps its own view of the one history, by period

The communication history is one. A Pal's own view is a maintained perspective on it ([Unified communication history](unified-communication-history-v0.1.md), maintained perspectives), not a second history.

- The Pal writes a short note per period from the messages it sent or received, through a stated lens: what it follows over time in its area of responsibility.
- Periods roll up: day, week, month, quarter, year. **A higher level is written only from the level below it**, never from the messages again. This keeps the cost flat and makes each level a readable index of the one below.
- The notes are shown as the History accordion of the PIOS master: each period shows its own note first and opens to the next level only; days are static and always visible.
- The history owner's own summary of the same periods stays the view of the whole. A Pal's view is one reading, not a decision record.

## 3. Learning: how a Pal gets better (early)

A Pal should get better over time, and a new execution should start from the best version of the Pal so far instead of repeating old mistakes. First use suggests this shape:

- **Tiers, to keep it short.** Observations sit in the period notes and fade unless they recur. Working lessons are a short capped list given to the Pal at every start. Core lessons are a handful at the top of the profile and need the owner's confirmation.
- **Evidence.** A lesson names the message, task or incident it came from, and counts as learned only once it has been applied. Where possible the evidence is an exact quote that can be checked mechanically.
- **Unlearning.** A new lesson can replace an old one; a lesson that no longer holds is retired with its reason. Each review asks both what was learned and what no longer holds.
- **Alignment.** Before a lesson is adopted it is checked against the team's rules and principles and the owner's direction and goals, and says what it serves. A lesson that conflicts is raised as a question instead, because sometimes the rule is what should change, and that is the owner's call.
- **The right home.** Most learnings are about how a kind of work is done and belong in the skill, where every Pal benefits. A lesson about the Pal's own judgement stays with the Pal. Lessons about one tool or model's quirks belong in operating notes, not in the Pal's identity, because the Pal outlasts its technology.
- **Two kinds.** Craft lessons (how the role is done well anywhere) can travel with the Pal or a team package. Lessons specific to one owner or organization stay there.
- **Nothing is forced.** A growth note is written only when something real happened. An agent asked how it improved will otherwise always find something.

## 4. Landscape views: considered, prioritized, active

Owners need to see the whole landscape of what could be done, not only what is being done. A landscape view is one table per area (products, channels, partners, services) in which every known item has a stage:

- **Considered:** on the table, no decision. Anyone may add here.
- **Prioritized:** chosen to be next. The owner moves an item here.
- **Active:** being worked on or running. The team's accountable human moves an item here and sets the order of focus.
- **Parked or decided against:** kept, so the reason is not lost.

Useful additions: a marking separate from the stage for whether people outside can reach the item today (live, in testing, not listed), because the stage of the work and the state in the market are different things; what the next step waits for; links to the place itself; what goal the item serves; and the date the row was last checked. A row says "not checked" where that is the truth. From the same rows a one-screen focus view shows only what is active now, in order.

## 5. Boundaries follow need

Access, use and disclosure boundaries can be hard or soft ([Unified communication history](unified-communication-history-v0.1.md)). In practice hard boundaries are mostly needed between people. Between the Pals of one team a rule is usually enough, and a hard boundary around one Pal is created when there is a reason, for example when it holds the means to spend or to delete. Before removing a boundary, list what it protects.

## 6. One organizing principle is worth stating

A team benefits from one stated principle that every lesson and choice is checked against. An example from first use: *focus on progress*, where progress means progress towards the stated objectives and an improvement in the stated measures, and what counts is something that works and goes to use by the next person, the next team or outside.

## 7. Changing a running environment

Lessons from moving a set of running Pals to a simpler setup, which caused two short outages:

1. Read how a service loads its configuration before editing the configuration.
2. Remove a name from every place that refers to it before deleting what it names. A running service hides the break until its next restart.
3. A check run by hand is not the real run. Let the scheduler run it and read its log.
4. When removing something, search for every caller.
5. A change that cannot be tested beforehand looks first and changes second, stops at the first failed check, and puts back what it changed.
6. Never display a settings file that may hold a credential; read only the names of its fields.
7. A hook or scheduled job is proven only by its own effect appearing after the tool or scheduler fired it, with nothing run by hand in between. A recorder that was run by hand "to catch up" hid for a day that its hook did nothing: the hook reported no error, and three separate faults sat behind each other (no input reached the program, the newest message was never closed, the log was read a moment too early).

## 8. One Pal, many threads: how a Pal speaks of its own work

A Pal is one identity with several threads. A thread, session, tab, machine or app is a place where the Pal works, never a second Pal and never another agent. Left to itself, a session describes its other threads as if they were colleagues: "handed to General", "General reports that it is done", "I read the report from the other thread". That wording is wrong about what happened, and it hides a real risk: the Pal treats its own earlier work as someone else's finished work.

- The Pal says "in my General thread I did", "I moved it to my other thread", "my memory", "my home", "when I am done in my General thread".
- Work done in another of its threads is its own work, still to be looked at with fresh eyes before it is called done: "I had only trusted my own work" is the honest sentence.
- State this where identity is read, not as a later correction: in the Pal's definition and in the first lines a launcher or surface hands every execution. It then holds on any tool.
- A session that has not been bound to the Pal is a technical session. Another Pal is another Pal, named as such.

## 9. Fresh eyes: when a second look pays

Trusting one's own work is not a review. Before work is called done, the result itself is looked at with fresh eyes: the page, the file, the log, not only the report about it. A second look by someone else costs more and pays most in three situations:

1. **Something important and mature is going to production.** The cost of a defect is highest and the change is hardest to take back.
2. **First things are being established**: a prototype, a first experience, a way of working. Everything later is built on top, so a weak foundation is multiplied.
3. **Work is handed to someone else.** The second look shows whether the receiver has understood it, before they build on a misreading.

Outside these, proportionate checking by the one who did the work is usually enough (see the master, §17.7, progressive maturity of work).

## 10. Approve and change later

When something is ready and easy to undo, it becomes active and is changed later if it proves wrong, instead of waiting in a queue for approval. This serves progress, and it is weighed by importance: the more a thing matters and the harder it is to undo, the more it waits for the owner's explicit word. What makes it safe is communication: say plainly what became active, whom it concerns and how to revert it, so the owner can change it right away. Publishing, spending, deleting and access changes are not covered by it.

## 11. Restarting a thread's session

A thread lasts; the session behind it does not. It fills up, is summarized, and then starts to miss what was said earlier; its mistakes become the kind a full session makes. Restarting it fresh should be an ordinary act, done by the Pal's own decision and the same way every time, so that it can be improved. Learned at the first restart of a month-long thread, where the fresh session found fifteen things that had been true only in the old conversation.

**The measure is one question, asked of the fresh session before it does anything else: can I continue this thread from the Pal's home alone, and what is missing?** Anything it has to guess or cannot find is a gap. Every gap is a defect of the procedure or of what the Pal keeps in its home, never of the new session. The home is fixed first, then the procedure, so the same gap cannot recur. A restart with no gaps is the standard.

Before the restart, in the session that is ending:

1. Finish or park what is in flight.
2. The active work list is complete and true, and says how far the work in progress has got. A promise or an open item for the owner goes into it when it is made, not at the end; before a restart, read back for what never reached it (a credential shown by mistake and not replaced, a message not answered, a temporary setting still on).
3. What mattered and was never said to the owner is said in the thread or written into the home. What was said is already in the communication history and is not written again: the fresh session starts from the history filtered by Pal and thread (the last messages verbatim, the Pal's own period notes above them), not from a hand-written handoff.
4. The copies of the Pal's skills and rules are the same on every machine the thread uses. A fresh session is handed whatever copy exists at the second it starts.

The restart itself:

5. **Keep the old session open until the fresh one has answered the question.** What is missing can then still be asked of it. Closing first turns every gap into a search.
6. Where a launcher exists, it starts the fresh session and hands over the definition, active work, lessons and the thread's context. Where it does not, the fresh session joins from a prepared text kept with the Pal, not written anew each time; every command in that text has been run once.
7. The fresh session records itself as the thread's current execution and gives the old one its end date. The old session is ended, not deleted; its work keeps its own provenance.
8. The fresh session checks that the thread is still being recorded: its first answer must appear in the communication history by itself. Look before running anything by hand (see section 7, item 7).

**A restart must not wait for the owner.** Some steps only the owner can take: trusting a folder for a tool, signing in to a connector, administrator rights, a network rule. They are taken once, when the Pal's home is set up on a machine, and written down with the home. A Pal does not answer such a question for the owner in a running terminal; what removes the dependency is deciding it once. A change that will make a tool ask again (a new hook, a new connector) is announced beforehand and made while the owner is present.

A restart is not a way to drop what is inconvenient, not a new Pal and not a reason to relabel the past. The fresh session is the same Pal in the same thread.

## Origin and rights

Written at the direction of Valto Loikkanen from first implementations in December 2026, generalized for open use. Same licence as the rest of this repository.
