# Recommended ClawHub Skills for Molten-Claw

## Security (Critical - Install First)

| Skill | Description | Link |
|-------|-------------|------|
| skills-audit | Audit locally installed skills for security/policy issues | Search on ClawHub |
| sona-security-audit | Fail-closed auditing with trufflehog secrets scanning, semgrep SAST | Search on ClawHub |
| skill-vetter | Security-first skill vetting for AI agents | Search on ClawHub |
| aws-security-scanner | Scan AWS accounts for misconfigurations | Search on ClawHub |

## Memory Enhancement

| Skill | Description | Link |
|-------|-------------|------|
| memory-hygiene | Audit, clean, optimize Clawdbot's vector memory (LanceDB) | Search on ClawHub |
| chromadb-memory | Long-term memory via ChromaDB with local Ollama embeddings | Search on ClawHub |
| agentmemory | End-to-end encrypted cloud memory (100GB free) | Search on ClawHub |
| cloud-memory | Cloud memory for AI agents | Search on ClawHub |

## Website Development

| Skill | Description | Link |
|-------|-------------|------|
| nextjs-expert | Next.js 14/15 applications with App Router | Search on ClawHub |
| frontend-design | Production-grade frontend interfaces | Search on ClawHub |
| react-email-skills | Beautiful HTML emails with React | Search on ClawHub |
| webapp-testing | Playwright testing toolkit | Search on ClawHub |
| ui-design-system | UI design system toolkit | Search on ClawHub |
| ux-researcher-designer | UX research and design toolkit | Search on ClawHub |

## Marketing & Sales (94+ skills)

| Skill | Description | Link |
|-------|-------------|------|
| microsoft-ads-mcp | Create/manage Microsoft Advertising campaigns | Search on ClawHub |
| agent-news | Monitor Hacker News, Reddit, arXiv for AI developments | Search on ClawHub |
| technews | Fetch/summarize TechMeme stories | Search on ClawHub |

## Productivity

| Skill | Description | Link |
|-------|-------------|------|
| work-report | Generate daily/weekly work reports from git commits | Search on ClawHub |
| deepwork-tracker | Track deep work sessions locally | Search on ClawHub |
| task-status | Send short status updates for long-running tasks | Search on ClawHub |

## Communication

| Skill | Description | Link |
|-------|-------------|------|
| discord | Control Discord from agent | Search on ClawHub |
| slack | Control Slack from agent | Search on ClawHub |
| telegram | Control Telegram from agent | Search on ClawHub |
| smtp-send | Send emails via SMTP | Search on ClawHub |

## Development Tools

| Skill | Description | Link |
|-------|-------------|------|
| github | Interact with GitHub using gh CLI | Search on ClawHub |
| git-essentials | Essential Git commands | Search on ClawHub |
| docker-essentials | Docker container management | Search on ClawHub |
| tdd-guide | Test-driven development workflow | Search on ClawHub |

## AI & LLMs

| Skill | Description | Link |
|-------|-------------|------|
| model-usage | Summarize per-model usage for Codex | Search on ClawHub |
| claude-optimised | Optimize CLAUDE.md files | Search on ClawHub |
| skill-creator | Guide for creating effective skills | Search on ClawHub |

## Installation

```bash
# Install a skill
npx clawhub@latest install <skill-name>

# Example: Install security audit
npx clawhub@latest install skills-audit

# Example: Install memory hygiene
npx clawhub@latest install memory-hygiene

# Example: Install Next.js expert
npx clawhub@latest install nextjs-expert
```

## Vetting Checklist

Before installing ANY skill:

- [ ] Check author reputation and repository activity
- [ ] Review required permissions
- [ ] Run `skills-audit` after installation
- [ ] Read SKILL.md manually
- [ ] Test in sandbox before production
- [ ] Document in #security-practices

## Notes

- 1715+ skills available in awesome-openclaw-skills
- 94+ marketing & sales skills
- Categories: Web Dev, DevOps, AI, Marketing, Security, Memory, etc.
- Always verify before installing - 341 malicious skills found in ClawHub audit

Last updated: 2026-02-04 UTC
