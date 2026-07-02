"""
Lightweight text preprocessing for Darija
No pandas - uses standard Python only
"""

import simplejson as json
import re

def clean_darija_text(text):
    """Basic cleaning for Darija text"""
    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text)
    # Remove special characters (keep letters, numbers, spaces)
    text = re.sub(r'[^\w\s]', '', text)
    # Convert to lowercase
    text = text.lower()
    return text.strip()

# Load corpus
with open('DATA/raw/darija_corpus.json', 'r', encoding='utf-8') as f:
    corpus = json.load(f)

# Clean all texts
for sample in corpus['samples']:
    original = sample['text']
    cleaned = clean_darija_text(original)
    sample['text_cleaned'] = cleaned

# Save cleaned corpus
with open('DATA/processed/darija_corpus_cleaned.json', 'w', encoding='utf-8') as f:
    json.dump(corpus, f, ensure_ascii=False, indent=2)

print("🧹 Text cleaning complete!")
print(f"✅ Saved to: DATA/processed/darija_corpus_cleaned.json")
