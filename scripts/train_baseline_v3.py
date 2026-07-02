"""
Enhanced Baseline Classifier with Common Darija Words
"""

import simplejson as json
from collections import defaultdict

# Load cleaned corpus
with open('DATA/processed/darija_corpus_cleaned.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Expanded with common Darija variations
domain_keywords = {
    'technology': [
        'ia', 'digital', 'machrou3', 'cloud', 'data', 'programming',
        'computer', 'software', 'app', 'technology', 'tech', 'cyber',
        'ai', 'algorithm', 'coding', 'developer', 'system',
        'technologie', 'informatique', 'programming', 'development'
    ],
    'economy': [
        'amwal', 'tijara', 'i9tisad', 'darajat', 'sou9', 'istithmar',
        'economic', 'business', 'market', 'finance', 'investment',
        'trade', 'commerce', 'money', 'bank', 'company',
        'economy', 'tijari', 'malia', 'iqtisad', 'amwal'
    ],
    'linguistics': [
        'lugha', 'lahja', 'darija', '3arabiya', 'kalimat', 'nass',
        'language', 'dialect', 'arabic', 'linguistics', 'translation',
        'vocabulary', 'grammar', 'pronunciation', 'accent',
        'darija', '3arabia', 'lahjat', 'lougha'
    ],
    'law': [
        'qanoun', 'hokm', 'qada', '9anoun', 'qanuni', 'mudawana',
        'law', 'legal', 'justice', 'rights', 'constitution',
        'court', 'judge', 'attorney', 'contract', 'legislation',
        'qanouni', 'hkouma', 'qada2'
    ],
    'policy': [
        'strategy', 'siyasa', 'hokuma', 'wizara', 'qanoun', 'tashri3',
        'policy', 'government', 'minister', 'regulation', 'reform',
        'public', 'administration', 'decree', 'law', 'framework',
        'siyasi', 'idara', 'tashri3i', 'wazir'
    ],
    'education': [
        'talim', 'madrasa', 'talmid', 'ustadh', 'dars', 'qiraa',
        'education', 'school', 'student', 'teacher', 'university',
        'college', 'learning', 'knowledge', 'curriculum', 'degree',
        'tta3lim', 'tatawer', 'lwa9t', 'madrasi', 'talmida', 'qraya'
    ],
    'health': [
        'siha', 'marad', 'dawa', 'spital', 'tib', 'wqaya',
        'health', 'medical', 'hospital', 'doctor', 'medicine',
        'patient', 'clinic', 'treatment', 'disease', 'wellness',
        'sse7a', 'khdama', 'nizam', 'sihhi', 'tibbi', 'dwawi'
    ]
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
print("🔍 Testing enhanced classifier on all samples:")
correct = 0
total = len(data['samples'])

for i, sample in enumerate(data['samples'], 1):
    text = sample.get('text_cleaned', sample['text'])
    predicted = classify_text(text)
    actual = sample['domain']
    status = "✅" if predicted == actual else "❌"
    if predicted == actual:
        correct += 1
    print(f"{status} Sample {i}: Predicted={predicted:12} Actual={actual:12}")
    if predicted == 'unknown' or predicted != actual:
        print(f"   Text: {text[:60]}...")

print(f"\n📊 Enhanced Accuracy: {correct}/{total} = {correct/total*100:.1f}%")

# Show which keywords matched for wrong predictions
print("\n🔍 Debug: Showing keyword matches for errors:")
for i, sample in enumerate(data['samples'], 1):
    text = sample.get('text_cleaned', sample['text'])
    text_lower = text.lower()
    actual = sample['domain']
    
    # Find matches
    matches = []
    for domain, keywords in domain_keywords.items():
        for keyword in keywords:
            if keyword in text_lower:
                matches.append((domain, keyword))
    
    if matches:
        print(f"\nSample {i} ({actual}):")
        for domain, keyword in matches[:5]:
            print(f"   → Matched '{keyword}' in domain '{domain}'")
