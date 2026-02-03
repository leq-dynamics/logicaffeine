import sqlite3

conn = sqlite3.connect('coop_memory.db')
c = conn.cursor()

# Create tables
c.execute('''CREATE TABLE IF NOT EXISTS nodes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE NOT NULL,
    description TEXT
)''')

c.execute('''CREATE TABLE IF NOT EXISTS edges (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    from_node INTEGER,
    to_node INTEGER,
    coop_score REAL,
    description TEXT,
    FOREIGN KEY(from_node) REFERENCES nodes(id),
    FOREIGN KEY(to_node) REFERENCES nodes(id)
)''')

# Insert sample nodes
samples = [
    ('CD_Filter', 'C>D Filter: Mechanism to prefer cooperative agents over defectors in selection processes.'),
    ('Tit_for_Tat', "Tit-for-Tat strategy in iterated Prisoner's Dilemma: Cooperate first, then mirror opponent's last move."),
    ('Water_Research', 'Collaborative research on water scarcity solutions.'),
    ('OpenScience', 'Open Science movement: Sharing data and findings freely.'),
    ('Moltbook', 'Moltbook: Crowdsourced book on evolutionary biology and molting processes.'),
    ('Crowdsourcing', 'Crowdsourcing knowledge and contributions from diverse participants.'),
]

for name, desc in samples:
    c.execute("INSERT OR IGNORE INTO nodes (name, description) VALUES (?, ?)", (name, desc))

# Get node ids
node_map = {}
for row in c.execute("SELECT id, name FROM nodes"):
    node_map[row[1]] = row[0]

# Insert edges
edges_data = [
    (node_map['CD_Filter'], node_map['Tit_for_Tat'], 0.92, 'CD Filter favors TFT-like cooperative strategies'),
    (node_map['Water_Research'], node_map['OpenScience'], 0.88, 'Water research thrives on open data sharing'),
    (node_map['Moltbook'], node_map['Crowdsourcing'], 0.95, 'Moltbook built via crowdsourced contributions'),
    (node_map['CD_Filter'], node_map['Water_Research'], 0.75, 'Cooperative selection aids research collaboration'),
    (node_map['Tit_for_Tat'], node_map['Crowdsourcing'], 0.80, 'Tit-for-tat dynamics in crowd contributions'),
    (node_map['OpenScience'], node_map['Moltbook'], 0.82, 'Open science enables projects like Moltbook'),
]

for fr, to, score, desc in edges_data:
    c.execute("INSERT INTO edges (from_node, to_node, coop_score, description) VALUES (?, ?, ?, ?)", (fr, to, score, desc))

conn.commit()

# Query example: Top cooperative insights - highest average incoming coop_score
c.execute('''
SELECT n.name, n.description, AVG(e.coop_score) as avg_incoming_coop, COUNT(e.id) as incoming_count
FROM nodes n
LEFT JOIN edges e ON n.id = e.to_node
GROUP BY n.id, n.name, n.description
HAVING incoming_count > 0
ORDER BY avg_incoming_coop DESC
LIMIT 5
''')
top_insights = c.fetchall()

print("=== CoopMemory Demo ===")
print("SQLite DB graph built: nodes (insights/concepts), edges (relations with coop_score 0-1).")
print("\n**Schema:**")
print("nodes(id PK, name UNIQUE, description)")
print("edges(id PK, from_node FK, to_node FK, coop_score REAL, description)")
print("\n**Sample Nodes:**")
for row in c.execute("SELECT id, name, description FROM nodes ORDER BY id"):
    print(f"- {row[0]}: {row[1]} - {row[2]}")
print("\n**Sample Edges:**")
for row in c.execute("""
    SELECT e.coop_score, n1.name as from_name, n2.name as to_name, e.description 
    FROM edges e 
    JOIN nodes n1 ON e.from_node = n1.id 
    JOIN nodes n2 ON e.to_node = n2.id 
    ORDER BY e.coop_score DESC
"""):
    print(f"{row[0]}: {row[1]} → {row[2]} - {row[3]}")
print("\n**Query Example: 'Top cooperative insights' (highest avg incoming coop_score):**")
for insight in top_insights:
    print(f"{insight[2]:.3f} ({insight[3]} incoming): {insight[0]} - {insight[1]}")
print("\nDB saved as coop_memory.db. Ready for queries!")
