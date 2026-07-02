import simplejson as json

with open('DATA/processed/darija_corpus_cleaned.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print("📝 Cleaned Samples Preview:")
for i, s in enumerate(data['samples'][:3], 1):
    print(f"\n{i}. Original: {s['text']}")
    print(f"   Cleaned:  {s.get('text_cleaned', 'N/A')}")
    print(f"   Domain:   {s['domain']}")
