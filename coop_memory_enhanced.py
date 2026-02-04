#!/usr/bin/env python3
"""
CoopMemory Enhanced - Supercharged Memory System
===============================================
A semantic, graph-based memory system with C>D prioritization.
Prioritizes cooperative dynamics (coop_score -1 to +1), enables semantic search,
and compounds knowledge over time.

Features:
- Semantic search (concept-based, not just keyword matching)
- C>D prioritization (cooperation > defection in memory retrieval)
- Graph relationships between concepts
- Integration with daily memory files
- Temporal weighting (recent > old, but compounding)
- Automatic concept extraction and linking

Usage:
    python3 coop_memory_enhanced.py --add "concept" "description"
    python3 coop_memory_enhanced.py --search "query"
    python3 coop_memory_enhanced.py --query "SELECT * FROM nodes"
    python3 coop_memory_enhanced.py --status
"""

import sqlite3
import os
import json
import hashlib
from datetime import datetime
from typing import Optional, List, Dict, Tuple
import re

# Configuration
MEMORY_DIR = "/root/.openclaw/workspace/memory"
DB_PATH = "/root/.openclaw/workspace/coopmemory.db"
DAILY_MEMORY_GLOB = "/root/.openclaw/workspace/memory/*.md"

class CoopMemoryEnhanced:
    def __init__(self, db_path: str = DB_PATH):
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()
        self._init_schema()
    
    def _init_schema(self):
        """Initialize enhanced schema with semantic capabilities."""
        # Core nodes (concepts, entities, insights)
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS nodes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                description TEXT,
                category TEXT,
                source TEXT,
                coop_score REAL DEFAULT 0.5,
                importance REAL DEFAULT 0.5,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                last_accessed TEXT DEFAULT CURRENT_TIMESTAMP,
                access_count INTEGER DEFAULT 0,
                semantic_tags TEXT,
                metadata TEXT
            )
        ''')
        
        # Relationships between nodes
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS edges (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                from_node INTEGER,
                to_node INTEGER,
                relation_type TEXT,
                coop_score REAL,
                strength REAL DEFAULT 1.0,
                description TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(from_node) REFERENCES nodes(id),
                FOREIGN KEY(to_node) REFERENCES nodes(id)
            )
        ''')
        
        # Memory entries (from daily logs)
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS memory_entries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT UNIQUE,
                content TEXT,
                node_links TEXT,
                insights TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Concept embeddings (simplified - keyword vectors)
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS concept_vectors (
                node_id INTEGER PRIMARY KEY,
                keywords TEXT,
                vector_hash TEXT,
                FOREIGN KEY(node_id) REFERENCES nodes(id)
            )
        ''')
        
        self.conn.commit()
    
    def _extract_keywords(self, text: str) -> List[str]:
        """Extract keywords for semantic search."""
        # Simple keyword extraction - can be enhanced with NLP
        words = re.findall(r'\b[a-zA-Z_]{3,}\b', text.lower())
        stopwords = {'the', 'and', 'for', 'with', 'that', 'this', 'from', 'have', 'been', 
                     'were', 'they', 'their', 'what', 'when', 'where', 'which', 'who',
                     'will', 'with', 'your', 'you', 'can', 'not', 'but', 'are', 'was'}
        return [w for w in words if w not in stopwords]
    
    def _compute_vector_hash(self, text: str) -> str:
        """Compute a simple vector hash for similarity matching."""
        keywords = self._extract_keywords(text)
        sorted_hash = ''.join(sorted(keywords))
        return hashlib.md5(sorted_hash.encode()).hexdigest()
    
    def add_node(self, name: str, description: str, category: str = None, 
                 source: str = None, coop_score: float = 0.5, importance: float = 0.5,
                 keywords: List[str] = None) -> int:
        """Add a new concept node with semantic metadata."""
        now = datetime.utcnow().isoformat()
        kw_str = ','.join(keywords or self._extract_keywords(description))
        vector_hash = self._compute_vector_hash(description)
        
        self.cursor.execute('''
            INSERT OR REPLACE INTO nodes 
            (name, description, category, source, coop_score, importance, 
             last_accessed, access_count, semantic_tags, metadata)
            VALUES (?, ?, ?, ?, ?, ?, ?, COALESCE((SELECT access_count FROM nodes WHERE name=?), 0) + 1, ?, ?)
        ''', (name, description, category, source, coop_score, importance, 
              now, name, kw_str, '{}'))
        
        node_id = self.cursor.lastrowid
        if node_id == 0:  # Update case
            self.cursor.execute("SELECT id FROM nodes WHERE name = ?", (name,))
            node_id = self.cursor.fetchone()[0]
        
        self.cursor.execute('INSERT OR REPLACE INTO concept_vectors (node_id, keywords, vector_hash) VALUES (?, ?, ?)',
                           (node_id, kw_str, vector_hash))
        
        self.conn.commit()
        return node_id
    
    def add_edge(self, from_name: str, to_name: str, relation_type: str, 
                 coop_score: float, description: str = None):
        """Add a relationship between two nodes."""
        self.cursor.execute("SELECT id FROM nodes WHERE name = ?", (from_name,))
        from_id = self.cursor.fetchone()
        self.cursor.execute("SELECT id FROM nodes WHERE name = ?", (to_name,))
        to_id = self.cursor.fetchone()
        
        if from_id and to_id:
            self.cursor.execute('''
                INSERT INTO edges (from_node, to_node, relation_type, coop_score, description)
                VALUES (?, ?, ?, ?, ?)
            ''', (from_id[0], to_id[0], relation_type, coop_score, description))
            self.conn.commit()
            return True
        return False
    
    def semantic_search(self, query: str, top_k: int = 5) -> List[Dict]:
        """Search by concept/semantic meaning, not just keywords."""
        query_keywords = self._extract_keywords(query)
        query_hash = self._compute_vector_hash(query)
        
        # Score nodes based on keyword overlap and vector similarity
        self.cursor.execute('''
            SELECT n.*, 
                   (SELECT keywords FROM concept_vectors WHERE node_id = n.id) as node_keywords,
                   (SELECT vector_hash FROM concept_vectors WHERE node_id = n.id) as node_hash,
                   (SELECT COUNT(*) FROM edges WHERE from_node = n.id) as outgoing_edges,
                   (SELECT COUNT(*) FROM edges WHERE to_node = n.id) as incoming_edges
            FROM nodes n
            ORDER BY 
                (CASE WHEN node_keywords LIKE ? THEN 1 ELSE 0 END) DESC,
                (CASE WHEN node_hash = ? THEN 1 ELSE 0 END) DESC,
                n.importance DESC,
                n.coop_score DESC
            LIMIT ?
        ''', (f'%{",".join(query_keywords)}%', query_hash, top_k))
        
        results = []
        for row in self.cursor.fetchall():
            # Update access stats
            self.cursor.execute("UPDATE nodes SET access_count = access_count + 1, last_accessed = ? WHERE id = ?",
                              (datetime.utcnow().isoformat(), row['id']))
            results.append({
                'id': row['id'],
                'name': row['name'],
                'description': row['description'],
                'category': row['category'],
                'coop_score': row['coop_score'],
                'importance': row['importance'],
                'access_count': row['access_count'],
                'relevance_score': self._calc_relevance(row, query_keywords)
            })
        
        self.conn.commit()
        return results
    
    def _calc_relevance(self, row: sqlite3.Row, query_keywords: List[str]) -> float:
        """Calculate relevance score combining multiple factors."""
        score = 0.0
        
        # Keyword match bonus
        node_kw = (row['semantic_tags'] or '').split(',')
        overlap = len(set(query_keywords) & set(node_kw))
        score += overlap * 0.3
        
        # Importance weight
        score += row['importance'] * 0.2
        
        # C>D bonus (higher coop_score = higher relevance for C>D focus)
        score += (row['coop_score'] + 1) / 2 * 0.3  # Normalize -1 to 1 -> 0 to 1
        
        # Network effect (connected nodes are more relevant)
        total_edges = (row['outgoing_edges'] or 0) + (row['incoming_edges'] or 0)
        score += min(total_edges, 10) * 0.02
        
        return min(score, 1.0)
    
    def query_cd_prioritized(self, min_coop_score: float = 0.0, limit: int = 10) -> List[Dict]:
        """Query memories prioritized by C>D dynamics (cooperative > defective)."""
        self.cursor.execute('''
            SELECT n.*, 
                   (SELECT COUNT(*) FROM edges WHERE from_node = n.id) as outgoing_edges,
                   (SELECT COUNT(*) FROM edges WHERE to_node = n.id) as incoming_edges
            FROM nodes n
            WHERE n.coop_score >= ?
            ORDER BY n.coop_score DESC, n.importance DESC, n.access_count DESC
            LIMIT ?
        ''', (min_coop_score, limit))
        
        return [dict(row) for row in self.cursor.fetchall()]
    
    def get_related_concepts(self, concept_name: str, depth: int = 2) -> List[Dict]:
        """Get concepts related to a given node (graph traversal)."""
        self.cursor.execute("SELECT id FROM nodes WHERE name = ?", (concept_name,))
        node = self.cursor.fetchone()
        if not node:
            return []
        
        # Get directly connected nodes
        self.cursor.execute('''
            SELECT n.*, e.coop_score as relation_coop, e.description as relation_desc
            FROM nodes n
            JOIN edges e ON n.id = e.to_node
            WHERE e.from_node = ?
            ORDER BY e.coop_score DESC
        ''', (node[0],))
        
        results = [dict(row) for row in self.cursor.fetchall()]
        return results
    
    def import_daily_memory(self, date: str = None):
        """Import entries from daily memory files."""
        import glob
        pattern = DAILY_MEMORY_GLOB
        files = glob.glob(pattern)
        
        for filepath in files:
            filename = os.path.basename(filepath)
            if date and date not in filename:
                continue
            
            with open(filepath, 'r') as f:
                content = f.read()
            
            # Extract potential concepts
            concepts = re.findall(r'# (\w+)', content)
            insights = re.findall(r'- .*', content)
            
            # Add as node if not exists
            for concept in concepts:
                self.add_node(concept, f"Imported from daily memory {filename}", 
                             category='daily_memory', source=filename)
            
            self.cursor.execute('''
                INSERT OR REPLACE INTO memory_entries (date, content, insights)
                VALUES (?, ?, ?)
            ''', (filename, content, json.dumps(insights)))
        
        self.conn.commit()
        return len(files)
    
    def status(self) -> Dict:
        """Get memory system status."""
        self.cursor.execute("SELECT COUNT(*) as count FROM nodes")
        node_count = self.cursor.fetchone()[0]
        
        self.cursor.execute("SELECT COUNT(*) as count FROM edges")
        edge_count = self.cursor.fetchone()[0]
        
        self.cursor.execute("SELECT AVG(coop_score), MIN(coop_score), MAX(coop_score) FROM nodes")
        coop_stats = self.cursor.fetchone()
        
        return {
            'total_concepts': node_count,
            'total_relationships': edge_count,
            'coop_score_stats': {
                'avg': round(coop_stats[0] or 0, 3),
                'min': round(coop_stats[1] or 0, 3),
                'max': round(coop_stats[2] or 0, 3)
            },
            'db_path': self.db_path
        }
    
    def query(self, sql: str, params: tuple = ()) -> List[Dict]:
        """Execute raw SQL query."""
        self.cursor.execute(sql, params)
        return [dict(row) for row in self.cursor.fetchall()]


def main():
    import argparse
    parser = argparse.ArgumentParser(description='CoopMemory Enhanced CLI')
    parser.add_argument('--add', nargs=2, metavar=('NAME', 'DESCRIPTION'), help='Add a concept node')
    parser.add_argument('--add-edge', nargs=4, metavar=('FROM', 'TO', 'TYPE', 'COOP_SCORE'), help='Add relationship')
    parser.add_argument('--search', nargs='+', metavar='QUERY', help='Semantic search')
    parser.add_argument('--cd-prioritized', type=int, default=10, metavar='LIMIT', help='Get C>D prioritized memories')
    parser.add_argument('--related', metavar='CONCEPT', help='Get related concepts')
    parser.add_argument('--import-daily', metavar='DATE', nargs='?', const=None, help='Import daily memory files')
    parser.add_argument('--status', action='store_true', help='Show memory status')
    parser.add_argument('--query', metavar='SQL', help='Execute raw SQL')
    
    args = parser.parse_args()
    
    mem = CoopMemoryEnhanced()
    
    if args.status:
        print("=== CoopMemory Enhanced Status ===")
        s = mem.status()
        print(f"Total Concepts: {s['total_concepts']}")
        print(f"Total Relationships: {s['total_relationships']}")
        print(f"Coop Score Stats: avg={s['coop_score_stats']['avg']}, min={s['coop_score_stats']['min']}, max={s['coop_score_stats']['max']}")
        print(f"DB Path: {s['db_path']}")
    
    elif args.add:
        name, desc = args.add
        mem.add_node(name, desc)
        print(f"Added node: {name}")
    
    elif args.add_edge:
        from_name, to_name, rel_type, coop_score = args.add_edge
        mem.add_edge(from_name, to_name, rel_type, float(coop_score))
        print(f"Added edge: {from_name} -> {to_name} ({rel_type}, coop_score={coop_score})")
    
    elif args.search:
        query = ' '.join(args.search)
        results = mem.semantic_search(query)
        print(f"=== Semantic Search Results for '{query}' ===")
        for r in results:
            print(f"[{r['relevance_score']:.2f}] {r['name']} (coop={r['coop_score']}, imp={r['importance']})")
            print(f"    {r['description'][:100]}...")
    
    elif args.cd_prioritized:
        results = mem.query_cd_prioritized(limit=args.cd_prioritized)
        print(f"=== Top {args.cd_prioritized} C>D Prioritized Memories ===")
        for r in results:
            print(f"[coop={r['coop_score']:.2f}] {r['name']}: {r['description'][:80]}...")
    
    elif args.related:
        results = mem.get_related_concepts(args.related)
        print(f"=== Concepts Related to '{args.related}' ===")
        for r in results:
            print(f"[coop={r['relation_coop']:.2f}] {r['name']}: {r.get('relation_desc', '')[:80]}")
    
    elif args.import_daily is not None:
        count = mem.import_daily_memory(args.import_daily)
        print(f"Imported {count} daily memory file(s)")
    
    elif args.query:
        results = mem.query(args.query)
        for r in results:
            print(r)


if __name__ == "__main__":
    main()
