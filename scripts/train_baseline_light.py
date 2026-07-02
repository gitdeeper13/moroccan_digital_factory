"""
Baseline Classifier for Darija Text
Using simple dictionary-based classification (no ML libraries needed)
"""

import simplejson as json
from collections import defaultdict

# Load cleaned corpus
with open('DATA/processed/darija_corpus_cleaned.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Build a simple keyword-based classifier
domain_keywords = {
    'technology': ['ia', 'digital', 'machrou3', 'cloud', 'data', 'programming'],
    'economy': ['amwal', 'tijara', 'i9tisad', 'darajat', 'sou9', 'istithmar'],
    'linguistics': ['lugha', 'lahja', 'darija', '3arabiya', 'kalimat', 'nass'],
    'law': ['qanoun', 'hokm', 'qada', '9anoun', 'qanuni', 'mudawana'],
    'education': ['talim', 'madrasa', 'talmid', 'ustadh', 'dars', 'qiraa'],
    'health': ['siha', 'marad', 'dawa', 'spital', 'tib', 'wqaya']
}

def classify_text(text):
    """Simple keyword-based classification"""
    text_lower = text.lower()
    scores = defaultdict(int)
    
    for domain, keywords in domain_keywords.items():
        for keyword in keywords:
            if keyword in text_lower:
                scores[domain] += 1
    
    if scores:
        return max(scores, key=scores.get)
    return 'unknown'

# Test on samples
print("🔍 Testing classifier on samples:")
for i, sample in enumerate(data['samples'][:5], 1):
    text = sample.get('text_cleaned', sample['text'])
    predicted = classify_text(text)
    actual = sample['domain']
    status = "✅" if predicted == actual else "❌"
    print(f"{status} Sample {i}: Predicted={predicted}, Actual={actual}")
    if predicted != actual:
        print(f"   Text: {text[:50]}...")

# Calculate accuracy on all samples
correct = 0
total = len(data['samples'])
for sample in data['samples']:
    text = sample.get('text_cleaned', sample['text'])
    predicted = classify_text(text)
    if predicted == sample['domain']:
        correct += 1

print(f"\n📊 Baseline Accuracy: {correct}/{total} = {correct/total*100:.1f}%")
