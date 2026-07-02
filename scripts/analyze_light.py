"""
Lightweight Data Analysis - No Pandas Required
Using built-in JSON and collections only
"""

import json
from collections import Counter, defaultdict

# Load data
with open('DATA/raw/darija_corpus.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

samples = data.get('samples', [])

# Basic statistics
print("📊 Corpus Statistics (Lightweight)")
print(f"   Total samples: {len(samples)}")

# Domain distribution
domains = [s.get('domain', 'unknown') for s in samples]
domain_counts = Counter(domains)
print("\n   Domain Distribution:")
for domain, count in domain_counts.items():
    print(f"      - {domain}: {count}")

# Sample lengths
lengths = [len(s.get('text', '')) for s in samples]
if lengths:
    avg_len = sum(lengths) / len(lengths)
    print(f"\n   Average text length: {avg_len:.1f} chars")
    print(f"   Min length: {min(lengths)} chars")
    print(f"   Max length: {max(lengths)} chars")

# Sources
sources = [s.get('source', 'unknown') for s in samples]
source_counts = Counter(sources)
print("\n   Source Distribution:")
for source, count in source_counts.items():
    print(f"      - {source}: {count}")

# Show all samples (simple)
print("\n📝 All Samples:")
for i, s in enumerate(samples, 1):
    print(f"   {i}. [{s.get('domain')}] {s.get('text')[:50]}...")
