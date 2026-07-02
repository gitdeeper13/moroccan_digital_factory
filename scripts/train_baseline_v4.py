"""
Enhanced Dictionary Classifier v4 - No ML libraries
Best effort classification using rich keyword dictionary
"""

import simplejson as json
from collections import defaultdict, Counter

# Load data
with open('DATA/processed/darija_corpus_cleaned.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Rich keyword dictionary with common Darija words
domain_keywords = {
    'technology': [
        'ia', 'digital', 'machrou3', 'cloud', 'data', 'programming',
        'computer', 'software', 'app', 'tech', 'cyber', 'ai', 'algorithm',
        'coding', 'developer', 'system', 'technologie', 'informatique',
        'ordinateur', 'internet', 'web', 'site', 'application', 'logiciel',
        'software', 'hardware', 'robot', 'intelligence', 'artificielle',
        'dev', 'code', 'api', 'server', 'network'
    ],
    'economy': [
        'amwal', 'tijara', 'i9tisad', 'darajat', 'sou9', 'istithmar',
        'economic', 'business', 'market', 'finance', 'investment',
        'trade', 'commerce', 'money', 'bank', 'company', 'economy',
        'tijari', 'malia', 'iqtisad', 'souq', 'daraja', 'amwal',
        '9ar', 'naqd', 'bay', 'shra', 'ribh', 'khasara'
    ],
    'linguistics': [
        'lugha', 'lahja', 'darija', '3arabiya', 'kalimat', 'nass',
        'language', 'dialect', 'arabic', 'linguistics', 'translation',
        'vocabulary', 'grammar', 'pronunciation', 'accent',
        '3arabia', 'lahjat', 'lougha', 'kalam', 'hder', 'nati9',
        'phonetic', 'syntax', 'morphology'
    ],
    'law': [
        'qanoun', 'hokm', 'qada', '9anoun', 'qanuni', 'mudawana',
        'law', 'legal', 'justice', 'rights', 'constitution',
        'court', 'judge', 'attorney', 'contract', 'legislation',
        'qanouni', 'hkouma', 'qada2', 'droit', 'code', 'tashri3',
        'muhami', '9adi', 'd3wa', '7okm'
    ],
    'policy': [
        'strategy', 'siyasa', 'hokuma', 'wizara', 'tashri3',
        'policy', 'government', 'minister', 'regulation', 'reform',
        'public', 'administration', 'decree', 'framework',
        'siyasi', 'idara', 'wazir', 'qarar', 'wizarat', 'hkouma',
        'barliament', 'intikhabat', 'hizb'
    ],
    'education': [
        'talim', 'madrasa', 'talmid', 'ustadh', 'dars', 'qiraa',
        'education', 'school', 'student', 'teacher', 'university',
        'college', 'learning', 'knowledge', 'curriculum', 'degree',
        'tta3lim', 'tatawer', 'madrasi', 'talmida', 'qraya',
        'wlad', '9raya', 'mouad', 'ostad', '9ra', 'qari',
        'bac', 'licence', 'master', 'doctorat'
    ],
    'health': [
        'siha', 'marad', 'dawa', 'spital', 'tib', 'wqaya',
        'health', 'medical', 'hospital', 'doctor', 'medicine',
        'patient', 'clinic', 'treatment', 'disease', 'wellness',
        'sse7a', 'khdama', 'nizam', 'sihhi', 'tibbi', 'dwawi',
        '3ilaj', 'mrida', '7mam', 'sahha', '7aj', 'dakhal',
        'surgery', 'vaccine', 'covid', 'virus'
    ]
}

def classify_text(text):
    """Improved keyword-based classification with scoring"""
    text_lower = text.lower()
    scores = defaultdict(int)
    
    for domain, keywords in domain_keywords.items():
        for keyword in keywords:
            if keyword in text_lower:
                scores[domain] += 1
    
    if scores:
        return max(scores, key=scores.get)
    return 'unknown'

print("🔍 Testing enhanced dictionary classifier...\n")

# Test and show results
correct = 0
total = len(data['samples'])
domain_counts = Counter(s['domain'] for s in data['samples'])

print(f"📊 Total samples: {total}")
print(f"📊 Domains: {dict(domain_counts)}\n")

for i, sample in enumerate(data['samples'], 1):
    text = sample.get('text_cleaned', sample['text'])
    predicted = classify_text(text)
    actual = sample['domain']
    
    if predicted == actual:
        correct += 1
        print(f"✅ Sample {i}: {predicted:12} (correct)")
    else:
        print(f"❌ Sample {i}: Pred={predicted:12} Actual={actual:12}")
        print(f"   Text: {text[:60]}...")

print(f"\n{'='*50}")
print(f"📊 Accuracy: {correct}/{total} = {correct/total*100:.1f}%")
print(f"{'='*50}")

# Show which domains are problematic
print("\n🔍 Domain-wise performance:")
for domain in domain_counts.keys():
    correct_in_domain = 0
    total_in_domain = 0
    for sample in data['samples']:
        if sample['domain'] == domain:
            total_in_domain += 1
            text = sample.get('text_cleaned', sample['text'])
            predicted = classify_text(text)
            if predicted == domain:
                correct_in_domain += 1
    if total_in_domain > 0:
        print(f"   {domain}: {correct_in_domain}/{total_in_domain} ({correct_in_domain/total_in_domain*100:.1f}%)")
