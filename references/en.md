# English catalogue

Read "Performing" for any text, and the block at the end for the kind of text you have. The other blocks
are for the sentence pass. Each row has a case where the shape is right: check it before you cut.

- [Performing](#performing): sentences built for effect
- [Settled](#settled): sentences that sound proven
- [Squeezed](#squeezed): sentences shortened until they're hard to read
- [Defaults](#defaults): stock words and forms
- [By kind of text](#by-kind-of-text): PR, commit, reply, README, site copy, post

## Performing

| Shape | Looks like | Do | Right when |
|---|---|---|---|
| Welded payoff | "The link expires in an hour, so anyone who's late is locked out." "…, and nothing warns you." | Stop at the fact | The second half is news: an action, a number, a limit |
| Aggravation | "it drops the row, and the log doesn't mention it either" | Say the fact you need. Give the second its own sentence only if the reader needs it too | Both facts matter for the decision |
| Invented rival | "It's not a formatter, it's a…" "Less like a report, more like a conversation." "X, not Y." | Say what it is | The reader believed Y, or the draft had just said it |
| Ranking your own text | "the real problem", "the part that matters", "the interesting bit", "here's the catch", "worth noting" | Delete the label, keep the thing | You're comparing measured things: "the slowest step" |
| Grading backwards | "That's why the log mattered." "That distinction changes everything." | Delete | It brings a consequence the reader hasn't seen |
| The whole | "that's the whole point", "the only thing that counts" | Say the part you showed | You counted: "the only file of the nine without a header" |
| Held-back noun | "One thing doesn't fit." "There was just one problem." "The culprit:" | Put the noun and its number there | |
| Question to yourself | "So how does it fail? By not finishing." | One statement | A real question to the reader, or a FAQ |
| Announced honesty | "to be honest", "to be clear", "I'll admit", "an honest look" | Delete | You're correcting your own earlier sentence |
| Announced content | "Here's what changed:", "Two things:", "In this post…", "It turns out" | Start with the content | It heads a list people will scan |
| Moral at the end | A last sentence that sums up, lifts or could go on a poster | Delete it and end on the last fact | It states a fact: "Retries are back to 3." |
| Drum | Two or more short sentences or fragments in a row. "One build. One GPU." | Join them | Release notes and tables, where everything is clipped |
| Beat | A sentence alone in its paragraph for weight | Put it back in the paragraph | The subject changes |
| Staged verb | "the time zone code was hiding it", "the tests never saw it", "loses the day silently", "is where bugs like to come back" | "the tests didn't cover it", "there's no error" | You'd say it out loud |
| Cut-off reversal | "The tests passed; the deploy didn't." | Say what happened to the deploy | Both halves have their number |
| Verdict heading | "The default was wrong", "Why it matters", any heading with a comma | Name what's in the section | The house style writes headings as findings |
| Figure of speech | "earns its keep", "does the heavy lifting", "a dial worth turning", "the seam where" | The literal phrase | It's the clearest description there is |
| Knocking down a reader | "You might think X. You'd be wrong." | Say what's true | Someone said X, and you link it |
| False intimacy | "Look,", "trust me", "(yes, really)", "*checks notes*", "wild." | Delete | The author writes like that |
| Borrowed attention | "I keep coming back to this", "What surprised me most" | Start with the thing | The author said so, and the reason is there |

## Settled

| Shape | Looks like | Do | Right when |
|---|---|---|---|
| Vouching adverb | plainly, quietly, genuinely, simply, truly, precisely, obviously | Delete, or write what makes it true | It marks a contrast: "silently", next to a version that logs |
| "Real", "actual" | "a real test", "actual users" | Delete | The other kind is named: "a real iPhone, since the simulator has no camera" |
| Court words | the check refuses, rules, honours; a carve-out; a verdict | What the code does: returns 403, skips one-word titles | The API uses that word |
| Compound proof | byte-identical, battle-tested, cross-checked, re-verified | What you ran and what came out | The number is beside it |
| Un- words | unguarded, unwired, uncapped | What's missing and where | It's the term in the field |
| Universal negative | "nothing else changes", "there's no way to…", "never" | The part you checked | You went through a closed list |
| Costless promise | "without sacrificing speed", "with no downside" | The cost, or how you avoided it | The mechanism is in the sentence |

## Squeezed

| Shape | Looks like | Do | Right when |
|---|---|---|---|
| Noun pile | "dry-run write prevention tests" | "tests that check a dry run writes nothing" | It's an established term |
| Noun as verb | "footnote it", "this papercuts new users" | A plain verb | The field uses it: to shard, to scope |
| Missing "that" | "a date the parser used to reject" | "a date that the parser used to reject" | Short and common: "the book I read" |
| Far verb | "All five shapes, attribute access, calls, literals and so on, leave…" | Verb first, list after | Two short items |
| Arrow, plus signs | "gemini → claude → self", "Hono + Drizzle + Vite" | The verb: tries Gemini first, then Claude | Code, or a number that changes |
| Private name | "the spoke", "the triage layer" | The ordinary words, or one line that introduces it | The reader sees that name on screen |

## Defaults

| Shape | Looks like | Do |
|---|---|---|
| Dodging "is" and "has" | serves as, stands as, features, boasts, represents | is, has |
| Tail in -ing | ", highlighting the need for…", ", ensuring…" | Delete it, or give the fact its own sentence |
| ", which means" | A consequence hanging from the whole sentence before | A new sentence that names the cause, or nothing |
| Three by habit | "fast, simple and reliable" | The one you can show |
| Changing the word | the tool, the utility, the solution | Repeat the word |
| False range | "from startups to enterprises" | Who it's for |
| Source with no name | "experts say", "studies show" | The name and what they said, or delete |
| Brochure | seamless, robust, powerful, effortless, production-ready, cutting-edge | The fact behind it, or delete |
| Stock words | delve, crucial, pivotal, leverage, landscape, tapestry, realm, underscore, foster, elevate, unlock, harness, myriad | The ordinary word |
| Developer clichés | footgun, load-bearing, under the hood, just works, sane defaults, rabbit hole | What happens |
| Filler | in order to, at the end of the day, when it comes to, it's important to note | to; delete; about; delete |
| Double hedge | "could potentially", "may possibly" | One hedge, and what it depends on |
| Outlook ending | "Despite these challenges…", "Time will tell" | What's still open, or stop |
| Chat leftovers | Great question, I hope this helps, let me know if, feel free to | Delete |
| Label that repeats | "**Speed:** Speed is better" | One sentence |
| Heading said twice | "## Uptime" and then "Uptime matters." | Go to the figure |
| History in the docs | "We now use…", "was added to replace" | How it is today. The change goes in the commit |
| How you built it | Test counts, file layout and method, in a text for users | What the user notices. The rest goes in the PR |

## By kind of text

**Pull request.** The first sentence says what's different for whoever uses it. Then what you touched, with
the names from the code, and what isn't covered or tested. The maintainer knows the bug if there's an
issue: link it and don't retell it. No benefits, no "this PR".

**Commit.** `type: verb and object`, the way the repo does it. A body only if the reason isn't in the diff.

**Reply to a review.** Say whether they were right, what you changed and where the test is. If you
disagree, give the case that made you. One thank you at most, and only for something specific.

**README.** What it is, in the words someone would search for. Then how to run it. Keep the limits near the
top. Leave out who it's perfect for.

**Site and app copy.** One line does one job: it names the thing, says what to do with it or gives a fact.
"Drag the hours." Read each caption without its picture: if it only sounds good, write what's in the
picture. A line that explains the interaction with an image ("the word moves as fast as you have to") is
a slogan, even when it's true.

**Post.** Start with what happened or with the number. Put the link and the name of the project in. If it
fits in one post, write one. No hook, no question at the end to get replies.

**Email or message.** To someone who's waiting for it, the request goes first. To someone who isn't, one
sentence on what it's about, what you saw, and then the request. A letter can end on the question.
