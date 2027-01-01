import sqlite3

# Connect: creates pharma_agent.db in this folder if it doesn't exist
conn = sqlite3.connect("pharma_agent.db")
cursor = conn.cursor()

# Clean start each run, so re-running doesn't duplicate rows
cursor.execute("DROP TABLE IF EXISTS drug_checks")

cursor.execute("""
CREATE TABLE drug_checks (
    id INTEGER PRIMARY KEY,
    search_drug TEXT,
    brand_name TEXT,
    generic_name TEXT,
    flags_count INTEGER,
    needs_review INTEGER
)
""")

# Learning records based on your Day 3 / Day 4 outcomes
checks = [
    ("metformin", "", "metformin", 1, 1),        # Day 4: missing warnings
    ("paracetamol", "", "", 1, 1),               # Day 4: 404, not found
    ("acetaminophen", "", "acetaminophen", 0, 0),# Day 4: clean, no flags
    ("drug_b", "BrandB", "drug_b", 2, 1),        # Day 3: missing dose + warnings
]

# Parameterised insert: ? placeholders, values passed separately
cursor.executemany("""
INSERT INTO drug_checks (search_drug, brand_name, generic_name, flags_count, needs_review)
VALUES (?, ?, ?, ?, ?)
""", checks)

conn.commit()  # actually save the changes to the .db file

print("=== All checks ===")
for row in cursor.execute("SELECT * FROM drug_checks"):
    print(row)

print("\n=== Needs human review ===")
for row in cursor.execute("SELECT search_drug, flags_count FROM drug_checks WHERE needs_review = 1"):
    print(row)

print("\n=== Count by needs_review ===")
for row in cursor.execute("SELECT needs_review, COUNT(*) FROM drug_checks GROUP BY needs_review"):
    print(row)

conn.close()
