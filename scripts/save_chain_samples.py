import json

INPUT_PATH = "data/raw/injected_only_balanced_dataset.json"
OUTPUT_PATH = "data/processed/chain_indexing_dataset.json"

with open(INPUT_PATH, "r", encoding="utf-8") as f:
    data = json.load(f)

chain_samples = []

for sample in data:
    if "Chain Indexing" in sample["labels"]:
        chain_samples.append(sample)

with open(OUTPUT_PATH, "w", encoding="utf-8") as h:
    json.dump(chain_samples, h, indent=4)

print(f"Saved {len(chain_samples)} chain indexing samples.")