"""
Moroccan Digital Factory - Data Loader
Load and preprocess Darija corpus for NLP experimentation
"""

import json
import os
from pathlib import Path

# Define paths
PROJECT_ROOT = Path(__file__).parent.parent
DATA_PATH = PROJECT_ROOT / "DATA" / "raw" / "darija_corpus.json"

def load_corpus(file_path):
    """Load Darija corpus from JSON file"""
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data

def display_summary(data):
    """Display basic statistics about the corpus"""
    samples = data.get('samples', [])
    print(f"📊 Corpus Summary")
    print(f"   - Version: {data.get('version', 'N/A')}")
    print(f"   - Total samples: {len(samples)}")
    print(f"   - Language: {data.get('metadata', {}).get('language', 'N/A')}")
    print(f"   - Domains: {set(s.get('domain', 'unknown') for s in samples)}")
    print(f"   - Created: {data.get('metadata', {}).get('created', 'N/A')}")

def display_sample(data, index=0):
    """Display a specific sample"""
    samples = data.get('samples', [])
    if index < len(samples):
        sample = samples[index]
        print(f"\n📝 Sample #{index + 1}")
        print(f"   ID: {sample.get('id')}")
        print(f"   Text (Latin): {sample.get('text')}")
        print(f"   Text (Arabic): {sample.get('text_arabic')}")
        print(f"   Domain: {sample.get('domain')}")
        print(f"   Source: {sample.get('source')}")

def main():
    print("🚀 Moroccan Digital Factory - Data Loader\n")
    
    # Load corpus
    corpus = load_corpus(DATA_PATH)
    
    # Display summary
    display_summary(corpus)
    
    # Display first sample
    display_sample(corpus, 0)
    
    print(f"\n✅ Data loaded successfully from: {DATA_PATH}")

if __name__ == "__main__":
    main()
