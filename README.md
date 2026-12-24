# full-stop

A Claude skill that takes Claude's habits out of a text and keeps your facts. English and Spanish.

Part of a pull request that Claude drafted:

> When a file changes while a build is already running, the watcher silently swallows it: the build finishes,
> the terminal says "Done", and you're left staring at output that is one save behind, so the only way out is to
> save again. The real problem isn't the watcher, it's the lock. `runBuild` holds `building = true` for the whole
> run, and any event that arrives in that window is discarded rather than queued.

The same part after the skill:

> `runBuild` held `building = true` for the whole run and discarded any event that arrived in that window. The
> terminal said "Done", but the output was one save behind until you saved again.

## Install

```bash
git clone https://github.com/jmbarrancoml/full-stop ~/.claude/skills/full-stop
```

Then add this line to `~/.claude/CLAUDE.md`:

```text
Load the full-stop skill before you write any text that I'll send, post or publish.
```

You need that line because Claude doesn't load a skill for a text it can already write. I asked for two emails, a
post, a README and a PR description: without the line it skipped the skill all five times, and with it, it loaded
the skill all five. You can also call it with `/full-stop`. I've only tried it in Claude Code.

## Add your own texts

Copy `references/voice.example.md` to `references/voice.md` and paste a few things you've written. Your texts win
over the skill's rules. When you turn down a sentence, Claude adds it there with the version you approved. Git
ignores that file.

## What it does

Claude rewrites the text from its facts, checks each sentence against a list of habits
([English](references/en.md), [Spanish](references/es.md)) and compares the result with the draft, in case a
number, a name or a "might" went missing. If a project asks whether AI helped, the answer stays true.

You can run the checker on any text. It needs Python 3 and nothing else:

```bash
python3 scripts/check.py lint draft.md
```

```bash
python3 scripts/check.py facts before.md after.md
```

It matches patterns, and a text can pass and still sound like Claude.

## Does it work?

In a small blind test it tied with asking Claude Opus 5.6 to rewrite the text under a page of my own writing
rules. That was an earlier version, with nine drafts, three rounds and two judges per round, who were Claude
models too. If you already have rules like that, what you'd gain is `voice.md`, the checker and not having to ask.

## Credits

I read these six before writing it. The words and the code are new, and these ideas are theirs:

| Skill | What I took |
|---|---|
| [stop-slop](https://github.com/hardikpandya/stop-slop), Hardik Pandya | Adverbs, active voice, lines that sound like quotes |
| [declauding](https://github.com/oaustegard/claude-skills/tree/main/declauding), Oskar Austegard | The payoff joined to a fact, comparing facts after an edit, a "right when" for each habit |
| [humanizer](https://github.com/blader/humanizer), Siqi Chen | Matching the author's samples |
| [avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing), Conor Bronsdon | Findings with levels, leaving code and quotes alone |
| [humanizalo](https://github.com/soyenriquerocha/humanizalo), Enrique Rocha (@soyenriquerocha, tododeia.com) | Spanish filler phrases |
| [unslop-es](https://github.com/dkast/biztro/tree/main/.agents/skills/unslop-es) | Listing the phrases that Spanish borrows from English |

MIT license.
