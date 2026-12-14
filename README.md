# project-interview

When you start Claude Code in a project whose CLAUDE.md is missing or empty,
Claude offers to interview you about the project and your goals, then writes a
specific CLAUDE.md that you approve before it is saved.

- `hooks/claude-md-check.py`: SessionStart check. Silent when CLAUDE.md has real
  content, in your home folder, or when `.claude/skip-claude-md-interview` exists.
- `skills/claude-md-interview/`: the interview skill, from
  https://github.com/dominicapaci/claude-md-interview (MIT, see its LICENSE).

## Install

```
claude plugin marketplace add Arnas15555/project-interview
claude plugin install project-interview@project-interview
```

Or inside Claude Code: `/plugin install project-interview --marketplace Arnas15555/project-interview`
