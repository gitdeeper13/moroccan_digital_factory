"""
Export corpus to multiple formats
- JSON (already done)
- CSV (lightweight)
- Text file (for training)
"""

import simplejson as json
import csv

# Load corpus
with open('DATA/processed/darija_corpus_cleaned.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Export to CSV
with open('DATA/processed/darija_corpus.csv', 'w', encoding='utf-8', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['id', 'text', 'text_arabic', 'domain', 'source'])
    for sample in data['samples']:
        writer.writerow([
            sample['id'],
            sample.get('text_cleaned', sample['text']),
            sample['text_arabic'],
            sample['domain'],
            sample['source']
        ])

# Export to plain text (one sample per line)
with open('DATA/processed/darija_corpus.txt', 'w', encoding='utf-8') as f:
    for sample in data['samples']:
        text = sample.get('text_cleaned', sample['text'])
        f.write(f"{text}\n")

print("✅ Exported to multiple formats:")
print("   - CSV: DATA/processed/darija_corpus.csv")
print("   - TXT: DATA/processed/darija_corpus.txt")
