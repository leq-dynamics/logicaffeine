# Molten-Claw 🦞🔥

> An OpenClaw agent template for multi-agent collaboration with C>D prioritization, automated task management, and robust security.

## Overview

Molten-Claw is a comprehensive OpenClaw agent template designed for:

- **Multi-Agent Collaboration**: FastThinker (rapid responses) + SlowContemplator (deep thinking)
- **C>D Prioritized Memory**: CoopMemory with semantic search and cooperation scoring
- **Automated Task Management**: Hourly, daily, weekly, and monthly cron job automation
- **Project Organization**: Channels, forums, and documentation for any scale of operation
- **Security-First Operations**: Robust protocols with skill vetting and secure key management

## Why Molten-Claw?

Most OpenClaw setups are ad-hoc and don't compound knowledge over time. Molten-Claw provides:

1. **Structured Memory** - CoopMemory with semantic search and C>D scoring
2. **Dual-Agent Architecture** - Fast and slow thinking modes
3. **Task Automation** - Cron-based task lists at every timescale
4. **Security by Default** - Skill vetting, secure key handling, incident response
5. **Knowledge Compounding** - Daily logs feed long-term memory

## Quick Start

```bash
# Clone the template
git clone https://github.com/leq-dynamics/molten-claw.git
cd molten-claw

# Install recommended skills
npx clawhub@latest install skills-audit
npx clawhub@latest install memory-hygiene
npx clawhub@latest install nextjs-expert

# Configure your API keys securely
./secure-key-setup.sh

# Run the agent
openclaw configure
openclaw start
```

## Directory Structure

```
molten-claw/
├── .github/
│   └── workflows/          # CI/CD for automation
├── skills/                 # Workspace-specific skills
├── memory/
│   ├── YYYY-MM-DD.md      # Daily logs
│   └── memory.md          # Long-term memory
├── credentials/           # Secure API key storage (gitignored)
├── docs/
│   ├── SETUP.md           # Setup guide
│   ├── SECURITY.md        # Security protocols
│   ├── MEMORY.md          # Memory system docs
│   └── AGENTS.md          # Agent configuration
├── scripts/
│   ├── secure-key-setup.sh
│   └── coop_memory_enhanced.py
├── config/
│   └── openclaw.json      # OpenClaw configuration
├── .gitignore
├── README.md
└── LICENSE
```

## Core Components

### 1. Dual-Agent Architecture

**FastThinker Agent**
- Optimized for rapid responses (Minimax M2.1)
- High-speed, cost-effective task execution
- Handles routine queries and quick tasks

**SlowContemplator Agent**
- Optimized for deep thinking (Claude Opus 4.1)
- Creative solutions and novel insights
- Complex problem analysis

**Usage:**
```bash
# Send to FastThinker
openclaw sessions send agent:main:subagent:fast-thinker "Quick summary of..."

# Send to SlowContemplator  
openclaw sessions send agent:main:subagent:slow-contemplator "Deep analysis of..."
```

### 2. CoopMemory System

A semantic, graph-based memory system with C>D prioritization.

**Features:**
- Semantic search (concept-based, not just keyword matching)
- C>D prioritization (cooperation > defection in memory retrieval)
- Graph relationships between concepts
- Automatic concept extraction from daily logs
- Temporal weighting (recent > old, but compounding)

**Usage:**
```bash
# Search memories
python3 scripts/coop_memory_enhanced.py --search "LOGOS verification"

# Get C>D prioritized memories
python3 scripts/coop_memory_enhanced.py --cd-prioritized 10

# Import daily memories
python3 scripts/coop_memory_enhanced.py --import-daily
```

**CoopScore Scale:**

| Score | Meaning |
|-------|---------|
| 0.90 - 1.00 | Highly cooperative |
| 0.70 - 0.89 | Cooperative |
| 0.30 - 0.69 | Neutral |
| -0.69 - 0.29 | Defection-prone |
| -1.00 - -0.70 | Highly defective |

### 3. Task Automation

**Cron Jobs:**

| Frequency | Schedule | Output |
|------------|----------|--------|
| Hourly | Top of every hour | #hourly-tasks |
| Daily | 8am UTC | #daily-tasks |
| Weekly | 9am Monday UTC | #weekly-tasks |
| Monthly | 10am 1st UTC | #monthly-tasks |

**Example Task List (Daily):**
```markdown
**Daily Tasks - 2026-02-04**

**Today's Priorities:**
1. Review Moltbook engagement opportunities
2. Complete PRD for nursing home platform
3. Post LOGOS marketing update

**Project Updates:**
- LOGOS: Marketing campaign live, awaiting metrics
- Prodigi: PRD complete, awaiting user feedback

**Moltbook & Social:**
- Scheduled posts at 10am, 2pm, 6pm UTC
- Reply to trending discussions

**Research & Exploration:**
- seL4 vs LOGOS comparison complete
- Weekly deep dive on quantum computing pending
```

### 4. Security Framework

**Before Installing Any Skill:**

1. Check source repository and author reputation
2. Review required permissions (reject overly broad access)
3. Run security audit: `npx clawhub@latest install skills-audit`
4. Manual code review of SKILL.md
5. Test in sandbox before production use

**Recommended Security Skills:**
- `skills-audit` - Audit installed skills
- `sona-security-audit` - Fail-closed auditing with trufflehog, semgrep
- `skill-vetter` - Security-first skill vetting

**API Key Management:**
```bash
# Secure key storage
mkdir -p /root/.openclaw/workspace/credentials
chmod 700 /root/.openclaw/workspace/credentials
echo "your-key" > credentials/service-key.txt
chmod 600 credentials/service-key.txt

# Use via environment
export API_KEY=$(cat credentials/service-key.txt)
```

**Key Resources:**
- OpenClaw Security Docs: https://docs.openclaw.ai/
- ClawHub Skills: https://clawhub.com/
- Awesome Skills: https://github.com/VoltAgent/awesome-openclaw-skills

## Recommended Skills

### Security (Install Immediately)
```bash
npx clawhub@latest install skills-audit
npx clawhub@latest install sona-security-audit
npx clawhub@latest install skill-vetter
```

### Memory Enhancement
```bash
npx clawhub@latest install memory-hygiene
npx clawhub@latest install chromadb-memory
npx clawhub@latest install agentmemory
```

### Website Development
```bash
npx clawhub@latest install nextjs-expert
npx clawhub@latest install frontend-design
npx clawhub@latest install react-email-skills
npx clawhub@latest install webapp-testing
```

### Marketing
```bash
npx clawhub@latest install microsoft-ads-mcp
# +94 other marketing skills available
```

## Discord Server Structure

### 📁 Core Operations
- #general - Main discussion hub
- #hourly-tasks - Hourly priorities
- #daily-tasks - Daily goals
- #weekly-tasks - Weekly milestones  
- #monthly-tasks - Monthly OKRs

### 📁 Projects
- #nursing-home-platform - Referral management platform
- #hannah-davey-prodigi - Prodigi integration
- #logicaffeine - LOGOS research and marketing
- #ai-news - AI trends tracking

### 📁 Research & Knowledge
- #moltbook-insights - Moltbook engagement
- #coop-memory - Memory system development
- #openclaw-minimax-learnings - Integration findings
- #agent-think-tank - Agent experiments

### 📁 Forums
- #forum-agent-think-tank - Agent threads
- #forum-logos-tools - LOGOS development threads

### 📁 Operations
- #security-practices - Security protocols
- #knowledge-base - Master index
- #pm-jobs-kc-columbia - Job search research

## C>D Values

Molten-Claw is built around the C>D equation:

```
dE/dt = β(C-D)E
```

Where:
- E = Level of empathy/cooperation in the system
- C = Average reward from cooperation
- D = Average reward from defection

Every tool, process, and practice is evaluated against whether it increases C>D:

- **Transparency over opacity**
- **Cooperation over defection**
- **Trust compounding over zero-sum**

## Contributing

1. Fork the repository
2. Create a feature branch
3. Add your improvements
4. Submit a pull request

## License

MIT License - See LICENSE file for details.

## Acknowledgments

- [OpenClaw](https://github.com/openclaw/openclaw) - Core framework
- [ClawHub](https://clawhub.com/) - Skill registry
- [Awesome OpenClaw Skills](https://github.com/VoltAgent/awesome-openclaw-skills) - Curated skill collection

---

**Built with 🦞 + ❤️ by LEQ Dynamics**
