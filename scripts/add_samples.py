"""
Add more Darija samples to the corpus
Using simplejson for lightweight JSON handling
"""

import simplejson as json
from datetime import datetime

# Load existing corpus
with open('DATA/raw/darija_corpus.json', 'r', encoding='utf-8') as f:
    corpus = json.load(f)

# New samples to add
new_samples = [
    {
        "id": "D006",
        "text": "lqanoun lmghribi kate7kom bih lmdina",
        "text_arabic": "القانون المغربي كتحكم بيه المدينة",
        "domain": "law",
        "source": "legal"
    },
    {
        "id": "D007",
        "text": "tta3lim f lmaghrib tatawer b had lwa9t",
        "text_arabic": "التعليم فالمغرب كيتطور بهاد الوقت",
        "domain": "education",
        "source": "academic"
    },
    {
        "id": "D008",
        "text": "sse7a f lmaghrib khdama 3la nizam jdid",
        "text_arabic": "الصحة فالمغرب خدامة على نظام جديد",
        "domain": "health",
        "source": "news"
    }
]

# Add new samples
corpus['samples'].extend(new_samples)
corpus['metadata']['total_samples'] = len(corpus['samples'])
corpus['metadata']['updated'] = datetime.now().isoformat()

# Save updated corpus
with open('DATA/raw/darija_corpus.json', 'w', encoding='utf-8') as f:
    json.dump(corpus, f, ensure_ascii=False, indent=2)

print(f"✅ Added {len(new_samples)} new samples")
print(f"📊 Total samples now: {corpus['metadata']['total_samples']}")
