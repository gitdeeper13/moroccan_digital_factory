"""
Enhanced Dictionary Classifier v6 - Complete Version
Combines all keywords from v4 + v5
"""

import simplejson as json
from collections import defaultdict, Counter

with open('DATA/processed/darija_corpus_cleaned.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

domain_keywords = {
    'technology': [
        'ia', 'digital', 'machrou3', 'cloud', 'data', 'programming',
        'computer', 'software', 'app', 'tech', 'cyber', 'ai', 'algorithm',
        'coding', 'developer', 'system', 'technologie', 'informatique',
        'ordinateur', 'internet', 'web', 'site', 'application', 'logiciel'
    ],
    'economy': [
        'amwal', 'tijara', 'i9tisad', 'darajat', 'sou9', 'istithmar',
        'economic', 'business', 'market', 'finance', 'investment',
        'trade', 'commerce', 'money', 'bank', 'company',
        'tijari', 'malia', 'iqtisad', 'souq', 'daraja',
        '9ar', 'naqd', 'bay', 'shra', 'ribh', 'khasara',
        'imkaniyat', 'kbira', 'lmajal', 'arraqmi', 'tanmiya',
        'nomo', '9ima', 'khadam', 'khedma', 'i9tisadi',
        'mali', 'istiqrar', 'tawfir', 'isla7', 'choghl',
        'tchghil', 'machari3', 'mashrou3', 'iqtisad'
    ],
    'linguistics': [
        'lugha', 'lahja', 'darija', '3arabiya', 'kalimat', 'nass',
        'language', 'dialect', 'arabic', 'linguistics', 'translation',
        'vocabulary', 'grammar', 'pronunciation', 'accent',
        '3arabia', 'lahjat', 'lougha', 'kalam', 'hder', 'nati9'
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
    text_lower = text.lower()
    scores = defaultdict(int)
    for domain, keywords in domain_keywords.items():
        for keyword in keywords:
            if keyword in text_lower:
                scores[domain] += 1
    return max(scores, key=scores.get) if scores else 'unknown'

print("🔍 Testing v6 classifier (complete version)...\n")

correct = 0
total = len(data['samples'])

for i, sample in enumerate(data['samples'], 1):
    text = sample.get('text_cleaned', sample['text'])
    predicted = classify_text(text)
    actual = sample['domain']
    status = "✅" if predicted == actual else "❌"
    if predicted == actual:
        correct += 1
    print(f"{status} Sample {i}: Pred={predicted:12} Actual={actual:12}")

print(f"\n{'='*50}")
print(f"📊 Accuracy: {correct}/{total} = {correct/total*100:.1f}%")
print(f"{'='*50}")

# Domain-wise performance
print("\n🔍 Domain-wise performance:")
domain_counts = Counter(s['domain'] for s in data['samples'])
for domain in domain_counts.keys():
    correct_d = sum(1 for s in data['samples'] 
                   if s['domain'] == domain 
                   and classify_text(s.get('text_cleaned', s['text'])) == domain)
    total_d = sum(1 for s in data['samples'] if s['domain'] == domain)
    print(f"   {domain}: {correct_d}/{total_d} ({correct_d/total_d*100:.1f}%)")
