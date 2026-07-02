"""
Add more economy keywords to the corpus
"""

import simplejson as json
from collections import defaultdict, Counter

# Load data
with open('DATA/processed/darija_corpus_cleaned.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Current keywords for economy (in v4)
economy_keywords_v4 = [
    'amwal', 'tijara', 'i9tisad', 'darajat', 'sou9', 'istithmar',
    'economic', 'business', 'market', 'finance', 'investment',
    'trade', 'commerce', 'money', 'bank', 'company', 'economy',
    'tijari', 'malia', 'iqtisad', 'souq', 'daraja', 'amwal',
    '9ar', 'naqd', 'bay', 'shra', 'ribh', 'khasara'
]

# New keywords to add
new_economy_keywords = [
    'imkaniyat',     # possibilities
    'kbira',         # big/large
    'lmajal',        # field/domain
    'arraqmi',       # digital
    'tanmiya',       # development
    'nomo',          # growth
    '9ima',          # value
    'tjawob',        # response
    'khadam',        # work/service
    'khedma',        # service
    'i9tisadi',      # economic
    'mali',          # financial
    'istiqrar',      # stability
    'tawfir',        # provision
    'isla7',         # reform
    'choghl',        # work/employment
    'choghl',        # employment
    'tchghil',       # employment
    'machari3',      # projects
    'mashrou3'       # project
]

print(f"📊 Current economy keywords: {len(economy_keywords_v4)}")
print(f"📊 New economy keywords: {len(new_economy_keywords)}")
print(f"📊 Total economy keywords: {len(economy_keywords_v4) + len(new_economy_keywords)}")

print("\n✅ To fix, update train_baseline_v4.py with these new keywords:")
for kw in sorted(new_economy_keywords):
    print(f"   - {kw}")
