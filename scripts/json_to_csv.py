import json
import csv

# Read JSON
with open('DATA/raw/darija_corpus.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Write CSV
with open('DATA/raw/darija_corpus.csv', 'w', encoding='utf-8', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['id', 'text', 'text_arabic', 'domain', 'source'])
    
    for sample in data['samples']:
        writer.writerow([
            sample['id'],
            sample['text'],
            sample['text_arabic'],
            sample['domain'],
            sample['source']
        ])

print("✅ Converted to CSV: DATA/raw/darija_corpus.csv")
