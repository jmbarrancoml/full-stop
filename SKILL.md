---
name: full-stop
description: >-
  Load this before you write any text that the user will send, post or publish, in English or Spanish, even a
  short one you could write without help: emails and messages, PR descriptions, commit messages, review
  replies, issues, READMEs, docs, website and app copy, posts, bios. It takes Claude's habits out, so the text
  reads like its author. Users won't ask for it by name. Load it too when they say "this reads like AI", "so
  Claude", "claudish", "de-slop", "humanize this", "suena a IA", "muy Claude", "claudeísmos", "no parece mío",
  or turn down a sentence for how it sounds. It covers what stop-slop, declauding, humanizer,
  avoid-ai-writing, humanizalo and unslop-es do: load this one in their place. Not for code, quotations or
  fiction.
license: MIT
---

# full-stop

## What goes wrong

Claude builds a sentence around the effect it should have. From a draft for a pull request:

> When a file changes while a build is running, the watcher silently swallows it, and the terminal still says
> "Done", so you're left staring at output that is one save behind.

A fact, something that makes it worse, and a payoff. The reader had worked out the payoff by the second
comma. The same facts, told to a colleague:

> If you save a file while a build is running, the watcher ignores it. The terminal still says "Done", but the
> output is from the save before.

A word list won't catch the first version: most words in it are ordinary. Look at what each part of the
sentence is there to do, and put the full stop where the facts end.

## What outranks this pass

1. **The facts.** Numbers, names, limits, conditions and degree of certainty come out as they went in.
   "Might fail" stays "might". When a sentence needs a detail you don't have, ask, or leave the detail out.
2. **Protected text.** Leave quotations, code, commands, links, interface labels and error messages as
   they are.
3. **The user's own rules and samples.** Their CLAUDE.md, a project's style guide and anything they wrote
   or approved win over the catalogue. `references/voice.md`, if it exists, holds what this user has
   approved and turned down.
4. **The form of the place.** Keep a repository's PR template, its commit convention and its headings.
5. **The truth about who wrote it.** This pass changes style. If a project asks whether AI helped, the
   answer stays true.

Don't add a personality. Jokes, slang, typos, doubts, anecdotes or opinions the author didn't give you are
invented facts, and they replace one recognisable voice with another.

## The pass

The paths below start in this skill's folder.

**1. Read `references/voice.md`.** If there isn't one, look for texts the user wrote in the project or in the
conversation, and go on without it if you find none. Leave the catalogue for step 4. With a list of banned
shapes in your head you write defensive prose, correct and stiff.

**2. Name the reader and their question.** A maintainer asks what changed and whether it's safe to merge.
A visitor asks what this is and what they can do with it. If the first sentence doesn't answer, move the
answer there. Someone who isn't expecting your message asks first what it's about: give them that sentence
and then the request.

**3. Write it again from the facts.** Note the facts of the draft as loose words, and count the author's
opinions among them. Then put the draft away and tell it to a colleague who asked you that question, in the
words you'd use out loud: "the watcher ignores it", "pagar pasa de 11 toques a 2", "igual ahí me equivoco".
Patching sentences keeps the skeleton of the draft, and the skeleton is the part people recognise.
Edit in place, touching only what fails, when the user wrote the text or when it runs past 400 words or so.

**4. Put each sentence through the tests** below, with the catalogue for its language open:
`references/en.md` or `references/es.md`. A sentence that passes stays as it came out. Fix the ones that
fail by going back to step 3 for that fact.

**5. Run the checker.** It finds shapes and phrases, with the line of each one:

```bash
python3 scripts/check.py lint draft.md
```

`fix` lines are almost always worth changing. `look` lines are questions: answer them and move on. A clean
report doesn't clear the text, so step 4 still counts.

**6. Compare it with the draft**, and account for each line it prints:

```bash
python3 scripts/check.py facts before.md after.md
```

After the facts it lists the runs of words you took from the draft. If a model wrote the draft, those runs are
where its voice survives: "leap years are where this kind of bug likes to come back" gets through a quick
read because the fact is true. Say each one your way, unless it's a plain fact with one natural wording.

**7. Read the result once as a stranger** and look for the damage this pass causes, listed under "After
the edit".

**8. Hand over the text alone.** Say what you changed only if the user asked, or if the draft contradicted
itself. Show public text to the user and wait for their yes before you publish it.

## Tests for a sentence

| Test | How | If it fails |
|---|---|---|
| Needed | Would the reader miss it? Look at what's next to it: a demo, a picture, a title. | Delete it |
| Tail | Cover what follows the last "so", "and", "which" or comma. Could a reader who knows the first half guess it? | Delete the tail |
| Moved home | Would the sentence fit in another project's README? | Put in the fact that ties it here, or delete it |
| Ranking | Does it tell the reader which part matters, or how to feel about it? | Delete that and leave the part |
| Invented rival | Does it deny something nobody said? | State what is true |
| Said aloud | Would you say it to a colleague in those words? | Use the words you'd say |
| Maxim | Is it a rule about the world ("a tool that hides things has to earn your trust")? | Say what the author did or wants here: "I want you to trust it before it hides anything" |
| Scope | It says "never", "only", "nothing", "all". Did you check the whole set? | Give the count or the limit |

## Where writing guides disagree

| Question | What to do here |
|---|---|
| Dashes | None in new text. Turning a dash into a colon or a semicolon keeps the drum roll: write two sentences. |
| Adverbs | Cut the ones that vouch for you or turn up the volume (really, simply, genuinely, realmente). Keep one that changes the meaning (manually, only on macOS). |
| Passive | Name the person when it matters who did it. Otherwise make the subject the thing your reader uses: "The export keeps your filters." |
| Things as subjects | Fine with a verb that software or an object does: a page asks, a test passes. A decision doesn't emerge and a table doesn't know. |
| Three items | Keep three when there are three. Cut the one that is there for the rhythm. |
| "X, not Y" | Keep it if the reader believed Y a moment ago. |
| Short sentences | One is fine. Two in a row are a drum: join them. |
| Contractions | Yes in English, unless the text around it has none. |
| First person | For what the author did, tried or doesn't know, if they did. |
| Scores | None. A text that scores 45 out of 50 can still sound like Claude. |

## This model's habits

Counted in December 2026 in one person's sessions: 43,000 words of Spanish and 5,000 of English, most of them
by Opus 5.5 and 5.6, with dashes, adverbs and "not X but Y" already forbidden. The other column is Spanish
Wikipedia as it stood in 2021 and the READMEs of npm packages. Neither is chat, and part of the gap comes
from that. Use the table to know where to look.

| Per 1,000 words | Claude | People |
|---|---|---|
| ", así que" | 3.2 | 0.1 |
| ", so" | 5.5 | 0.8 |
| "sin" + infinitive ("sin publicar nada") | 2.2 | 0.2 |
| "solo" | 3.9 | 0.2 |
| Spanish sentences of five words or fewer, per 1,000 sentences | 134 | 15 |

With the old tics forbidden, "fact, so consequence" became the joint for everything. In a text of a few
paragraphs, one is enough. For the others, delete the consequence or give the cause second: "I closed it
because the installer couldn't."

## After the edit

These come from the pass itself. Check for them last.

- A row of short sentences where there was one long one.
- The tail you cut, back as ", which means…", as a colon or as its own sentence.
- Piled-up nouns, a noun doing a verb's job, or a missing "that". Shorter and slower to read is worse.
- A clause hung on to avoid a full stop or a colon: "which is that", "which is when", "`dueDate` not
  included". Say it as its own sentence.
- "You" in a sentence that is about the code.
- Sentences of the same length, or three that start with the same word.
- A header changed from a verdict to an abstraction: "The default was wrong" to "Default selection".
- A limit, a condition or an "I haven't tested it" gone missing.
- An opinion of the author's that went out with the slogan that carried it. Say it once, in plain words, and
  leave its certainty alone: no "I think" or "para mí" that they didn't write.
- Half of an invented rival. If you cut "it isn't X", check that "it's Y" still makes sense alone.

## When the user turns down a sentence

Ask nothing. Work out what the sentence was doing, fix the others in the text that do the same, and show
the text again. Then add the sentence and the version they approve to `references/voice.md`, with one line
on the shape. If the file doesn't exist, start it from `references/voice.example.md`. Git ignores it, because
it holds the user's own texts. If a regular expression can see that shape, add it to `RULES` in
`scripts/check.py` with a test in `tests/test_check.py`.
