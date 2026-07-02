import json
from collections import Counter

with open('DATA/raw/darija_corpus.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

samples = data['samples']
domains = [s['domain'] for s in samples]
domain_counts = Counter(domains)

print("📊 Domain Distribution:")
for domain, count in domain_counts.items():
    print(f"   - {domain}: {count} samples")
