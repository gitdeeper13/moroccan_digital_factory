"""
Lightweight ML Model for Darija Classification
Using TF-IDF + Logistic Regression
"""

import simplejson as json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Load data
with open('DATA/processed/darija_corpus_cleaned.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Prepare data
texts = [s.get('text_cleaned', s['text']) for s in data['samples']]
labels = [s['domain'] for s in data['samples']]

# Check if we have enough data
if len(texts) < 10:
    print("⚠️ Not enough data for ML (need 10+ samples)")
    print(f"   Current: {len(texts)} samples")
    exit()

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    texts, labels, test_size=0.3, random_state=42
)

# Vectorize
vectorizer = TfidfVectorizer(max_features=100)
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# Train model
model = LogisticRegression(max_iter=1000)
model.fit(X_train_vec, y_train)

# Evaluate
y_pred = model.predict(X_test_vec)
accuracy = accuracy_score(y_test, y_pred)

print(f"🤖 ML Model Accuracy: {accuracy*100:.1f}%")
print(f"   Training samples: {len(X_train)}")
print(f"   Test samples: {len(X_test)}")
print(f"   Features: {X_train_vec.shape[1]}")

# Test on all samples
all_pred = model.predict(vectorizer.transform(texts))
correct = sum(1 for p, a in zip(all_pred, labels) if p == a)
print(f"   Full corpus accuracy: {correct/len(texts)*100:.1f}%")
