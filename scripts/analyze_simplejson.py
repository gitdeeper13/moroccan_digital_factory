import simplejson as json
from collections import Counter

with open('DATA/raw/darija_corpus.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

samples = data['samples']
print(f"✅ Loaded {len(samples)} samples using simplejson")
