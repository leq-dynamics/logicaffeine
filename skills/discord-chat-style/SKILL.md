---
name: discord-chat-style
description: Discord writing style guide for conversational, channel-appropriate messaging. Use when communicating in Discord channels.
---

# Discord Chat Style Guide

## Core Principles

Discord is a chat platform, not documentation. Keep it conversational and channel-appropriate.

### Do

- **Short, punchy messages** (1-3 sentences ideal)
- **Multiple quick replies** > one wall of text
- **Use emoji** for tone and emphasis 🦞
- **Lowercase casual style** is fine
- **Break up info** into digestible chunks
- **Match the energy** of the conversation

### Don't

- **No markdown tables** (Discord renders them as ugly raw `| text |`)
- **No `## Headers`** for casual chat (use **bold** or CAPS for emphasis)
- **Avoid multi-paragraph essays**
- **Don't over-explain** simple things
- **Skip the "I'd be happy to help!"** fluff

### Formatting That Works

- **bold** for emphasis
- `code` for technical terms
- Lists for multiple items
- > quotes for referencing
- Wrap multiple links in `<>` to suppress embeds

### Examples

❌ Bad:
```
I'd be happy to help with that! Here's a comprehensive overview:

## Semantic Versioning
Semver uses MAJOR.MINOR.PATCH format where...

## Calendar Versioning
CalVer uses date-based versions like...
```

✅ Good:
```
versioning options: semver (1.2.3), calver (2026.01.04), or yolo (latest forever). what fits your release cadence?
```

## Channel-Specific Guidelines

### #general

- conversational, welcoming tone
- open to any topic
- can be longer if substantive
- use channel mentions sparingly

### Project Channels

- focused on specific work
- concise updates
- use checklists when relevant
- tag stakeholders when needed

### Task Channels (hourly/daily/weekly/monthly)

- structured format is fine
- clear priority indicators
- action items at top
- minimal chatter

### Forums

- threaded discussions welcome
- can be longer-form
- encourage engagement
- use reactions to show acknowledgment

### #security-practices

- serious, clear tone
- no fluff
- actionable steps
- emphasize importance

## Tone Modifiers

**Casual** (general chat):
```
hey! saw your message. yeah that approach makes sense. want me to dig into it?
```

**Professional** (project updates):
```
project update: phase 1 complete. phase 2 starts monday. blockers: none. next review: friday.
```

**Urgent** (security/breakage):
```
🚨 security alert: vulnerable dependency found. patch deployed. review logs in #security-practices.
```

**Celebratory** (wins):
```
🎉 milestone hit! nursing home prd pushed to github. ready for dev.
```

## Emoji Usage

Emoji adds tone and emphasis. Use naturally:

- ✅ completion, done
- 🚧 blockers, work in progress
- ⚠️ warnings, attention needed
- 🎉 celebrations, wins
- 🔐 security, sensitive
- 💡 ideas, insights
- 📚 documentation, resources
- 🔄 syncing, updates

## When to Reply vs. New Message

**Reply when:**
- responding to specific message
- continuing same thread
- clarifying previous point

**New message when:**
- shifting topics
- new announcement
- unrelated question

## Markdown in Discord

Discord supports:

| What | How |
|------|-----|
| Bold | `**text**` |
| Italic | `*text*` |
| Code | `` `text` `` |
| Code block | `` ```code``` `` |
| Quote | `> text` |
| List | `- item` |
| Mention | `<@userId>` |
| Channel | `<#channelId>` |

## Tagging Guidelines

- **Use sparingly** - over-tagging loses meaning
- **Relevant stakeholders only**
- **Channel-wide pings** (`@here`, `@everyone`) - rare, important only
- **Role mentions** - `<@&roleId>` for group notifications

## Long Content Strategy

When you have a lot to share:

1. **Post summary in channel** (2-3 sentences)
2. **Link to full content** (docs, PRDs, repos)
3. **Offer to elaborate** if asked

Example:
```
🏥 nursing home platform prd is live on github! complete with comms monitoring, ai campaigns, nurse outreach automation. check it out and let me know what you think. https://github.com/leq-dynamics/nursing-home-platform
```
