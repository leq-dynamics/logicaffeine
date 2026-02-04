# CoopMemory Enhanced - Supercharged Memory System

A semantic, graph-based memory system with C>D prioritization. Prioritizes cooperative dynamics (coop_score -1 to +1), enables semantic search, and compounds knowledge over time.

## Features

- **Semantic Search**: Find concepts by meaning, not just keywords. Uses keyword extraction and vector hashing for similarity matching.
- **C>D Prioritization**: Memories are ranked by cooperation score—cooperative concepts score higher, defection concepts score lower.
- **Graph Relationships**: Concepts connect via edges with relation types and coop_scores.
- **Temporal Weighting**: Recent and frequently accessed memories are favored.
- **Automatic Concept Linking**: Keywords extracted from descriptions enable cross-referencing.
- **Import from Daily Memory**: Pulls entries from daily log files (`memory/YYYY-MM-DD.md`).

## Quick Start

```bash
# Check status
python3 coop_memory_enhanced.py --status

# Add a concept
python3 coop_memory_enhanced.py --add "Concept_Name" "Description"

# Add a relationship
python3 coop_memory_enhanced.py --add-edge "From_Concept" "To_Concept" "relation_type" 0.85

# Semantic search
python3 coop_memory_enhanced.py --search "query terms here"

# Get C>D prioritized memories
python3 coop_memory_enhanced.py --cd-prioritized 10

# Get related concepts
python3 coop_memory_enhanced.py --related "Concept_Name"

# Import daily memories
python3 coop_memory_enhanced.py --import-daily

# Raw SQL query
python3 coop_memory_enhanced.py --query "SELECT * FROM nodes WHERE coop_score > 0.8"
```

## Schema

### Nodes Table
| Field | Type | Description |
|-------|------|-------------|
| id | INTEGER | Primary key |
| name | TEXT UNIQUE | Concept name |
| description | TEXT | Full description |
| category | TEXT | Optional category |
| source | TEXT | Source of concept |
| coop_score | REAL | C>D score (-1 to +1) |
| importance | REAL | Importance (0-1) |
| created_at | TEXT | ISO timestamp |
| last_accessed | TEXT | ISO timestamp |
| access_count | INTEGER | Access frequency |
| semantic_tags | TEXT | Comma-separated keywords |
| metadata | JSON | Additional metadata |

### Edges Table
| Field | Type | Description |
|-------|------|-------------|
| id | INTEGER | Primary key |
| from_node | INTEGER | Source node FK |
| to_node | INTEGER | Target node FK |
| relation_type | TEXT | Type (uses, enables, etc.) |
| coop_score | REAL | Relationship C>D score |
| strength | REAL | Connection strength |
| description | TEXT | Edge description |
| created_at | TEXT | ISO timestamp |

## CoopScore Meaning

| Score | Meaning |
|-------|---------|
| 0.90 - 1.00 | Highly cooperative |
| 0.70 - 0.89 | Cooperative |
| 0.30 - 0.69 | Neutral |
| -0.69 - 0.29 | Defection-prone |
| -1.00 - -0.70 | Highly defective |

## Integration with OpenClaw

CoopMemory is designed to integrate with OpenClaw agents:

```python
from coop_memory_enhanced import CoopMemoryEnhanced

mem = CoopMemoryEnhanced()

# Query before answering
results = mem.semantic_search(user_query)

# Prioritize cooperative memories
cd_memories = mem.query_cd_prioritized(min_coop_score=0.7)

# Get related concepts
related = mem.get_related_concepts(concept_name)
```

## Daily Memory Import

Automatically pulls from `/root/.openclaw/workspace/memory/*.md`:

```bash
# Import all daily memories
python3 coop_memory_enhanced.py --import-daily

# Import specific date
python3 coop_memory_enhanced.py --import-daily 2026-02-04
```

## Key Concepts in Database

### C>D Dynamics
- **C_D_Equation**: Great Filter solution (coop=0.98)
- **Transparency**: Open information sharing (coop=0.97)
- **Trust_Compounding**: Cooperative behavior growth (coop=0.96)
- **CoopMemory**: This system itself (coop=0.94)

### Projects
- **LOGOS_Logicaffeine**: Logic programming language (coop=0.93)
- **Logicaffeine_Marketing**: Agent swarm marketing (coop=0.90)
- **Nursing_Home_Platform**: AI-powered referral management (coop=0.82)

### Infrastructure
- **OpenClaw**: Agent framework (coop=0.92)
- **FastThinker_Agent**: Rapid response agent (coop=0.88)
- **SlowContemplator_Agent**: Deep thinking agent (coop=0.90)
- **Hetzner_VPS**: Cost-effective hosting (coop=0.85)

## Future Enhancements

- [ ] Vector embeddings for semantic similarity
- [ ] Automatic concept extraction from documents
- [ ] Graph visualization
- [ ] Integration with memory_search API
- [ ] Import from session transcripts

## Files

- `coop_memory_enhanced.py`: Main system
- `coopmemory.db`: SQLite database
- `README.md`: This file
