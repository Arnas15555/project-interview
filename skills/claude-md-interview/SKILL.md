---
name: claude-md-interview
description: Create or improve a CLAUDE.md file by interviewing the user instead of guessing. Reads the folder first, then asks a short series of plain-language questions to pull out what only the user knows (what the work is for, what good looks like, what AI keeps getting wrong, what is off-limits), and turns the answers into a short, specific CLAUDE.md. Use whenever the user says "create my CLAUDE.md", "set up Claude for this project", "interview me for my CLAUDE.md", "improve / fix / audit my CLAUDE.md", "make Claude remember how I work", or complains that Claude keeps forgetting things or needs the same correction every session. Works for code projects and for non-code folders (business, writing, research, client work), and for the personal file that applies everywhere.
---

# CLAUDE.md Interview

CLAUDE.md is the file Claude reads at the start of every session. It is the
difference between a Claude that knows how this person works and one that has
to be told again each morning.

Generating one automatically only gets half of it. A scan of the folder can
find the commands and the file layout. It cannot find the things that matter
most: what the work is for, what "good" looks like to this person, what has
gone wrong before, and what must never be touched. Those live in the user's
head. This skill gets them out with an interview, then writes them down in a
form Claude will actually follow.

The flow: **look around, pick the file, interview, draft, review, hand off.**

## How to interview

These rules matter more than any single question.

1. **Read before you ask.** Never ask for something you could have found in
   the folder. Asking "what language is this project in?" while a
   `package.json` sits there tells the user the interview is a form, not a
   conversation. Instead, confirm what you found: "This looks like a Shopify
   theme for a candle brand. Is that right?"
2. **One question at a time.** Wait for the answer before asking the next
   one. A wall of ten questions gets ten thin answers. If a question has a
   few natural choices and you have a question tool that shows options, use
   it. Open-ended questions go in plain chat so the user can talk freely.
3. **Plain language.** The user may not be a developer. Do not say "scope",
   "context window", "conventions" or "repository" unless they did first.
   Say "this folder", "rules", "the way you like things done".
4. **Ask for stories, not policies.** "What are your quality standards?" gets
   a shrug. "Tell me about the last time an AI gave you something you had to
   redo. What was wrong with it?" gets three usable rules.
5. **One follow-up on vague answers.** If they say "keep it professional",
   ask what that looks like, or ask for an example they like. One follow-up,
   then move on. This is an interview, not an interrogation.
6. **Use what they already said.** If an answer covered a later question,
   skip that question. Let them ramble; rambling is where the good material
   is.
7. **"Skip" is always fine.** Say so at the start. A blank is better than a
   made-up answer.
8. **Never invent.** Only write what the user said or what you verified in
   the folder. If something important is unknown, leave it out or mark it
   `TBD: <the question>` so they can fill it in later.
9. **No secrets.** Never write passwords, API keys or tokens into a
   CLAUDE.md. If one comes up, write where it lives ("the key is in `.env`"),
   not what it is.

## Step 1: Look around

Before saying much, quietly check what exists:

- An existing `CLAUDE.md`, `.claude/CLAUDE.md`, `CLAUDE.local.md`, anything in
  `.claude/rules/`, and the personal file at `~/.claude/CLAUDE.md`
- Instruction files from other tools: `AGENTS.md`, `.cursorrules`,
  `.cursor/rules/`, `.github/copilot-instructions.md`
- `README`, the top two levels of folders, and any manifest that reveals
  commands (`package.json`, `Makefile`, `pyproject.toml`, and so on)
- Recent git history, if it is a git repo

Then decide which situation this is:

- **Code project**: the questions lean toward commands, gotchas and workflow.
- **Work folder** (business, writing, research, clients, content): the
  questions lean toward audience, voice, where things go and what is final.
- **Empty or brand-new folder**: there is nothing to read, so the interview
  carries everything. Ask what they plan to do here.
- **A CLAUDE.md already exists**: switch to [tune-up mode](#tune-up-mode).
  Do not start from scratch and do not overwrite it.

## Step 2: Pick the file

There are two files worth having. Explain them in one breath and ask which
they want:

- **This folder's file** (`./CLAUDE.md`): what this project is and how work
  gets done here. Shared with anyone else who works in the folder.
- **Your personal file** (`~/.claude/CLAUDE.md`): who you are and how you
  like to work. Follows you into every folder.

If they are unsure: a folder with real work in it gets the folder file
first. Someone brand new to Claude Code, or sitting in an empty folder, gets
the personal file first. If they want both, do the personal one first; it is
shorter, and it stops the folder file from filling up with personal
preferences.

If the folder is shared with a team and they want rules that are theirs
alone, those go in `./CLAUDE.local.md`, and that filename goes in
`.gitignore`.

## Step 3: The interview

Open by setting expectations: about ten questions, about ten minutes, skip
anything, and answers can be as messy as they like.

Pick from the banks below. Do not read them out as a script. Reword them to
fit what you already know, drop the ones the folder already answered, and
stop when you have enough. Eight good answers beat fifteen tired ones.

### For a folder file

1. **What it is.** "In a sentence or two, what is this folder for, and who is
   the work for?" (Lead with your guess if you have one.)
2. **What you do here.** "What are the two or three things you most often
   come here to get done?"
3. **What good looks like.** "Think of something made here that you were
   really happy with. What made it good? Is there a file I can look at?"
   If they point at an example, read it. A real example beats any
   description.
4. **What goes wrong.** "What has Claude, or any AI, gotten wrong on this
   kind of work? What do you find yourself repeating or fixing every time?"
   This is the most valuable question in the interview. Stay on it. Each
   complaint becomes a rule. Ask "anything else?" once.
5. **Off-limits.** "Is there anything in here I should never change, delete,
   send or publish without checking with you first?"
6. **Where things go.** Show them the folder map you saw and ask what is
   missing or misleading: "Where should new things go? Anything in here
   that's old and should be ignored?"
7. **Things I'd guess wrong.** "What names, terms, products, people or facts
   would I get wrong if I guessed?" Spellings, brand terms, the client's
   real name for things, numbers that matter.
8. **How much rope.** "When you ask for something, do you want me to just do
   it and show you, or check the plan with you first? Does that change for
   anything risky?"

Extra for **code projects** (confirm what you detected instead of asking
cold):

- "I found these commands for running, testing and building: `…`. Are those
  the ones you actually use? Anything that has to happen before they work?"
- "Is there anything here that works differently from how a newcomer would
  expect? Traps, odd setup, a part of the code that's fragile?"
- "How do you like changes handled? Branches, commit messages, anything I
  should or shouldn't push?"
- "Any style rules you care about that a linter doesn't already enforce?"

Extra for **work folders**:

- "Who reads or receives what gets made here? What do they care about?"
- "How should the writing sound? Is there a piece that sounds exactly like
  you that I can use as the reference?" Point to a sample file rather than
  describing a voice in adjectives.
- "What tools or accounts are connected to this work, and what should I use
  each one for?"
- "Is there a routine here? Things that happen daily or weekly the same way?"
- "When two files disagree, which one is the truth?"

### For a personal file

1. "What do you do, and how technical are you? That tells me how much to
   explain and how much to just handle."
2. "How do you like answers: short and direct, or walked through? Any format
   you love or hate?"
3. "What do AI tools do that annoys you, in any app?" (Same gold as the
   what-goes-wrong question. Stay on it.)
4. "Do you want me to act and report back, or ask before doing things?"
5. "Are there tools, apps or settings you always use, no matter the project?"
6. "Anything that is true about you in every project that I should always
   know?"

Keep the personal file free of anything specific to one project.

## Step 4: Write the draft

Turn the answers into the file. The user gave you raw material; the writing
is your job. How it is written decides whether Claude follows it.

**Every line has to earn its place.** The file is read at the start of every
session, so each line costs a little attention forever. For each line ask:
*would Claude get this wrong without it?* If Claude could work it out by
looking at the folder, cut it. That usually removes folder listings,
dependency lists, and generic advice like "write clean code". What survives
is the stuff that is surprising, specific to this person, or learned the
hard way.

**Make each rule concrete enough to check.**

| Vague, gets ignored | Specific, gets followed |
|---|---|
| Keep it professional | No exclamation marks or emojis in anything sent to clients |
| Test your changes | Run `npm test` before saying a change is done |
| Keep files organized | Drafts go in `drafts/`; nothing moves to `final/` until I say so |
| Be concise | Answer first in one or two sentences, details after only if needed |
| Match my voice | Match the voice in `samples/newsletter-12.md`; short sentences, no hype words |

**Give the reason when it is short.** "Never edit `orders.csv` directly; it
is exported from Shopify nightly and edits get overwritten" works better
than the bare rule, because Claude can apply the reason to cases the rule
did not name.

**Keep the tone calm.** Plain statements. No walls of ALL CAPS, no "YOU
MUST". Shouting makes every rule look equally urgent, so none of them are.

**Use their words.** If they call it "the Monday drop", so does the file.

**Point, don't paste.** Long material such as a brand guide, a price list or
an API reference stays in its own file. Add a line saying when to read it:
"Before writing any email, read `brand/voice.md`." An `@path/to/file` import
also works, but imported files load in full every session, so keep imports
for short files that are always relevant.

**Keep it short.** Aim for 40 to 100 lines on a first version, and never
more than 200. Headers and bullets, not paragraphs. Check that nothing
contradicts another rule in this file or in their personal file; when two
rules conflict, Claude picks one at random.

**Notice what does not belong.** A long step-by-step procedure is better as
a skill. Something that must happen every single time with no exceptions,
like a format check before every commit, is better as a hook. Leave these
out of the file and mention them at the hand-off.

### Shape of a folder file

Use only the sections that have real content. An empty heading is noise.

```markdown
# <Project name>

<One or two sentences: what this is, who it is for.>

## What I do here
- <the recurring jobs, in their words>

## How to work with me
- <ask first or just do it, how to report, how much to explain>

## Rules
- <specific rules, each with a short reason where it helps>

## Never without asking
- <off-limits files and actions>

## Where things go
- <only what is not obvious from looking>

## Commands            <!-- code projects -->
- <run, test, build, and anything needed first>

## Watch out for
- <traps, fragile parts, things that look wrong but are on purpose>

## Words and facts
- <names, terms, spellings, numbers Claude would guess wrong>

## Read when needed
- Before <task>, read `<file>`
```

### Shape of a personal file

```markdown
# About me
<What they do, how technical they are.>

## How I like answers
- <length, tone, format>

## How I like to work
- <act or ask first, how to handle risky things>

## Don't
- <pet peeves, each one specific>

## My defaults
- <tools and choices that hold everywhere>
```

## Step 5: Review it together

Do not write the file yet. Show the full draft in the chat and then:

- Point at the two or three lines you think will change Claude's behavior
  the most, and check you got them right.
- Ask: "What's wrong, and what's missing?"
- List anything you left as `TBD` so they can answer now or leave it.

Make their edits, then save:

- Folder file goes to `./CLAUDE.md`. Personal file goes to
  `~/.claude/CLAUDE.md`. Personal rules for a shared project go to
  `./CLAUDE.local.md`, with that name added to `.gitignore`.
- **Never silently overwrite an existing file.** Show what will change first.
  If the folder is not under git, save a copy of the old one as
  `CLAUDE.md.backup-YYYY-MM-DD` before writing.
- If the project already has an `AGENTS.md` with good instructions, do not
  copy them. Put `@AGENTS.md` at the top of the CLAUDE.md and add only what
  is new underneath.

If you cannot write files in this environment, put the finished file in one
code block and tell them exactly where to save it and what to name it.

## Step 6: Hand off

Finish with a short note covering:

- **Where the file is**, and that Claude reads it automatically from the next
  session on. They can run `/context` to confirm it loaded and `/memory` to
  open it.
- **The one habit that keeps it good:** "When you catch yourself correcting
  me on the same thing a second time, say *add that to my CLAUDE.md*." That
  is how the file improves, one real correction at a time. It is a living
  file, not a one-time setup.
- **It is a plain text file.** They can open it and edit it by hand any time.
- Anything you set aside in Step 4 as a better fit for a skill or a hook, in
  one line each.
- They can run this interview again whenever the file feels stale.

## Tune-up mode

When a CLAUDE.md already exists, the job is to make it better, not to
replace it.

1. **Read it and audit it quietly** against Step 4. Look for vague lines that
   cannot be checked, things Claude could work out from the folder anyway,
   rules that contradict each other, stale content (commands that no longer
   exist, files that have moved; verify against the folder), shouting, and
   total length.
2. **Tell them what you found** in a few plain sentences, the good parts
   included.
3. **Interview only for the gaps.** Always ask the what-goes-wrong question:
   "What do you still have to correct or repeat, even with this file in
   place?" A rule that exists but is not being followed usually needs
   rewriting to be more specific, not repeating in capitals.
4. **Propose the changes as a list:** what to cut, what to rewrite (before
   and after), what to add. Get a yes before touching the file.
5. Save as in Step 5 and hand off as in Step 6.
